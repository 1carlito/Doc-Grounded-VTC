#!/usr/bin/env python3
"""Table 1 GPU runner: open-weight Speech-LLMs on AWS g4dn.xlarge (1x T4 16 GB).

Runs every model in THREE single-pass conditions, loading each checkpoint only once:
  - no_doc    : v2 shared instructions + audio
  - tier1_doc : v2 shared instructions + static general CS doc (prompts/context_tier1_general_cs_v1.md) + audio
  - k15_doc   : v2 shared instructions + per-clip k15 workspace doc (data/workspace_docs/k15/docs/<id>.md) + audio

Protocol parity with the API runner (scripts/run_doc_eval.py --system-prompt prompts/transcribe_v2_shared.txt):
  - identical instruction text (prompts/transcribe_v2_shared.txt) in every condition
  - identical "REFERENCE CONTEXT" wrapper for both doc types; only the document content differs
  - identical closing line ("Transcribe the attached audio recording verbatim ...")

Safety checks:
  - Precision: float16 on Turing T4 (sm_75) with automatic float32 reload for <=2.2B models if
    float16 produces degenerate output; native bfloat16 on sm_80+.
  - Doc-delivery check on clip #1: each doc condition must add >=200 prompt tokens vs no_doc,
    otherwise the model is marked `unsupported_doc_slot` (processor silently ignores text).
  - Context-budget check on every clip: prompt_tokens + max_new_tokens must fit the model's
    context window, otherwise that model/condition is marked `context_overflow`.
  - Purges each model's Hugging Face cache after use so the 125 GB NVMe never fills.

Output: VoiceCodeBench-compatible transcripts.json files in eval_results/helper_doc_eval_gpu/,
scored later on the Mac with:
  ./run_eval.sh --score-only --models auto --output-dir eval_results/helper_doc_eval_gpu
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
import gc
import hashlib
import inspect
import json
import os
from pathlib import Path
import re
import shutil
import sys
import time
import traceback
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
VCB_ROOT = REPO_ROOT / "voice-code-bench"
DEFAULT_METADATA = VCB_ROOT / "data" / "metadata.jsonl"
DEFAULT_DOCS_ROOT = REPO_ROOT / "data" / "workspace_docs" / "k15"
DEFAULT_SYSTEM_PROMPT = REPO_ROOT / "prompts" / "transcribe_v2_shared.txt"
DEFAULT_CONTEXT_DOC = REPO_ROOT / "prompts" / "context_tier1_general_cs_v1.md"
DEFAULT_OUTPUT_DIR = REPO_ROOT / "eval_results" / "helper_doc_eval_gpu"

# Identical to the user-text strings in scripts/run_doc_eval.py (v2 protocol)
CLOSING_LINE = (
    "Transcribe the attached audio recording verbatim following the system instructions. "
    'Return JSON {"transcript": "..."}.'
)


def wrap_context(doc_text: str) -> str:
    return (
        "REFERENCE CONTEXT (general background about this session; may contain items that are not spoken):\n"
        "--- BEGIN REFERENCE CONTEXT ---\n"
        f"{doc_text}\n"
        "--- END REFERENCE CONTEXT ---\n\n"
        f"{CLOSING_LINE}"
    )


@dataclass(frozen=True)
class GpuModelSpec:
    id: str
    hf_repo: str
    rank: int
    adapter: str  # "qwen3_asr" | "voxtral" | "granite_speech" | "chat_audio_auto"
    approx_params_b: float
    max_ctx_tokens: int
    trust_remote_code: bool = False


# 15 models that fit g4dn.xlarge (16 GB T4, <=4B), ordered by leaderboard rank impact
GPU_MODELS: dict[str, GpuModelSpec] = {
    m.id: m
    for m in (
        GpuModelSpec("oruk_fourier_2b", "oruk/oruk-fourier-2b", 10, "qwen3_asr", 2.0, 65536),
        GpuModelSpec("musci_asr_qwen", "Musci-research/Musci-ASR-qwen-1019-hf", 14, "qwen3_asr", 2.0, 65536),
        GpuModelSpec("orukqwen_asr_1_7b", "oruk/orukqwen-asr-1.7b", 21, "qwen3_asr", 1.7, 65536),
        GpuModelSpec("qwen3_asr_1_7b", "Qwen/Qwen3-ASR-1.7B-hf", 27, "qwen3_asr", 1.7, 65536),
        GpuModelSpec("rumble_2_flash", "Reson8/Rumble-2-Flash", 32, "qwen3_asr", 0.6, 65536),
        GpuModelSpec("qwen3_asr_0_6b", "Qwen/Qwen3-ASR-0.6B-hf", 50, "qwen3_asr", 0.6, 65536),
        GpuModelSpec("voxtral_mini_3b", "mistralai/Voxtral-Mini-3B-2507", 60, "voxtral", 3.7, 131072),
        GpuModelSpec("granite_speech_5_0_2b", "ibm-granite/granite-speech-5.0-2b", 33, "granite_speech", 2.0, 16384),
        GpuModelSpec("granite_speech_4_1_2b", "ibm-granite/granite-speech-4.1-2b", 46, "granite_speech", 2.0, 4096),
        GpuModelSpec("granite_4_0_1b_speech", "ibm-granite/granite-4.0-1b-speech", 57, "granite_speech", 1.5, 4096),
        GpuModelSpec("ark_asr_0_6b", "Edge0/ARK-ASR-0.6B", 35, "chat_audio_auto", 0.9, 32768, True),
        GpuModelSpec("audio8_asr_0_1b", "Edge0/Audio8-ASR-0.1B", 67, "chat_audio_auto", 0.3, 32768, True),
        GpuModelSpec("moss_transcribe_diarize", "OpenMOSS-Team/MOSS-Transcribe-Diarize", 40, "qwen3_asr", 1.5, 131072, True),
        GpuModelSpec("fun_asr_nano", "FunAudioLLM/Fun-ASR-Nano-2512-hf", 62, "qwen3_asr", 0.9, 40960, True),
        GpuModelSpec("voxtral_mini_4b_realtime", "mistralai/Voxtral-Mini-4B-Realtime-2602", 70, "voxtral", 4.0, 131072),
    )
}
DEFAULT_GPU_MODEL_IDS = ",".join(GPU_MODELS.keys())


class UnsupportedDocInputError(RuntimeError):
    """The processor ignores or rejects text/document context."""


class ContextOverflowError(RuntimeError):
    """Prompt + audio + generation budget exceeds the model's context window."""


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Table 1 GPU runner: no_doc vs tier1_doc vs k15_doc on open-weight Speech-LLMs.")
    p.add_argument("--metadata", type=Path, default=DEFAULT_METADATA)
    p.add_argument("--docs-root", type=Path, default=DEFAULT_DOCS_ROOT, help="Per-clip doc root for the k15 condition")
    p.add_argument("--system-prompt", type=Path, default=DEFAULT_SYSTEM_PROMPT)
    p.add_argument("--context-doc", type=Path, default=DEFAULT_CONTEXT_DOC, help="Static general doc for the tier1 condition")
    p.add_argument("--context-tag", default="tier1_doc")
    p.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    p.add_argument("--models", default=DEFAULT_GPU_MODEL_IDS, help="Comma-separated GPU model IDs (default: all 15)")
    p.add_argument(
        "--conditions",
        default=None,
        help="Comma-separated subset of: no_doc,<context-tag>,<docs-root name>_doc (default: all three)",
    )
    p.add_argument("--domains", default="technical_it_dev", help="Domain filter or 'all' (default: 55 technical clips)")
    p.add_argument("--audio-ids", default=None)
    p.add_argument("--limit", type=int, default=None, help="e.g. --limit 1 for a smoke test")
    p.add_argument("--max-new-tokens", type=int, default=448)
    p.add_argument("--no-cleanup-hf-cache", action="store_true")
    p.add_argument("--fail-fast", action="store_true")
    p.add_argument("--resume", action="store_true")
    p.add_argument("--list-models", action="store_true")
    p.add_argument("--print-prompts", action="store_true", help="Print the exact prompt text per condition for clip #1 and exit (no GPU needed)")
    return p


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def select_datapoints(args: argparse.Namespace) -> tuple[list[dict[str, Any]], dict[str, int]]:
    all_rows = [json.loads(line) for line in args.metadata.read_text(encoding="utf-8").splitlines() if line.strip()]
    global_order = {r["audio_id"]: idx for idx, r in enumerate(all_rows)}
    rows = all_rows
    if args.audio_ids:
        wanted = {x.strip() for x in args.audio_ids.split(",") if x.strip()}
        rows = [r for r in rows if r["audio_id"] in wanted]
    elif args.domains.strip().lower() != "all":
        wanted_domains = {x.strip() for x in args.domains.split(",") if x.strip()}
        rows = [r for r in rows if r["domain"] in wanted_domains]
    if args.limit is not None:
        rows = rows[: args.limit]
    if not rows:
        raise RuntimeError("No datapoints matched filters.")
    return rows, global_order


def wav_path_for(dp: dict[str, Any]) -> Path:
    rel = dp.get("file_name") or dp.get("audio_path") or ""
    return VCB_ROOT / "data" / rel if not rel.startswith("data/") else VCB_ROOT / rel


class ConditionPlan:
    """Resolves the document (if any) and user text for each condition."""

    def __init__(self, args: argparse.Namespace):
        self.instructions = args.system_prompt.read_text(encoding="utf-8").strip()
        self.instructions_sha = sha256_text(self.instructions)
        self.context_doc_text = args.context_doc.read_text(encoding="utf-8")
        self.context_tag = args.context_tag
        self.docs_root = args.docs_root
        self.k15_tag = f"{args.docs_root.name}_doc"
        self.all_tags = ["no_doc", self.context_tag, self.k15_tag]

    def doc_for(self, tag: str, audio_id: str) -> str | None:
        if tag == "no_doc":
            return None
        if tag == self.context_tag:
            return self.context_doc_text
        if tag == self.k15_tag:
            return (self.docs_root / "docs" / f"{audio_id}.md").read_text(encoding="utf-8")
        raise ValueError(f"Unknown condition {tag!r}")

    def user_text(self, doc_text: str | None) -> str:
        return CLOSING_LINE if doc_text is None else wrap_context(doc_text)

    def doc_source(self, tag: str) -> str | None:
        if tag == self.context_tag:
            return str(self.context_doc_path)
        if tag == self.k15_tag:
            return str(self.docs_root)
        return None


def clean_transcript_text(raw: Any) -> str:
    if isinstance(raw, list):
        parts = []
        for item in raw:
            if isinstance(item, dict) and "text" in item:
                parts.append(str(item["text"]).strip())
            elif isinstance(item, str):
                parts.append(item.strip())
        text = " ".join(p for p in parts if p)
    elif isinstance(raw, dict):
        text = str(raw.get("transcript") or raw.get("text") or json.dumps(raw))
    else:
        text = str(raw)
    text = text.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json|text)?\s*", "", text, flags=re.IGNORECASE)
        text = re.sub(r"\s*```$", "", text).strip()
    if text.startswith("{"):
        try:
            obj = json.loads(text)
            if isinstance(obj, dict) and isinstance(obj.get("transcript"), str):
                text = obj["transcript"].strip()
        except Exception:
            m = re.search(r'"transcript"\s*:\s*"((?:[^"\\]|\\.)*)"', text, flags=re.DOTALL)
            if m:
                try:
                    text = json.loads(f'"{m.group(1)}"').strip()
                except Exception:
                    pass
    text = re.sub(r"^(?:Transcription|Transcript)\s*:\s*", "", text, flags=re.IGNORECASE).strip()
    return text


def is_corrupted_output(text: str) -> bool:
    """Detect FP16 overflow / NaN collapse on Turing T4."""
    if not text or len(text.strip()) < 8:
        return True
    alpha = sum(ch.isalpha() for ch in text)
    if alpha / max(1, len(text)) < 0.35:
        return True
    words = text.split()
    if len(words) < 3:
        return True
    if len(words) >= 12 and len(set(w.lower() for w in words[:20])) <= 2:
        return True
    return False


def atomic_write_transcripts(path: Path, rows_by_id: dict[str, dict[str, Any]], global_order: dict[str, int], run_metadata: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    ordered = sorted(rows_by_id.values(), key=lambda r: global_order.get(r["audio_id"], 10**9))
    payload = {"schema_version": 1, "run_metadata": run_metadata, "aggregate": {"datapoint_count": len(ordered)}, "items": ordered}
    tmp = path.with_name(f"{path.name}.tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def load_existing_rows(path: Path) -> dict[str, dict[str, Any]]:
    if not path.is_file():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    items = data.get("items") if isinstance(data, dict) else data
    if not isinstance(items, list):
        return {}
    return {row["audio_id"]: row for row in items if isinstance(row, dict) and "audio_id" in row}


def load_audio_16k_mono(wav_path: Path):
    import numpy as np
    import torch
    import librosa

    wav_np, _ = librosa.load(str(wav_path), sr=16000, mono=True)
    wav_np = wav_np.astype(np.float32)
    return wav_np, torch.from_numpy(wav_np).unsqueeze(0)


def purge_hf_repo_cache(hf_repo: str) -> float:
    hf_home = Path(os.environ.get("HF_HOME") or (Path.home() / ".cache" / "huggingface"))
    hub_dir = Path(os.environ.get("HUGGINGFACE_HUB_CACHE") or (hf_home / "hub"))
    target = hub_dir / ("models--" + hf_repo.replace("/", "--"))
    if not target.exists():
        return 0.0
    size_bytes = sum(f.stat().st_size for f in target.rglob("*") if f.is_file() and not f.is_symlink())
    shutil.rmtree(target, ignore_errors=True)
    return round(size_bytes / (1024**3), 2)


def load_hf_model_and_processor(spec: GpuModelSpec, force_fp32: bool = False):
    import torch
    import transformers
    from transformers import AutoProcessor

    if not torch.cuda.is_available():
        raise RuntimeError("CUDA GPU not detected. Run this on the g4dn.xlarge instance.")
    major, _ = torch.cuda.get_device_capability(0)
    dtype = torch.float32 if force_fp32 else (torch.bfloat16 if major >= 8 else torch.float16)

    processor = AutoProcessor.from_pretrained(spec.hf_repo, trust_remote_code=spec.trust_remote_code)
    candidates = []
    if spec.adapter == "voxtral":
        candidates += ["VoxtralForConditionalGeneration", "VoxtralRealtimeForConditionalGeneration"]
    candidates += ["AutoModelForMultimodalLM", "AutoModelForSpeechSeq2Seq", "AutoModelForSeq2SeqLM", "AutoModelForCausalLM"]

    last_err: Exception | None = None
    for cls_name in candidates:
        cls = getattr(transformers, cls_name, None)
        if cls is None:
            continue
        try:
            sig = inspect.signature(cls.from_pretrained)
            kw: dict[str, Any] = {"trust_remote_code": spec.trust_remote_code, "low_cpu_mem_usage": True, "device_map": "cuda:0"}
            kw["dtype" if "dtype" in sig.parameters else "torch_dtype"] = dtype
            if "attn_implementation" in sig.parameters:
                kw["attn_implementation"] = "sdpa"
            model = cls.from_pretrained(spec.hf_repo, **kw)
            model.eval()
            return model, processor, dtype
        except Exception as exc:
            last_err = exc
    raise RuntimeError(f"Could not load {spec.hf_repo}: {last_err}")


def _move_inputs(batch: Any, device: Any, dtype: Any) -> dict[str, Any]:
    import torch

    out: dict[str, Any] = {}
    for k, v in batch.items():
        if isinstance(v, torch.Tensor):
            out[k] = v.to(device=device, dtype=dtype) if v.is_floating_point() else v.to(device=device)
        else:
            out[k] = v
    return out


def build_model_inputs(spec: GpuModelSpec, processor: Any, model: Any, dtype: Any, wav_path: Path, instructions: str, user_text: str) -> tuple[dict[str, Any], str]:
    """Same instructions + same user text in every condition; only the document content differs."""
    combined = f"{instructions}\n\n{user_text}"

    if spec.adapter == "granite_speech":
        _, wav_pt = load_audio_16k_mono(wav_path)
        tokenizer = getattr(processor, "tokenizer", processor)
        chat = [{"role": "system", "content": instructions}, {"role": "user", "content": f"<|audio|>\n{user_text}"}]
        formatted = tokenizer.apply_chat_template(chat, tokenize=False, add_generation_prompt=True)
        raw = processor(formatted, wav_pt, device=model.device, return_tensors="pt")
        return _move_inputs(raw, model.device, dtype), "granite_chat_template"

    if hasattr(processor, "apply_transcription_request"):
        sig = inspect.signature(processor.apply_transcription_request)
        slot = "prompt" if "prompt" in sig.parameters else ("context" if "context" in sig.parameters else None)
        if slot is not None:
            kw: dict[str, Any] = {"audio": str(wav_path), slot: combined}
            if "language" in sig.parameters:
                kw["language"] = "en"
            raw = processor.apply_transcription_request(**kw)
            return _move_inputs(raw, model.device, dtype), f"apply_transcription_request({slot})"

    if hasattr(processor, "apply_chat_template"):
        for audio_block in ({"type": "audio", "path": str(wav_path)}, {"type": "audio", "audio_url": str(wav_path)}, {"type": "audio", "url": str(wav_path)}):
            conversation = [{"role": "user", "content": [audio_block, {"type": "text", "text": combined}]}]
            try:
                sig = inspect.signature(processor.apply_chat_template)
                ct: dict[str, Any] = {"add_generation_prompt": True}
                for k, v in (("tokenize", True), ("return_dict", True), ("return_tensors", "pt")):
                    if k in sig.parameters:
                        ct[k] = v
                res = processor.apply_chat_template(conversation, **ct)
                if isinstance(res, str):
                    wav_np, _ = load_audio_16k_mono(wav_path)
                    try:
                        res = processor(text=res, conversations=conversation, return_tensors="pt")
                    except TypeError:
                        res = processor(text=res, audio=wav_np, sampling_rate=16000, return_tensors="pt")
                if hasattr(res, "keys") and "input_ids" in res:
                    return _move_inputs(res, model.device, dtype), "processor.apply_chat_template"
            except Exception:
                continue

    raise UnsupportedDocInputError(f"{spec.hf_repo}: no prompt/context slot or multimodal chat template for text injection.")


def generate_single_clip(spec: GpuModelSpec, model: Any, processor: Any, dtype: Any, wav_path: Path, instructions: str, user_text: str, max_new_tokens: int) -> tuple[str, dict[str, Any]]:
    import torch

    t0 = time.perf_counter()
    inputs, input_mode = build_model_inputs(spec, processor, model, dtype, wav_path, instructions, user_text)
    input_ids = inputs.get("input_ids")
    in_len = int(input_ids.shape[-1]) if input_ids is not None else 0
    if in_len + max_new_tokens > spec.max_ctx_tokens:
        raise ContextOverflowError(
            f"{spec.hf_repo}: {in_len} prompt tokens + {max_new_tokens} new tokens exceeds {spec.max_ctx_tokens}-token context"
        )

    with torch.inference_mode():
        output_ids = model.generate(**inputs, max_new_tokens=max_new_tokens, do_sample=False)

    gen_ids = output_ids
    if input_ids is not None and output_ids.shape[-1] > in_len and torch.equal(output_ids[0, :in_len], input_ids[0]):
        gen_ids = output_ids[:, in_len:]

    decoded: Any = None
    if hasattr(processor, "decode"):
        try:
            if "return_format" in inspect.signature(processor.decode).parameters:
                fmt = "parsed" if spec.id == "moss_transcribe_diarize" else "transcription_only"
                decoded = processor.decode(gen_ids, return_format=fmt)
        except Exception:
            decoded = None
    if decoded is None:
        decoder = processor if hasattr(processor, "batch_decode") else processor.tokenizer
        decoded = decoder.batch_decode(gen_ids, skip_special_tokens=True)[0]

    transcript = clean_transcript_text(decoded)
    out_len = int(gen_ids.shape[-1])
    return transcript, {
        "latency_ms": round((time.perf_counter() - t0) * 1000.0, 1),
        "response_model": spec.hf_repo,
        "dtype": str(dtype).replace("torch.", ""),
        "input_mode": input_mode,
        "prompt_tokens": in_len,
        "completion_tokens": out_len,
        "total_tokens": in_len + out_len,
        "peak_vram_mb": round(torch.cuda.max_memory_allocated(0) / (1024**2), 1),
    }


def evaluate_one_gpu_model(spec: GpuModelSpec, tags: list[str], plan: ConditionPlan, datapoints: list[dict[str, Any]], global_order: dict[str, int], args: argparse.Namespace) -> dict[str, Any]:
    import torch

    paths = {t: args.output_dir / f"{spec.id}__{t}" / "transcripts.json" for t in tags}
    rows = {t: (load_existing_rows(paths[t]) if args.resume else {}) for t in tags}
    pending = {t: [dp for dp in datapoints if dp["audio_id"] not in rows[t]] for t in tags}
    if all(not p for p in pending.values()):
        print(f"[{spec.id}] all {len(datapoints)} clips complete for {tags} (--resume).", flush=True)
        return {"model_id": spec.id, "status": "skipped_already_complete"}

    print(f"\n{'=' * 70}\n>>> Rank #{spec.rank} {spec.hf_repo} (~{spec.approx_params_b}B, ctx {spec.max_ctx_tokens})\n{'=' * 70}", flush=True)
    torch.cuda.empty_cache()
    torch.cuda.reset_peak_memory_stats(0)
    model, processor, dtype = load_hf_model_and_processor(spec)

    # ---- Pre-flight on clip #1: precision health + doc delivery for every doc condition ----
    first = datapoints[0]
    first_wav = wav_path_for(first)
    no_doc_user = plan.user_text(None)
    try:
        t_no, m_no = generate_single_clip(spec, model, processor, dtype, first_wav, plan.instructions, no_doc_user, args.max_new_tokens)
        if is_corrupted_output(t_no):
            raise ValueError(f"degenerate output in {dtype}: {t_no[:120]!r}")
    except (ValueError, RuntimeError) as exc:
        if isinstance(exc, (UnsupportedDocInputError, ContextOverflowError)):
            raise
        if dtype == torch.float16 and spec.approx_params_b <= 2.2:
            print(f"  [FP16 problem: {exc}] -> reloading in FP32", flush=True)
            del model, processor
            gc.collect()
            torch.cuda.empty_cache()
            model, processor, dtype = load_hf_model_and_processor(spec, force_fp32=True)
            t_no, m_no = generate_single_clip(spec, model, processor, dtype, first_wav, plan.instructions, no_doc_user, args.max_new_tokens)
            if is_corrupted_output(t_no):
                raise RuntimeError(f"corrupted output even in FP32: {t_no[:120]!r}")
        else:
            raise

    preflight: dict[tuple[str, str], tuple[str, dict[str, Any], str | None]] = {("no_doc", first["audio_id"]): (t_no, m_no, None)}
    doc_delta: dict[str, int] = {}
    for t in tags:
        if t == "no_doc":
            continue
        doc_text = plan.doc_for(t, first["audio_id"])
        t_wd, m_wd = generate_single_clip(spec, model, processor, dtype, first_wav, plan.instructions, plan.user_text(doc_text), args.max_new_tokens)
        delta = (m_wd["prompt_tokens"] or 0) - (m_no["prompt_tokens"] or 0)
        if delta < 200:
            raise UnsupportedDocInputError(f"{spec.hf_repo} ignored the {t} text (prompt token delta {delta}).")
        if is_corrupted_output(t_wd):
            raise RuntimeError(f"corrupted output on {t} clip #1: {t_wd[:120]!r}")
        doc_delta[t] = delta
        preflight[(t, first["audio_id"])] = (t_wd, m_wd, sha256_text(doc_text))
    print(f"  [Pre-flight OK] dtype={str(dtype).replace('torch.', '')} mode={m_no['input_mode']} doc_token_delta={doc_delta}", flush=True)

    eval_date = datetime.now(timezone.utc).date().isoformat()
    statuses: dict[str, str] = {}
    for t in tags:
        run_id = f"{spec.id}__{t}"
        run_meta = {
            "schema_version": 1,
            "model_id": run_id,
            "base_model_id": spec.id,
            "provider": "huggingface_local_gpu",
            "model": spec.hf_repo,
            "leaderboard_rank": spec.rank,
            "condition": t,
            "system_prompt": str(args.system_prompt),
            "prompt_sha256": plan.instructions_sha,
            "context_doc": str(args.context_doc) if t == plan.context_tag else None,
            "context_doc_sha256": sha256_text(plan.context_doc_text) if t == plan.context_tag else None,
            "docs_root": str(args.docs_root) if t == plan.k15_tag else None,
            "dtype": str(dtype).replace("torch.", ""),
            "input_mode": m_no["input_mode"],
            "doc_token_delta_clip1": doc_delta.get(t),
            "max_new_tokens": args.max_new_tokens,
            "evaluation_date": eval_date,
        }
        if not pending[t]:
            atomic_write_transcripts(paths[t], rows[t], global_order, run_meta)
            statuses[t] = "completed"
            continue

        done = len(datapoints) - len(pending[t])
        print(f"\n>>> {run_id} ({len(pending[t])} pending / {len(datapoints)})", flush=True)
        try:
            for dp in pending[t]:
                aid = dp["audio_id"]
                if (t, aid) in preflight:
                    transcript, meta, doc_hash = preflight[(t, aid)]
                    meta = dict(meta)
                else:
                    doc_text = plan.doc_for(t, aid)
                    doc_hash = sha256_text(doc_text) if doc_text is not None else None
                    transcript, meta = generate_single_clip(
                        spec, model, processor, dtype, wav_path_for(dp), plan.instructions, plan.user_text(doc_text), args.max_new_tokens
                    )
                meta["doc_sha256"] = doc_hash
                rows[t][aid] = {"audio_id": aid, "model_transcript": transcript, "metadata": meta}
                done += 1
                atomic_write_transcripts(paths[t], rows[t], global_order, run_meta)
                print(f"  [{done}/{len(datapoints)}] {run_id} | {aid} | {meta['latency_ms'] / 1000:.1f}s | {len(transcript.split())} words | {meta['prompt_tokens']} prompt toks", flush=True)
            statuses[t] = "completed"
        except ContextOverflowError as exc:
            print(f"  [context_overflow] {exc} -> skipping remaining clips of {run_id}", flush=True)
            statuses[t] = f"context_overflow: {exc}"

    peak = round(torch.cuda.max_memory_allocated(0) / (1024**2), 1)
    del model, processor
    gc.collect()
    torch.cuda.empty_cache()
    return {
        "model_id": spec.id,
        "hf_repo": spec.hf_repo,
        "leaderboard_rank": spec.rank,
        "status": "completed" if all(s == "completed" for s in statuses.values()) else "partial",
        "conditions": statuses,
        "dtype": str(dtype).replace("torch.", ""),
        "input_mode": m_no["input_mode"],
        "doc_token_delta_clip1": doc_delta,
        "peak_vram_mb": peak,
    }


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.list_models:
        print(f"{'ID':28s} | Rank | Params | MaxCtx  | Adapter         | HF Repo")
        for m in GPU_MODELS.values():
            print(f"{m.id:28s} | #{m.rank:<3d} | {m.approx_params_b:4.1f}B  | {m.max_ctx_tokens:7d} | {m.adapter:15s} | {m.hf_repo}")
        return 0

    args.system_prompt = args.system_prompt.resolve()
    args.context_doc = args.context_doc.resolve()
    args.docs_root = args.docs_root.resolve()
    plan = ConditionPlan(args)
    plan.context_doc_path = args.context_doc
    tags = plan.all_tags if not args.conditions else [c.strip() for c in args.conditions.split(",") if c.strip()]
    bad = [t for t in tags if t not in plan.all_tags]
    if bad:
        raise SystemExit(f"Unknown conditions {bad}; choose from {plan.all_tags}")

    datapoints, global_order = select_datapoints(args)

    if args.print_prompts:
        aid = datapoints[0]["audio_id"]
        for t in tags:
            doc = plan.doc_for(t, aid)
            text = f"{plan.instructions}\n\n{plan.user_text(doc)}"
            print(f"\n######## {t} (clip {aid}) — {len(text)} chars ########\n{text[:600]}\n...\n{text[-300:]}")
        return 0

    model_ids = [x.strip() for x in args.models.split(",") if x.strip()]
    unknown = [x for x in model_ids if x not in GPU_MODELS]
    if unknown:
        raise SystemExit(f"Unknown GPU model IDs: {unknown}. Use --list-models.")

    args.output_dir = args.output_dir.resolve()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    status_path = args.output_dir / "gpu_run_status.json"
    status: dict[str, Any] = json.loads(status_path.read_text(encoding="utf-8")) if status_path.is_file() else {}

    for mid in model_ids:
        spec = GPU_MODELS[mid]
        try:
            status[mid] = evaluate_one_gpu_model(spec, tags, plan, datapoints, global_order, args)
        except Exception as exc:
            kind = "unsupported_doc_slot" if isinstance(exc, UnsupportedDocInputError) else ("context_overflow" if isinstance(exc, ContextOverflowError) else "failed")
            print(f"\n[{kind.upper()}] {mid} ({spec.hf_repo}): {exc}\n{traceback.format_exc()}", file=sys.stderr, flush=True)
            status[mid] = {"model_id": mid, "hf_repo": spec.hf_repo, "leaderboard_rank": spec.rank, "status": kind, "error": str(exc)}
            try:
                import torch

                gc.collect()
                if torch.cuda.is_available():
                    torch.cuda.empty_cache()
            except Exception:
                pass
            if args.fail_fast:
                status_path.write_text(json.dumps(status, indent=2) + "\n", encoding="utf-8")
                raise
        finally:
            if not args.no_cleanup_hf_cache and status.get(mid, {}).get("status") != "skipped_already_complete":
                freed = purge_hf_repo_cache(spec.hf_repo)
                if freed > 0:
                    print(f"  [cache cleanup] freed {freed:.2f} GB for {spec.hf_repo}", flush=True)
            status_path.write_text(json.dumps(status, indent=2) + "\n", encoding="utf-8")

    print(f"\nGPU batch finished. Status: {status_path}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
