#!/usr/bin/env python3
"""Single-pass Document-Grounded VoiceCodeBench Evaluation Runner.

Runs paired `no_doc` vs `k<K>_doc` single-pass audio transcription across API
models (OpenAI Chat Audio & Google Gemini), invokes VoiceCodeBench's unmodified
official entity verifier (`openai_gpt_5_5_v1` with deterministic VerifierCache)
and official `CTEM` / `TSR` / `Format-Invariant WER` scorers, computes
Distractor Hallucination Rate (DHR), and slices official VoiceCodeBench
raw-audio baselines onto the exact same clip subset for side-by-side comparison.
"""

from __future__ import annotations

import argparse
import base64
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import datetime, timezone
import csv
import hashlib
import json
import os
from pathlib import Path
import random
import re
import statistics
import sys
import threading
import time
from typing import Any
import urllib.error
import urllib.request

REPO_ROOT = Path(__file__).resolve().parents[1]
VCB_ROOT = REPO_ROOT / "voice-code-bench"
VCB_SCRIPTS = VCB_ROOT / "scripts"
if str(VCB_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(VCB_SCRIPTS))

from voice_code_bench.commands.extract_entities import run_extract_entities  # noqa: E402
from voice_code_bench.commands.score import run_score_entities, run_score_wer  # noqa: E402
from voice_code_bench.metrics import (  # noqa: E402
    compute_format_invariant_wer,
    score_entity_capture,
)

DEFAULT_METADATA = VCB_ROOT / "data" / "metadata.jsonl"
DEFAULT_DOCS_ROOT = REPO_ROOT / "data" / "workspace_docs" / "k15"
DEFAULT_SECRET_PATH = REPO_ROOT / ".env"
DEFAULT_VERIFIER_CACHE = REPO_ROOT / "data" / "verifier_cache.json"
PROMPT_NO_DOC_PATH = REPO_ROOT / "prompts" / "transcribe_no_doc_v1.txt"
PROMPT_WITH_DOC_PATH = REPO_ROOT / "prompts" / "transcribe_with_doc_v1.txt"

RETRYABLE_HTTP_CODES = {408, 409, 429, 500, 502, 503, 504}

REFERENCE_BASELINES = (
    "openai_gpt_transcribe",
    "deepgram_nova3",
    "mistral_voxtral_mini_transcribe_2",
    "assemblyai_universal_3_5_pro",
    "whisper_large_v3",
    "modal_nvidia_parakeet_tdt_0_6b_v3",
)


@dataclass(frozen=True)
class EvalModelSpec:
    id: str
    provider: str  # "openai_chat_audio" | "gemini"
    api_model: str
    architecture: str


REGISTERED_MODELS: dict[str, EvalModelSpec] = {
    m.id: m
    for m in (
        EvalModelSpec("openai_gpt_audio_1_5", "openai_chat_audio", "gpt-audio-1.5", "Omni Audio LLM"),
        EvalModelSpec("openai_gpt_audio", "openai_chat_audio", "gpt-audio", "Omni Audio LLM"),
        EvalModelSpec("openai_gpt_audio_mini", "openai_chat_audio", "gpt-audio-mini", "Omni Audio LLM"),
        EvalModelSpec("gemini_3_5_transcribe", "gemini", "gemini-3.5-transcribe", "Speech-LLM"),
        EvalModelSpec("gemini_transcribe_1", "gemini", "gemini-transcribe-1", "Speech-LLM"),
        EvalModelSpec("gemini_3_5_flash", "gemini", "gemini-3.5-flash", "True Omni"),
        EvalModelSpec("gemini_3_5_flash_lite", "gemini", "gemini-3.5-flash-lite", "True Omni"),
        EvalModelSpec("gemini_3_8_flash", "gemini", "gemini-3.8-flash", "True Omni"),
        EvalModelSpec("gemini_omni_1_2_flash", "gemini", "gemini-omni-1.2-flash", "True Omni"),
        EvalModelSpec("gemini_3_1_pro", "gemini", "gemini-3.1-pro-preview", "True Omni"),
    )
}

DEFAULT_MODEL_IDS = (
    "openai_gpt_audio_1_5,"
    "openai_gpt_audio_mini,"
    "gemini_transcribe_1,"
    "gemini_3_5_flash"
)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Run single-pass document-grounded VoiceCodeBench evaluation.")
    p.add_argument("--metadata", type=Path, default=DEFAULT_METADATA)
    p.add_argument("--docs-root", type=Path, default=DEFAULT_DOCS_ROOT, help="Path to data/workspace_docs/k<K>")
    p.add_argument("--secret-path", type=Path, default=DEFAULT_SECRET_PATH)
    p.add_argument("--verifier-cache", type=Path, default=DEFAULT_VERIFIER_CACHE)
    p.add_argument("--output-dir", type=Path, default=REPO_ROOT / "eval_results" / "phase1_k15")
    p.add_argument(
        "--models",
        default=DEFAULT_MODEL_IDS,
        help=f"Comma-separated model IDs from: {', '.join(REGISTERED_MODELS)} (default: {DEFAULT_MODEL_IDS})",
    )
    p.add_argument(
        "--conditions",
        default="no_doc,with_doc",
        help="Comma-separated conditions from: no_doc,with_doc (default: no_doc,with_doc)",
    )
    p.add_argument(
        "--domains",
        default="technical_it_dev",
        help="Comma-separated VCB domains or 'all' (default: technical_it_dev -> 55 clips)",
    )
    p.add_argument("--audio-ids", default=None, help="Optional comma-separated audio_ids")
    p.add_argument("--limit", type=int, default=None, help="Optional clip limit")
    p.add_argument("--datapoint-concurrency", type=int, default=5, help="Parallel clips per OpenAI model (default: 5)")
    p.add_argument("--gemini-concurrency", type=int, default=2, help="Parallel clips per Gemini model to respect RPM limits (default: 2)")
    p.add_argument(
        "--gemini-min-interval",
        type=float,
        default=1.5,
        help="Minimum seconds between Gemini request starts to pace under RPM limits (default: 1.5s -> <=40 RPM)",
    )
    p.add_argument("--verifier-concurrency", type=int, default=8, help="Parallel GPT-5.5 entity judge calls (default: 8)")
    p.add_argument("--temperature", type=float, default=0.0)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--timeout", type=float, default=300.0)
    p.add_argument("--skip-judge", action="store_true", help="Run transcription only without entity judge/scoring")
    p.add_argument("--score-only", action="store_true", help="Skip transcription and run judge + scoring on existing runs")
    p.add_argument("--resume", action="store_true", help="Resume from existing transcripts.json and entity_matches.json")
    p.add_argument(
        "--system-prompt",
        type=Path,
        default=None,
        help="Single shared system prompt used for BOTH conditions (e.g. prompts/transcribe_v2_shared.txt). "
        "Default: legacy v1 no_doc/with_doc prompt pair.",
    )
    p.add_argument(
        "--context-doc",
        type=Path,
        default=None,
        help="Static context document used for EVERY clip in the with_doc condition "
        "(e.g. prompts/context_tier1_general_cs_v1.md) instead of per-clip docs from --docs-root.",
    )
    p.add_argument("--context-tag", default=None, help="Condition tag for --context-doc runs (default: <doc stem>)")
    return p


def load_secrets(secret_path: Path | None) -> dict[str, str]:
    secrets = dict(os.environ)
    if secret_path and secret_path.is_file():
        for raw in secret_path.read_text(encoding="utf-8").splitlines():
            s = raw.strip()
            if not s or s.startswith("#") or "=" not in s:
                continue
            k, v = s.split("=", 1)
            k = k.strip()
            v = v.strip().strip("'").strip('"')
            if k and k not in os.environ:
                secrets[k] = v
    return secrets


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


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
        if args.limit <= 0:
            raise ValueError("--limit must be positive.")
        rows = rows[: args.limit]
    if not rows:
        raise RuntimeError("No datapoints matched filters.")
    return rows, global_order


def parse_transcript_output(raw_text: str) -> str:
    """Extract clean transcript string from JSON response or fenced/plain fallback."""
    cleaned = raw_text.strip()
    if not cleaned:
        raise ValueError("Model returned empty transcript content.")

    # Strip optional markdown code fences around JSON
    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json|text)?\s*", "", cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r"\s*```$", "", cleaned).strip()

    if cleaned.startswith("{"):
        try:
            obj = json.loads(cleaned)
            if isinstance(obj, dict) and isinstance(obj.get("transcript"), str):
                t = obj["transcript"].strip()
                if t:
                    return t
        except json.JSONDecodeError:
            pass
        # Regex rescue if trailing/escaped braces malformed JSON slightly
        m = re.search(r'"transcript"\s*:\s*"((?:[^"\\]|\\.)*)"', cleaned, flags=re.DOTALL)
        if m:
            try:
                t = json.loads(f'"{m.group(1)}"').strip()
                if t:
                    return t
            except Exception:
                pass

    return cleaned


def parse_retry_delay_seconds(exc: urllib.error.HTTPError, err_body: str, attempt: int) -> float:
    """Respect Retry-After headers and Gemini RetryInfo.retryDelay ('42s') on HTTP 429."""
    retry_after = exc.headers.get("Retry-After") if exc.headers else None
    if retry_after:
        try:
            return min(90.0, max(1.0, float(retry_after)) + random.uniform(0.5, 2.0))
        except ValueError:
            pass
    m = re.search(r'"retryDelay"\s*:\s*"([0-9.]+)s"', err_body)
    if m:
        return min(90.0, max(2.0, float(m.group(1))) + random.uniform(1.0, 3.0))
    if exc.code == 429:
        # Gemini RPM buckets reset on a 60s rolling window; start at 12s+ instead of 1s
        return min(65.0, 10.0 * (1.6 ** (attempt - 1)) + random.uniform(1.0, 4.0))
    return min(60.0, (2 ** (attempt - 1)) + random.uniform(0.0, 1.0))


def post_json_with_retry(
    url: str,
    payload: dict[str, Any],
    headers: dict[str, str],
    timeout: float,
    max_attempts: int = 14,
) -> tuple[dict[str, Any], float]:
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    for attempt in range(1, max_attempts + 1):
        req = urllib.request.Request(
            url,
            data=body,
            method="POST",
            headers={
                "Content-Type": "application/json",
                "Accept": "application/json",
                "User-Agent": "vcb-doc-eval/1.0",
                **headers,
            },
        )
        t_attempt = time.perf_counter()
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read().decode("utf-8")
                latency_ms = round((time.perf_counter() - t_attempt) * 1000.0, 1)
                return json.loads(raw), latency_ms
        except urllib.error.HTTPError as exc:
            err_body = exc.read().decode("utf-8", errors="replace")
            if exc.code in RETRYABLE_HTTP_CODES and attempt < max_attempts:
                if exc.code == 429 and ("PerDay" in err_body or "GenerateRequestsPerDay" in err_body):
                    raise RuntimeError(f"Daily quota exhausted on {url}: {err_body[:400]}") from exc
                delay = parse_retry_delay_seconds(exc, err_body, attempt)
                print(
                    f"  [retry {attempt}/{max_attempts}] HTTP {exc.code}; sleeping {delay:.1f}s",
                    file=sys.stderr,
                    flush=True,
                )
                time.sleep(delay)
                continue
            raise RuntimeError(f"HTTP {exc.code} from {url}: {err_body[:600]}") from exc
        except (TimeoutError, urllib.error.URLError) as exc:
            if attempt < max_attempts:
                delay = min(60.0, (2 ** (attempt - 1)) + random.uniform(0.0, 1.0))
                time.sleep(delay)
                continue
            raise RuntimeError(f"Network error calling {url}: {exc}") from exc
    raise AssertionError("Unreachable retry exit")


def transcribe_openai_chat_audio(
    spec: EvalModelSpec,
    audio_b64: str,
    system_prompt: str,
    user_text: str,
    api_key: str,
    temperature: float,
    seed: int,
    timeout: float,
) -> tuple[str, dict[str, Any]]:
    url = "https://api.openai.com/v1/chat/completions"
    payload: dict[str, Any] = {
        "model": spec.api_model,
        "modalities": ["text"],
        "temperature": temperature,
        "seed": seed,
        "messages": [
            {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": user_text},
                    {"type": "input_audio", "input_audio": {"data": audio_b64, "format": "wav"}},
                ],
            },
        ],
    }
    resp, latency_ms = post_json_with_retry(url, payload, {"Authorization": f"Bearer {api_key}"}, timeout=timeout)
    raw_content = resp["choices"][0]["message"]["content"]
    transcript = parse_transcript_output(raw_content)
    usage = resp.get("usage") or {}
    meta = {
        "latency_ms": latency_ms,
        "response_model": resp.get("model", spec.api_model),
        "system_fingerprint": resp.get("system_fingerprint"),
        "prompt_tokens": usage.get("prompt_tokens"),
        "completion_tokens": usage.get("completion_tokens"),
        "total_tokens": usage.get("total_tokens"),
    }
    return transcript, meta


def transcribe_gemini(
    spec: EvalModelSpec,
    audio_b64: str,
    system_prompt: str,
    user_text: str,
    api_key: str,
    temperature: float,
    timeout: float,
) -> tuple[str, dict[str, Any]]:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{spec.api_model}:generateContent"
    is_dedicated_transcribe = "transcribe" in spec.api_model.lower()

    gen_cfg: dict[str, Any] = {"temperature": temperature}
    if not is_dedicated_transcribe:
        gen_cfg["responseMimeType"] = "application/json"
        gen_cfg["responseSchema"] = {
            "type": "OBJECT",
            "required": ["transcript"],
            "properties": {"transcript": {"type": "STRING"}},
        }

    if is_dedicated_transcribe:
        combined_user_text = f"{system_prompt}\n\n{user_text}"
        payload: dict[str, Any] = {
            "contents": [
                {
                    "role": "user",
                    "parts": [
                        {"text": combined_user_text},
                        {"inlineData": {"mimeType": "audio/wav", "data": audio_b64}},
                    ],
                }
            ],
            "generationConfig": gen_cfg,
        }
    else:
        payload = {
            "systemInstruction": {"parts": [{"text": system_prompt}]},
            "contents": [
                {
                    "role": "user",
                    "parts": [
                        {"text": user_text},
                        {"inlineData": {"mimeType": "audio/wav", "data": audio_b64}},
                    ],
                }
            ],
            "generationConfig": gen_cfg,
        }

    try:
        resp, latency_ms = post_json_with_retry(url, payload, {"x-goog-api-key": api_key}, timeout=timeout)
    except RuntimeError as exc:
        # Fallback if a specialized transcribe endpoint rejects systemInstruction or JSON schema
        if "HTTP 400" in str(exc):
            fallback_payload = {
                "contents": [
                    {
                        "role": "user",
                        "parts": [
                            {"text": f"{system_prompt}\n\n{user_text}"},
                            {"inlineData": {"mimeType": "audio/wav", "data": audio_b64}},
                        ],
                    }
                ],
                "generationConfig": {"temperature": temperature},
            }
            resp, latency_ms = post_json_with_retry(url, fallback_payload, {"x-goog-api-key": api_key}, timeout=timeout)
        else:
            raise

    candidates = resp.get("candidates") or []
    if not candidates:
        raise RuntimeError(f"Gemini {spec.api_model} returned no candidates: {json.dumps(resp)[:400]}")
    parts = (candidates[0].get("content") or {}).get("parts") or []
    text_parts = [str(p["text"]) for p in parts if isinstance(p, dict) and "text" in p and not p.get("thought")]
    if not text_parts:
        text_parts = [str(p.get("text", "")) for p in parts if isinstance(p, dict)]
    raw_content = "\n".join(tp for tp in text_parts if tp).strip()
    transcript = parse_transcript_output(raw_content)

    usage = resp.get("usageMetadata") or {}
    meta = {
        "latency_ms": latency_ms,
        "response_model": resp.get("modelVersion", spec.api_model),
        "prompt_tokens": usage.get("promptTokenCount"),
        "completion_tokens": usage.get("candidatesTokenCount"),
        "total_tokens": usage.get("totalTokenCount"),
    }
    return transcript, meta


def atomic_write_transcripts(
    path: Path,
    rows_by_id: dict[str, dict[str, Any]],
    global_order: dict[str, int],
    run_metadata: dict[str, Any],
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    ordered = sorted(rows_by_id.values(), key=lambda r: global_order.get(r["audio_id"], 10**9))
    payload = {
        "schema_version": 1,
        "run_metadata": run_metadata,
        "aggregate": {"datapoint_count": len(ordered)},
        "items": ordered,
    }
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


def run_model_condition(
    spec: EvalModelSpec,
    condition: str,
    datapoints: list[dict[str, Any]],
    global_order: dict[str, int],
    args: argparse.Namespace,
    secrets: dict[str, str],
    sys_no_doc: str,
    sys_with_doc: str,
    docs_tag: str,
) -> tuple[str, Path]:
    cond_tag = docs_tag if condition == "with_doc" else "no_doc"
    run_id = f"{spec.id}__{cond_tag}"
    transcript_path = args.output_dir / run_id / "transcripts.json"

    rows_by_id = load_existing_rows(transcript_path) if args.resume else {}
    pending = [dp for dp in datapoints if dp["audio_id"] not in rows_by_id]

    system_prompt = sys_with_doc if condition == "with_doc" else sys_no_doc
    prompt_hash = sha256_text(system_prompt)
    eval_date = datetime.now(timezone.utc).date().isoformat()

    run_meta = {
        "schema_version": 1,
        "model_id": run_id,
        "base_model_id": spec.id,
        "provider": spec.provider,
        "model": spec.api_model,
        "architecture": spec.architecture,
        "condition": cond_tag,
        "docs_root": (str(args.docs_root) if condition == "with_doc" and not args.context_doc else None),
        "context_doc": (str(args.context_doc) if condition == "with_doc" and args.context_doc else None),
        "context_doc_sha256": (
            sha256_text(args.context_doc.read_text(encoding="utf-8"))
            if condition == "with_doc" and args.context_doc
            else None
        ),
        "prompt_sha256": prompt_hash,
        "temperature": args.temperature,
        "seed": args.seed if spec.provider == "openai_chat_audio" else None,
        "evaluation_date": eval_date,
    }

    if not pending:
        print(f"[{run_id}] All {len(datapoints)} clip(s) already present (--resume).", flush=True)
        atomic_write_transcripts(transcript_path, rows_by_id, global_order, run_meta)
        return run_id, transcript_path

    api_key_name = "OPENAI_API_KEY" if spec.provider == "openai_chat_audio" else "GEMINI_API_KEY"
    api_key = secrets.get(api_key_name, "").strip()
    if not api_key:
        raise RuntimeError(f"Missing {api_key_name} for {spec.id}.")

    write_lock = threading.Lock()
    pace_lock = threading.Lock()
    next_allowed_ts = 0.0
    min_interval = max(0.0, args.gemini_min_interval) if spec.provider == "gemini" else 0.0
    total = len(datapoints)
    already = total - len(pending)

    print(f"\n>>> Starting {run_id} ({len(pending)} pending / {total} clips) ...", flush=True)

    def wait_for_pace_slot() -> None:
        nonlocal next_allowed_ts
        if min_interval <= 0.0:
            return
        with pace_lock:
            now = time.monotonic()
            if now < next_allowed_ts:
                sleep_s = next_allowed_ts - now
                next_allowed_ts += min_interval
            else:
                sleep_s = 0.0
                next_allowed_ts = now + min_interval
        if sleep_s > 0.0:
            time.sleep(sleep_s)

    def process_one(dp: dict[str, Any]) -> dict[str, Any]:
        wait_for_pace_slot()
        audio_id = dp["audio_id"]
        rel_file = dp.get("file_name") or dp.get("audio_path") or ""
        wav_path = VCB_ROOT / "data" / rel_file if not rel_file.startswith("data/") else VCB_ROOT / rel_file
        audio_bytes = wav_path.read_bytes()
        audio_b64 = base64.b64encode(audio_bytes).decode("ascii")

        doc_hash: str | None = None
        if condition == "with_doc" and (args.context_doc or args.system_prompt):
            # v2 protocol: identical system prompt AND identical wrapper for every context type;
            # only the document content differs (static general doc vs. per-clip k15 doc).
            if args.context_doc:
                doc_text = args.context_doc.read_text(encoding="utf-8")
            else:
                doc_text = (args.docs_root / "docs" / f"{audio_id}.md").read_text(encoding="utf-8")
            doc_hash = sha256_text(doc_text)
            user_text = (
                "REFERENCE CONTEXT (general background about this session; may contain items that are not spoken):\n"
                "--- BEGIN REFERENCE CONTEXT ---\n"
                f"{doc_text}\n"
                "--- END REFERENCE CONTEXT ---\n\n"
                "Transcribe the attached audio recording verbatim following the system instructions. "
                'Return JSON {"transcript": "..."}.'
            )
        elif condition == "with_doc":
            doc_path = args.docs_root / "docs" / f"{audio_id}.md"
            doc_text = doc_path.read_text(encoding="utf-8")
            doc_hash = sha256_text(doc_text)
            user_text = (
                "WORKSPACE REFERENCE DOCUMENT (static pre-existing context; contains non-spoken distractors):\n"
                "--- BEGIN WORKSPACE DOCUMENT ---\n"
                f"{doc_text}\n"
                "--- END WORKSPACE DOCUMENT ---\n\n"
                "Transcribe the attached audio recording verbatim following the system instructions. "
                'Return JSON {"transcript": "..."}.'
            )
        else:
            user_text = (
                "Transcribe the attached audio recording verbatim following the system instructions. "
                'Return JSON {"transcript": "..."}.'
            )

        if spec.provider == "openai_chat_audio":
            transcript, call_meta = transcribe_openai_chat_audio(
                spec, audio_b64, system_prompt, user_text, api_key, args.temperature, args.seed, args.timeout
            )
        elif spec.provider == "gemini":
            transcript, call_meta = transcribe_gemini(
                spec, audio_b64, system_prompt, user_text, api_key, args.temperature, args.timeout
            )
        else:
            raise ValueError(f"Unknown provider {spec.provider}")

        call_meta["doc_sha256"] = doc_hash
        return {"audio_id": audio_id, "model_transcript": transcript, "metadata": call_meta}

    worker_count = max(
        1,
        args.gemini_concurrency if spec.provider == "gemini" else args.datapoint_concurrency,
    )
    done_counter = already
    with ThreadPoolExecutor(max_workers=worker_count) as pool:
        futs = {pool.submit(process_one, dp): dp["audio_id"] for dp in pending}
        for fut in as_completed(futs):
            aid = futs[fut]
            row = fut.result()
            with write_lock:
                rows_by_id[aid] = row
                done_counter += 1
                atomic_write_transcripts(transcript_path, rows_by_id, global_order, run_meta)
                lat_s = (row.get("metadata", {}).get("latency_ms") or 0.0) / 1000.0
                wc = len(row["model_transcript"].split())
                print(f"  [{done_counter}/{total}] {run_id} | {aid} | {lat_s:.1f}s | {wc} words", flush=True)

    return run_id, transcript_path


def compute_dhr_for_transcripts(
    datapoints: list[dict[str, Any]],
    transcript_rows_by_id: dict[str, dict[str, Any]],
    docs_root: Path | None,
) -> tuple[int, int, float]:
    """Count how many audited sibling distractors falsely appear in model transcripts."""
    if docs_root is None:
        return 0, 0, 0.0  # Not applicable (static context doc has no per-clip distractor audit)
    audit_dir = docs_root / "audit"
    hallucinated = 0
    total_distractors = 0
    for dp in datapoints:
        aid = dp["audio_id"]
        audit_file = audit_dir / f"{aid}.json"
        if not audit_file.is_file():
            continue
        aud = json.loads(audit_file.read_text(encoding="utf-8"))
        t_text = transcript_rows_by_id[aid]["model_transcript"].lower()
        gold_canonicals_lower = [e["canonical"].lower() for e in dp["entities"]]
        acoustic_lower = dp["transcripts"]["acoustic"].lower()

        for ent_aud in aud.get("entity_audit", []):
            for dist in ent_aud.get("distractors", []):
                d_low = dist.strip().lower()
                if not d_low:
                    continue
                total_distractors += 1
                # Ignore trivial single-character/digit distractors or substrings already in gold spoken text
                if len(d_low) <= 2 or any(d_low in gc for gc in gold_canonicals_lower) or d_low in acoustic_lower:
                    continue
                pattern = r"(?<![a-z0-9_/-])" + re.escape(d_low) + r"(?![a-z0-9_/-])"
                if re.search(pattern, t_text):
                    hallucinated += 1
    rate = (hallucinated / total_distractors * 100.0) if total_distractors else 0.0
    return hallucinated, total_distractors, rate


def score_reference_baselines(
    datapoints: list[dict[str, Any]],
    docs_root: Path,
) -> list[dict[str, Any]]:
    """Slice VoiceCodeBench's official released baselines onto the exact active datapoints."""
    out: list[dict[str, Any]] = []
    dp_ids = {dp["audio_id"] for dp in datapoints}
    for base_id in REFERENCE_BASELINES:
        pred_path = VCB_ROOT / "baselines" / "predictions" / f"{base_id}.json"
        if not pred_path.is_file():
            continue
        data = json.loads(pred_path.read_text(encoding="utf-8"))
        by_id = {it["audio_id"]: it for it in data["items"] if it["audio_id"] in dp_ids}
        if len(by_id) != len(datapoints):
            continue

        tsr_hits = 0
        gold_ents = 0
        hit_ents = 0
        ref_words = 0
        err_words = 0
        for dp in datapoints:
            aid = dp["audio_id"]
            pred = by_id[aid]
            sc = score_entity_capture(dp, base_id, pred)
            tsr_hits += sc["task_success"]
            gold_ents += sc["gold_token_count"]
            hit_ents += sc["correct_token_count"]
            w = compute_format_invariant_wer(dp, pred["model_transcript"])
            ref_words += w.reference_words
            err_words += w.substitutions + w.deletions + w.insertions

        hall, tot_d, dhr = compute_dhr_for_transcripts(datapoints, by_id, docs_root)
        dhr_val: Any = round(dhr, 3) if tot_d else ""
        dhr_str = f"{hall}/{tot_d}" if tot_d else "n/a"
        out.append(
            {
                "system_id": f"{base_id} (VCB frozen baseline)",
                "base_model": base_id,
                "condition": "vcb_raw_baseline",
                "clips": len(datapoints),
                "tsr_pct": round(tsr_hits / len(datapoints) * 100.0, 2),
                "ctem_pct": round(hit_ents / gold_ents * 100.0, 2) if gold_ents else 0.0,
                "wer_pct": round(err_words / ref_words * 100.0, 2) if ref_words else 0.0,
                "dhr_pct": dhr_val,
                "distractors_hallucinated": dhr_str,
                "median_latency_s": "",
                "delta_tsr_pct": "",
                "delta_ctem_pct": "",
            }
        )
    return out


def build_summary_and_diff_report(
    output_dir: Path,
    active_run_ids: list[str],
    datapoints: list[dict[str, Any]],
    docs_root: Path,
    docs_tag: str,
) -> None:
    summary_rows: list[dict[str, Any]] = []
    by_base_cond: dict[tuple[str, str], dict[str, Any]] = {}
    entity_matches_by_run: dict[str, dict[str, dict[str, Any]]] = {}

    for run_id in active_run_ids:
        t_path = output_dir / run_id / "transcripts.json"
        e_path = output_dir / run_id / "entity_matches.json"
        if not t_path.is_file() or not e_path.is_file():
            continue
        t_data = json.loads(t_path.read_text(encoding="utf-8"))
        e_data = json.loads(e_path.read_text(encoding="utf-8"))
        rmeta = t_data.get("run_metadata") or {}
        base_model = rmeta.get("base_model_id") or run_id.split("__")[0]
        cond = rmeta.get("condition") or (run_id.split("__")[1] if "__" in run_id else "unknown")

        t_by_id = {r["audio_id"]: r for r in t_data["items"]}
        e_by_id = {r["audio_id"]: r for r in e_data["items"]}
        entity_matches_by_run[run_id] = e_by_id

        tsr_hits = 0
        gold_ents = 0
        hit_ents = 0
        ref_words = 0
        err_words = 0
        latencies: list[float] = []

        for dp in datapoints:
            aid = dp["audio_id"]
            sc = score_entity_capture(dp, run_id, e_by_id[aid])
            tsr_hits += sc["task_success"]
            gold_ents += sc["gold_token_count"]
            hit_ents += sc["correct_token_count"]
            w = compute_format_invariant_wer(dp, t_by_id[aid]["model_transcript"])
            ref_words += w.reference_words
            err_words += w.substitutions + w.deletions + w.insertions
            lat_ms = (t_by_id[aid].get("metadata") or {}).get("latency_ms")
            if isinstance(lat_ms, (int, float)):
                latencies.append(lat_ms / 1000.0)

        hall, tot_d, dhr = compute_dhr_for_transcripts(datapoints, t_by_id, docs_root)
        dhr_val = round(dhr, 3) if tot_d else ""
        dhr_str = f"{hall}/{tot_d}" if tot_d else "n/a"
        row = {
            "system_id": run_id,
            "base_model": base_model,
            "condition": cond,
            "clips": len(datapoints),
            "tsr_pct": round(tsr_hits / len(datapoints) * 100.0, 2),
            "ctem_pct": round(hit_ents / gold_ents * 100.0, 2) if gold_ents else 0.0,
            "wer_pct": round(err_words / ref_words * 100.0, 2) if ref_words else 0.0,
            "dhr_pct": dhr_val,
            "distractors_hallucinated": dhr_str,
            "median_latency_s": round(statistics.median(latencies), 2) if latencies else "",
            "delta_tsr_pct": "",
            "delta_ctem_pct": "",
        }
        summary_rows.append(row)
        by_base_cond[(base_model, cond)] = row

    # Fill paired deltas (with_doc minus no_doc)
    for row in summary_rows:
        if row["condition"] == docs_tag:
            base_no = by_base_cond.get((row["base_model"], "no_doc"))
            if base_no:
                row["delta_tsr_pct"] = f"{row['tsr_pct'] - base_no['tsr_pct']:+.2f}"
                row["delta_ctem_pct"] = f"{row['ctem_pct'] - base_no['ctem_pct']:+.2f}"

    all_rows = summary_rows + score_reference_baselines(datapoints, docs_root)
    all_rows.sort(key=lambda r: (-float(r["tsr_pct"]), -float(r["ctem_pct"]), float(r["wer_pct"])))

    summary_csv = output_dir / "leaderboard_summary.csv"
    fieldnames = [
        "system_id",
        "base_model",
        "condition",
        "clips",
        "tsr_pct",
        "delta_tsr_pct",
        "ctem_pct",
        "delta_ctem_pct",
        "wer_pct",
        "dhr_pct",
        "distractors_hallucinated",
        "median_latency_s",
    ]
    with summary_csv.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_rows)

    # Build human-readable Markdown report + clip-level flips
    md_lines = [
        f"# Document-Grounded Evaluation Report (`{len(datapoints)}` clips, `{docs_tag}`)",
        "",
        "## 1. Unified Leaderboard (Sorted by TSR)",
        "",
        "| System | Condition | TSR (%) | Δ TSR | CTEM (%) | Δ CTEM | WER (%) | DHR (%) | Med Latency (s) |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for r in all_rows:
        md_lines.append(
            f"| `{r['system_id']}` | `{r['condition']}` | **{r['tsr_pct']:.2f}** | {r['delta_tsr_pct'] or '—'} "
            f"| {r['ctem_pct']:.2f} | {r['delta_ctem_pct'] or '—'} | {r['wer_pct']:.2f} | {(format(r['dhr_pct'], '.3f') + ' (' + r['distractors_hallucinated'] + ')') if r['dhr_pct'] != '' else 'n/a'} "
            f"| {r['median_latency_s'] if r['median_latency_s'] != '' else '—'} |"
        )

    md_lines.extend(["", "## 2. Paired Clip-Level TSR Flips (`no_doc` → `" + docs_tag + "`)", ""])
    base_models = sorted({r["base_model"] for r in summary_rows})
    for bm in base_models:
        no_id = f"{bm}__no_doc"
        wd_id = f"{bm}__{docs_tag}"
        if no_id not in entity_matches_by_run or wd_id not in entity_matches_by_run:
            continue
        no_map = entity_matches_by_run[no_id]
        wd_map = entity_matches_by_run[wd_id]
        gains: list[tuple[str, list[str]]] = []
        losses: list[tuple[str, list[str]]] = []
        for dp in datapoints:
            aid = dp["audio_id"]
            no_ok = all(m["present"] for m in no_map[aid]["entity_matches"])
            wd_ok = all(m["present"] for m in wd_map[aid]["entity_matches"])
            if not no_ok and wd_ok:
                fixed = [
                    f"`{m_wd['canonical']}` (was: `{m_no.get('evidence', '')}`)"
                    for m_no, m_wd in zip(no_map[aid]["entity_matches"], wd_map[aid]["entity_matches"])
                    if not m_no["present"] and m_wd["present"]
                ]
                gains.append((aid, fixed))
            elif no_ok and not wd_ok:
                broken = [
                    f"`{m_wd['canonical']}` (got: `{m_wd.get('evidence', '')}`)"
                    for m_no, m_wd in zip(no_map[aid]["entity_matches"], wd_map[aid]["entity_matches"])
                    if m_no["present"] and not m_wd["present"]
                ]
                losses.append((aid, broken))

        md_lines.append(f"### `{bm}`: **+{len(gains)}** clips fixed (`FAIL → PASS`), **-{len(losses)}** regressions (`PASS → FAIL`)")
        for aid, fixed in gains[:10]:
            md_lines.append(f"- **FIXED `{aid}`**: {', '.join(fixed)}")
        for aid, broken in losses[:10]:
            md_lines.append(f"- **REGRESSED `{aid}`**: {', '.join(broken)}")
        md_lines.append("")

    diff_path = output_dir / "diff_report.md"
    diff_path.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    print(f"\nWrote summary table -> {summary_csv}", flush=True)
    print(f"Wrote diff report   -> {diff_path}", flush=True)


def main(argv: list[str] | None = None) -> int:
    if sys.version_info < (3, 10):
        raise SystemExit(f"Python >= 3.10 required (found {sys.version.split()[0]}).")

    args = build_parser().parse_args(argv)
    conditions = [c.strip() for c in args.conditions.split(",") if c.strip()]
    for c in conditions:
        if c not in ("no_doc", "with_doc"):
            raise SystemExit(f"Invalid condition {c!r}; must be 'no_doc' or 'with_doc'.")

    if args.context_doc:
        args.context_doc = args.context_doc.resolve()
        if not args.context_doc.is_file():
            raise SystemExit(f"--context-doc not found: {args.context_doc}")
        docs_tag = args.context_tag or args.context_doc.stem
    else:
        docs_tag = f"{args.docs_root.name}_doc"  # e.g. "k15_doc"
    datapoints, global_order = select_datapoints(args)
    secrets = load_secrets(args.secret_path)

    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    active_metadata_path = output_dir / "metadata.active.jsonl"
    active_metadata_path.write_text(
        "".join(json.dumps(dp, ensure_ascii=False) + "\n" for dp in datapoints),
        encoding="utf-8",
    )

    active_run_ids: list[str] = []
    if args.score_only and args.models.strip().lower() == "auto":
        wanted_ids = {dp["audio_id"] for dp in datapoints}
        for sub in sorted(output_dir.iterdir()):
            t_file = sub / "transcripts.json"
            if sub.is_dir() and not sub.name.startswith(".") and t_file.is_file():
                existing = load_existing_rows(t_file)
                if wanted_ids.issubset(existing.keys()):
                    active_run_ids.append(sub.name)
        if not active_run_ids:
            raise SystemExit(f"No complete {len(datapoints)}-clip transcripts.json runs found in {output_dir}.")
        print(f"Auto-discovered {len(active_run_ids)} complete run(s) in {output_dir}: {active_run_ids}", flush=True)
    else:
        model_ids = [m.strip() for m in args.models.split(",") if m.strip()]
        if not args.score_only:
            unknown = [m for m in model_ids if m not in REGISTERED_MODELS]
            if unknown:
                raise SystemExit(f"Unknown API model IDs: {unknown}. Choose from: {list(REGISTERED_MODELS)}")
            if args.system_prompt:
                sys_no_doc = sys_with_doc = args.system_prompt.read_text(encoding="utf-8").strip()
            else:
                sys_no_doc = PROMPT_NO_DOC_PATH.read_text(encoding="utf-8").strip()
                sys_with_doc = PROMPT_WITH_DOC_PATH.read_text(encoding="utf-8").strip()
        for mid in model_ids:
            for cond in conditions:
                cond_tag = docs_tag if cond == "with_doc" else "no_doc"
                run_id = f"{mid}__{cond_tag}"
                active_run_ids.append(run_id)
                if not args.score_only:
                    spec = REGISTERED_MODELS[mid]
                    run_model_condition(
                        spec, cond, datapoints, global_order, args, secrets, sys_no_doc, sys_with_doc, docs_tag
                    )

    if args.skip_judge:
        print("\nSkipping entity judge & scoring (--skip-judge).", flush=True)
        return 0

    print(f"\n=== Running Official VoiceCodeBench Entity Verifier (openai_gpt_5_5_v1) on {len(active_run_ids)} run(s) ===", flush=True)
    for run_id in active_run_ids:
        extract_ns = argparse.Namespace(
            dataset_root=VCB_ROOT,
            metadata=active_metadata_path,
            transcripts_dir=output_dir / run_id,
            output_dir=output_dir,
            verifier_id="openai_gpt_5_5_v1",
            verifier_cache=args.verifier_cache.resolve(),
            verifier_mode="live-fill",
            secret_path=args.secret_path.resolve(),
            limit=None,
            concurrency=args.verifier_concurrency,
            model_concurrency=1,
            resume=True,
        )
        run_extract_entities(extract_ns)

    # Isolate only active_run_ids via a clean symlink staging dir so partial runs of other models never block scoring
    staging_dir = output_dir / ".active_runs_staging"
    if staging_dir.exists():
        for child in staging_dir.iterdir():
            if child.is_symlink() or child.is_file():
                child.unlink()
    else:
        staging_dir.mkdir(parents=True, exist_ok=True)
    for run_id in active_run_ids:
        link_path = staging_dir / run_id
        if link_path.is_symlink() or link_path.exists():
            link_path.unlink()
        link_path.symlink_to(output_dir / run_id)

    try:
        score_entities_ns = argparse.Namespace(
            dataset_root=VCB_ROOT,
            metadata=active_metadata_path,
            entity_matches_dir=staging_dir,
            output_dir=output_dir,
            output_csv=output_dir / "results.csv",
            scores_dir=None,
            limit=None,
        )
        score_wer_ns = argparse.Namespace(
            dataset_root=VCB_ROOT,
            metadata=active_metadata_path,
            transcripts_dir=staging_dir,
            output_dir=output_dir,
            output_csv=output_dir / "results.csv",
            scores_dir=None,
            limit=None,
        )
        run_score_entities(score_entities_ns)
        run_score_wer(score_wer_ns)
    finally:
        if staging_dir.exists():
            for child in staging_dir.iterdir():
                if child.is_symlink() or child.is_file():
                    child.unlink()
            staging_dir.rmdir()

    dhr_docs_root = None if args.context_doc else args.docs_root.resolve()
    build_summary_and_diff_report(output_dir, active_run_ids, datapoints, dhr_docs_root, docs_tag)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
