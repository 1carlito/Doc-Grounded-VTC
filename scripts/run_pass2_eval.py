#!/usr/bin/env python3
"""Two-Pass Post-ASR Skill Evaluation on Frozen Pass-1 Raw-Audio STT Baselines.

Tests whether a lightweight Pass-2 text repair skill + repository entity doc
can rescue an audio-only STT baseline (e.g. `deepgram/nova-3`) that cannot accept
workspace documents in Pass 1, and compares `no_doc` vs `tier1_doc` vs `k15_doc`.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import json
import math
from pathlib import Path
import statistics
import sys
import threading
import time
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
VCB_ROOT = REPO_ROOT / "voice-code-bench"
sys.path.insert(0, str(REPO_ROOT / "scripts"))
sys.path.insert(0, str(VCB_ROOT / "scripts"))

from run_doc_eval import (  # noqa: E402
    atomic_write_transcripts,
    compute_dhr_for_transcripts,
    load_existing_rows,
    load_secrets,
    parse_transcript_output,
    post_json_with_retry,
    sha256_text,
)
from voice_code_bench.commands.extract_entities import run_extract_entities  # noqa: E402
from voice_code_bench.metrics import compute_format_invariant_wer, score_entity_capture  # noqa: E402

PASS2_PROMPT_PATH = REPO_ROOT / "prompts" / "pass2_repair_skill_v1.txt"
TIER1_DOC_PATH = REPO_ROOT / "prompts" / "context_tier1_general_cs_v1.md"
K15_ROOT_PATH = REPO_ROOT / "data" / "workspace_docs" / "k15"

PASS2_MODELS: dict[str, tuple[str, str]] = {
    # id -> (provider, api_model)
    "gpt_4_1_mini": ("openai", "gpt-4.1-mini"),
    "claude_haiku_4_5": ("anthropic", "claude-haiku-4-5-20251001"),
    "gemini_3_5_flash_lite": ("gemini", "gemini-3.5-flash-lite"),
    "gemini_3_5_flash": ("gemini", "gemini-3.5-flash"),
}


def exact_mcnemar(pass_a: dict[str, bool], pass_b: dict[str, bool]) -> tuple[int, int, float]:
    fixed = sum(1 for k in pass_a if not pass_a[k] and pass_b[k])
    broken = sum(1 for k in pass_a if pass_a[k] and not pass_b[k])
    n = fixed + broken
    if n == 0:
        return 0, 0, 1.0
    p = sum(math.comb(n, i) for i in range(0, min(fixed, broken) + 1)) / (2**n) * 2.0
    return fixed, broken, min(1.0, p)


def verify_zero_prompt_leakage(prompt_text: str, all_meta_rows: list[dict[str, Any]]) -> None:
    p_low = prompt_text.lower()
    leaks = []
    for dp in all_meta_rows:
        for ent in dp.get("entities", []):
            c = ent["canonical"].strip()
            if len(c) >= 4 and c.lower() in p_low:
                leaks.append((dp["audio_id"], c))
    if leaks:
        raise RuntimeError(f"Prompt leakage detected ({len(leaks)} hits): {leaks[:5]}")


def call_openai_text_pass2(
    api_model: str,
    system_prompt: str,
    user_text: str,
    api_key: str,
    temperature: float = 0.0,
    timeout: float = 120.0,
) -> tuple[str, dict[str, Any]]:
    url = "https://api.openai.com/v1/chat/completions"
    payload: dict[str, Any] = {
        "model": api_model,
        "temperature": temperature,
        "seed": 42,
        "response_format": {
            "type": "json_schema",
            "json_schema": {
                "name": "repaired_transcript",
                "strict": True,
                "schema": {
                    "type": "object",
                    "properties": {"transcript": {"type": "string"}},
                    "required": ["transcript"],
                    "additionalProperties": False,
                },
            },
        },
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_text},
        ],
    }
    resp, latency_ms = post_json_with_retry(url, payload, {"Authorization": f"Bearer {api_key}"}, timeout=timeout)
    raw_content = resp["choices"][0]["message"]["content"]
    transcript = parse_transcript_output(raw_content)
    usage = resp.get("usage") or {}
    meta = {
        "latency_ms": latency_ms,
        "response_model": resp.get("model", api_model),
        "system_fingerprint": resp.get("system_fingerprint"),
        "prompt_tokens": usage.get("prompt_tokens"),
        "completion_tokens": usage.get("completion_tokens"),
        "total_tokens": usage.get("total_tokens"),
    }
    return transcript, meta


def call_anthropic_text_pass2(
    api_model: str,
    system_prompt: str,
    user_text: str,
    api_key: str,
    temperature: float = 0.0,
    timeout: float = 120.0,
) -> tuple[str, dict[str, Any]]:
    url = "https://api.anthropic.com/v1/messages"
    payload: dict[str, Any] = {
        "model": api_model,
        "max_tokens": 1024,
        "temperature": temperature,
        "system": system_prompt,
        "messages": [{"role": "user", "content": user_text}],
    }
    headers = {"x-api-key": api_key, "anthropic-version": "2023-06-01"}
    resp, latency_ms = post_json_with_retry(url, payload, headers, timeout=timeout)
    blocks = resp.get("content") or []
    raw_content = "\n".join(str(b.get("text", "")) for b in blocks if isinstance(b, dict) and b.get("type") == "text").strip()
    transcript = parse_transcript_output(raw_content)
    usage = resp.get("usage") or {}
    in_tok = usage.get("input_tokens") or 0
    out_tok = usage.get("output_tokens") or 0
    meta = {
        "latency_ms": latency_ms,
        "response_model": resp.get("model", api_model),
        "prompt_tokens": in_tok,
        "completion_tokens": out_tok,
        "total_tokens": in_tok + out_tok,
    }
    return transcript, meta


def call_gemini_text_pass2(
    api_model: str,
    system_prompt: str,
    user_text: str,
    api_key: str,
    temperature: float = 0.0,
    timeout: float = 120.0,
) -> tuple[str, dict[str, Any]]:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{api_model}:generateContent"
    gen_cfg: dict[str, Any] = {
        "temperature": temperature,
        "responseMimeType": "application/json",
        "responseSchema": {
            "type": "OBJECT",
            "required": ["transcript"],
            "properties": {"transcript": {"type": "STRING"}},
        },
    }
    payload = {
        "systemInstruction": {"parts": [{"text": system_prompt}]},
        "contents": [{"role": "user", "parts": [{"text": user_text}]}],
        "generationConfig": gen_cfg,
    }
    resp, latency_ms = post_json_with_retry(url, payload, {"x-goog-api-key": api_key}, timeout=timeout)
    candidates = resp.get("candidates") or []
    if not candidates:
        raise RuntimeError(f"Gemini {api_model} returned no candidates: {json.dumps(resp)[:400]}")
    parts = (candidates[0].get("content") or {}).get("parts") or []
    text_parts = [str(p["text"]) for p in parts if isinstance(p, dict) and "text" in p and not p.get("thought")]
    if not text_parts:
        text_parts = [str(p.get("text", "")) for p in parts if isinstance(p, dict)]
    raw_content = "\n".join(tp for tp in text_parts if tp).strip()
    transcript = parse_transcript_output(raw_content)

    usage = resp.get("usageMetadata") or {}
    meta = {
        "latency_ms": latency_ms,
        "response_model": resp.get("modelVersion", api_model),
        "prompt_tokens": usage.get("promptTokenCount"),
        "completion_tokens": usage.get("candidatesTokenCount"),
        "total_tokens": usage.get("totalTokenCount"),
    }
    return transcript, meta


def build_user_text(raw_transcript: str, condition: str, audio_id: str) -> tuple[str, str | None]:
    if condition == "no_doc":
        return (
            "RAW FIRST-PASS STT TRANSCRIPT:\n"
            "--- BEGIN RAW TRANSCRIPT ---\n"
            f"{raw_transcript}\n"
            "--- END RAW TRANSCRIPT ---\n\n"
            "Repair and format the transcript verbatim following the system instructions. "
            'Return JSON {"transcript": "..."}.',
            None,
        )
    if condition == "tier1_doc":
        doc_text = TIER1_DOC_PATH.read_text(encoding="utf-8")
    elif condition == "k15_doc":
        doc_text = (K15_ROOT_PATH / "docs" / f"{audio_id}.md").read_text(encoding="utf-8")
    else:
        raise ValueError(f"Unknown condition: {condition}")

    doc_hash = sha256_text(doc_text)
    user_text = (
        "REFERENCE CONTEXT (general background about this session; may contain items that are not spoken):\n"
        "--- BEGIN REFERENCE CONTEXT ---\n"
        f"{doc_text}\n"
        "--- END REFERENCE CONTEXT ---\n\n"
        "RAW FIRST-PASS STT TRANSCRIPT:\n"
        "--- BEGIN RAW TRANSCRIPT ---\n"
        f"{raw_transcript}\n"
        "--- END RAW TRANSCRIPT ---\n\n"
        "Repair and format the transcript verbatim following the system instructions. "
        'Return JSON {"transcript": "..."}.'
    )
    return user_text, doc_hash


def main() -> int:
    parser = argparse.ArgumentParser(description="Run 2-pass post-ASR repair skill evaluation.")
    parser.add_argument("--pass1-baseline", default="deepgram_nova3", help="Frozen VCB baseline ID")
    parser.add_argument("--pass2-models", default="claude_haiku_4_5,gpt_4_1_mini")
    parser.add_argument("--conditions", default="no_doc,tier1_doc,k15_doc")
    parser.add_argument("--output-dir", type=Path, default=REPO_ROOT / "eval_results" / "pass2_skill_eval")
    parser.add_argument("--secret-path", type=Path, default=REPO_ROOT / ".env")
    parser.add_argument("--verifier-cache", type=Path, default=REPO_ROOT / "data" / "verifier_cache.json")
    parser.add_argument("--concurrency", type=int, default=6)
    parser.add_argument("--verifier-concurrency", type=int, default=12)
    parser.add_argument("--resume", action="store_true", default=True)
    args = parser.parse_args()

    all_meta = [
        json.loads(line)
        for line in (VCB_ROOT / "data" / "metadata.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    datapoints = [r for r in all_meta if r["domain"] == "technical_it_dev"]
    global_order = {dp["audio_id"]: idx for idx, dp in enumerate(datapoints)}

    system_prompt = PASS2_PROMPT_PATH.read_text(encoding="utf-8").strip()
    verify_zero_prompt_leakage(system_prompt, all_meta)
    prompt_hash = sha256_text(system_prompt)

    pass1_path = VCB_ROOT / "baselines" / "predictions" / f"{args.pass1_baseline}.json"
    pass1_data = json.loads(pass1_path.read_text(encoding="utf-8"))
    pass1_by_id = {it["audio_id"]: it for it in pass1_data["items"] if it["audio_id"] in global_order}
    if len(pass1_by_id) != len(datapoints):
        raise RuntimeError(f"Expected {len(datapoints)} clips in {pass1_path}, found {len(pass1_by_id)}")

    secrets = load_secrets(args.secret_path)
    openai_key = secrets.get("OPENAI_API_KEY", "").strip()
    anthropic_key = secrets.get("ANTHROPIC_API_KEY", "").strip()
    gemini_key = secrets.get("GEMINI_API_KEY", "").strip()

    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    active_meta_path = output_dir / "metadata.active.jsonl"
    active_meta_path.write_text(
        "".join(json.dumps(dp, ensure_ascii=False) + "\n" for dp in datapoints),
        encoding="utf-8",
    )

    p2_models = [m.strip() for m in args.pass2_models.split(",") if m.strip()]
    conds = [c.strip() for c in args.conditions.split(",") if c.strip()]
    run_ids: list[str] = []

    for m_id in p2_models:
        provider, api_model = PASS2_MODELS[m_id]
        for cond in conds:
            run_id = f"{args.pass1_baseline}__p2_{m_id}__{cond}"
            run_ids.append(run_id)
            t_path = output_dir / run_id / "transcripts.json"
            rows_by_id = load_existing_rows(t_path) if args.resume else {}
            pending = [dp for dp in datapoints if dp["audio_id"] not in rows_by_id]

            run_meta = {
                "schema_version": 1,
                "model_id": run_id,
                "pass1_baseline": args.pass1_baseline,
                "pass2_model_id": m_id,
                "pass2_provider": provider,
                "pass2_api_model": api_model,
                "condition": cond,
                "prompt_sha256": prompt_hash,
                "temperature": 0.0,
                "evaluation_date": datetime.now(timezone.utc).date().isoformat(),
            }

            if not pending:
                print(f"[{run_id}] All {len(datapoints)} clips cached (--resume).", flush=True)
                atomic_write_transcripts(t_path, rows_by_id, global_order, run_meta)
                continue

            print(f"\n>>> Running Pass-2 {run_id} ({len(pending)}/{len(datapoints)} pending) ...", flush=True)
            write_lock = threading.Lock()
            done_cnt = len(datapoints) - len(pending)

            def work(dp: dict[str, Any]) -> dict[str, Any]:
                aid = dp["audio_id"]
                raw_tx = pass1_by_id[aid]["model_transcript"]
                u_text, d_hash = build_user_text(raw_tx, cond, aid)
                if provider == "openai":
                    if not openai_key:
                        raise RuntimeError("Missing OPENAI_API_KEY")
                    repaired_tx, c_meta = call_openai_text_pass2(api_model, system_prompt, u_text, openai_key, 0.0)
                elif provider == "anthropic":
                    if not anthropic_key:
                        raise RuntimeError("Missing ANTHROPIC_API_KEY")
                    repaired_tx, c_meta = call_anthropic_text_pass2(api_model, system_prompt, u_text, anthropic_key, 0.0)
                elif provider == "gemini":
                    if not gemini_key:
                        raise RuntimeError("Missing GEMINI_API_KEY")
                    repaired_tx, c_meta = call_gemini_text_pass2(api_model, system_prompt, u_text, gemini_key, 0.0)
                else:
                    raise ValueError(f"Unknown provider: {provider}")
                c_meta["doc_sha256"] = d_hash
                return {"audio_id": aid, "model_transcript": repaired_tx, "metadata": c_meta}

            with ThreadPoolExecutor(max_workers=args.concurrency) as pool:
                futs = {pool.submit(work, dp): dp["audio_id"] for dp in pending}
                for fut in as_completed(futs):
                    row = fut.result()
                    with write_lock:
                        rows_by_id[row["audio_id"]] = row
                        done_cnt += 1
                        atomic_write_transcripts(t_path, rows_by_id, global_order, run_meta)
                        lat_s = (row["metadata"].get("latency_ms") or 0.0) / 1000.0
                        print(f"  [{done_cnt}/{len(datapoints)}] {run_id} | {row['audio_id']} | {lat_s:.2f}s", flush=True)

    # Score with official VoiceCodeBench gpt-5.5 entity verifier
    print(f"\n=== Scoring {len(run_ids)} Pass-2 run(s) with official VoiceCodeBench verifier ===", flush=True)
    for run_id in run_ids:
        extract_ns = argparse.Namespace(
            dataset_root=VCB_ROOT,
            metadata=active_meta_path,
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

    # Summarize Raw Pass-1 vs all Pass-2 conditions
    raw_passed: dict[str, bool] = {}
    ge_raw = he_raw = rw_raw = ew_raw = 0
    for dp in datapoints:
        aid = dp["audio_id"]
        sc = score_entity_capture(dp, args.pass1_baseline, pass1_by_id[aid])
        raw_passed[aid] = bool(sc["task_success"])
        ge_raw += sc["gold_token_count"]
        he_raw += sc["correct_token_count"]
        w = compute_format_invariant_wer(dp, pass1_by_id[aid]["model_transcript"])
        rw_raw += w.reference_words
        ew_raw += w.substitutions + w.deletions + w.insertions
    raw_h, raw_tot_d, raw_dhr = compute_dhr_for_transcripts(datapoints, pass1_by_id, K15_ROOT_PATH)

    summary = {
        "pass1_raw": {
            "system": args.pass1_baseline,
            "tsr": round(100.0 * sum(raw_passed.values()) / len(datapoints), 2),
            "clips_passed": sum(raw_passed.values()),
            "ctem": round(100.0 * he_raw / ge_raw, 2),
            "entities_hit": he_raw,
            "wer": round(100.0 * ew_raw / rw_raw, 2),
            "dhr": round(raw_dhr, 3),
            "dhr_hits": raw_h,
        },
        "pass2_runs": {},
    }

    print("\n=== PASS-2 SUMMARY vs. RAW PASS-1 ===")
    print(
        f"RAW {args.pass1_baseline:38s} | TSR={summary['pass1_raw']['tsr']:5.2f}% "
        f"({summary['pass1_raw']['clips_passed']}/55) | CTEM={summary['pass1_raw']['ctem']:5.2f}% "
        f"| WER={summary['pass1_raw']['wer']:5.2f}% | DHR={raw_h}/{raw_tot_d}"
    )

    for run_id in run_ids:
        t_items = {
            x["audio_id"]: x
            for x in json.loads((output_dir / run_id / "transcripts.json").read_text(encoding="utf-8"))["items"]
        }
        e_items = {
            x["audio_id"]: x
            for x in json.loads((output_dir / run_id / "entity_matches.json").read_text(encoding="utf-8"))["items"]
        }
        passed: dict[str, bool] = {}
        ge = he = rw = ew = 0
        lats: list[float] = []
        ptoks = ctoks = ttoks = 0
        for dp in datapoints:
            aid = dp["audio_id"]
            sc = score_entity_capture(dp, run_id, e_items[aid])
            passed[aid] = bool(sc["task_success"])
            ge += sc["gold_token_count"]
            he += sc["correct_token_count"]
            w = compute_format_invariant_wer(dp, t_items[aid]["model_transcript"])
            rw += w.reference_words
            ew += w.substitutions + w.deletions + w.insertions
            md = t_items[aid].get("metadata") or {}
            if isinstance(md.get("latency_ms"), (int, float)):
                lats.append(md["latency_ms"] / 1000.0)
            ptoks += md.get("prompt_tokens") or 0
            ctoks += md.get("completion_tokens") or 0
            ttoks += md.get("total_tokens") or 0

        h_cnt, tot_d, dhr = compute_dhr_for_transcripts(datapoints, t_items, K15_ROOT_PATH)
        fixed, broken, p_val = exact_mcnemar(raw_passed, passed)
        res = {
            "tsr": round(100.0 * sum(passed.values()) / len(datapoints), 2),
            "clips_passed": sum(passed.values()),
            "delta_tsr": round(100.0 * sum(passed.values()) / len(datapoints) - summary["pass1_raw"]["tsr"], 2),
            "fixed_vs_raw": fixed,
            "broken_vs_raw": broken,
            "mcnemar_p_vs_raw": p_val,
            "ctem": round(100.0 * he / ge, 2),
            "entities_hit": he,
            "wer": round(100.0 * ew / rw, 2),
            "dhr": round(dhr, 3),
            "dhr_hits": h_cnt,
            "median_pass2_latency_s": round(statistics.median(lats), 2) if lats else None,
            "prompt_tokens": ptoks,
            "completion_tokens": ctoks,
            "total_tokens": ttoks,
        }
        summary["pass2_runs"][run_id] = res
        print(
            f"{run_id:42s} | TSR={res['tsr']:5.2f}% ({res['clips_passed']}/55, +{fixed}/-{broken}, p={p_val:.2e}) "
            f"| CTEM={res['ctem']:5.2f}% | WER={res['wer']:5.2f}% | DHR={h_cnt}/{tot_d} "
            f"| MedLat={res['median_pass2_latency_s']}s | pTok={ptoks} tTok={ttoks}"
        )

    (output_dir / "pass2_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
