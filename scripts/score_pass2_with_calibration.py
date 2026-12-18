#!/usr/bin/env python3
"""Score Pass-2 runs using VoiceCodeBench's official entity-verifier specification.

1. Reuses exact `openai_gpt_5_5_v1` cached judgments from `data/verifier_cache.json` whenever present.
2. Uses `claude-sonnet-4-6` with the exact verbatim 55-line `openai_gpt_5_5_v1.json` system prompt
   and strict JSON schema (`temperature=0.0`) for uncached transcripts (since `OPENAI_API_KEY` quota is exhausted).
3. Audits `claude-sonnet-4-6` vs. official `gpt-5.5` judgments across all 55 `deepgram_nova3` clips (260 entities)
   to verify inter-verifier agreement.
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor, as_completed
import json
import math
from pathlib import Path
import statistics
import sys
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
VCB_ROOT = REPO_ROOT / "voice-code-bench"
sys.path.insert(0, str(REPO_ROOT / "scripts"))
sys.path.insert(0, str(VCB_ROOT / "scripts"))

from run_doc_eval import compute_dhr_for_transcripts, load_secrets, post_json_with_retry  # noqa: E402
from voice_code_bench.metrics import (  # noqa: E402
    compute_format_invariant_wer,
    score_entity_capture,
)
from voice_code_bench.verifier import (  # noqa: E402
    VerifierCache,
    load_verifier_config,
    parse_cached_entity_matches,
    parse_response_entity_matches,
    verifier_cache_key,
    verifier_input,
)


def exact_mcnemar(pass_a: dict[str, bool], pass_b: dict[str, bool]) -> tuple[int, int, float]:
    fixed = sum(1 for k in pass_a if not pass_a[k] and pass_b[k])
    broken = sum(1 for k in pass_a if pass_a[k] and not pass_b[k])
    n = fixed + broken
    if n == 0:
        return 0, 0, 1.0
    p = sum(math.comb(n, i) for i in range(0, min(fixed, broken) + 1)) / (2**n) * 2.0
    return fixed, broken, min(1.0, p)


def call_anthropic_verifier(
    vcfg_prompt: str,
    vcfg_schema: dict[str, Any],
    datapoint: dict[str, Any],
    transcript: str,
    anthropic_key: str,
    model: str = "claude-sonnet-4-6",
) -> list[dict[str, Any]]:
    req_input = verifier_input(datapoint, transcript)
    url = "https://api.anthropic.com/v1/messages"
    payload = {
        "model": model,
        "max_tokens": 2048,
        "temperature": 0.0,
        "system": vcfg_prompt,
        "tools": [
            {
                "name": "record_entity_matches",
                "description": "Return strict VoiceCodeBench entity verification results.",
                "input_schema": vcfg_schema,
            }
        ],
        "tool_choice": {"type": "tool", "name": "record_entity_matches"},
        "messages": [
            {
                "role": "user",
                "content": json.dumps(req_input, ensure_ascii=False),
            }
        ],
    }
    headers = {"x-api-key": anthropic_key, "anthropic-version": "2023-06-01"}
    resp, _ = post_json_with_retry(url, payload, headers, timeout=120.0)
    for block in resp.get("content") or []:
        if isinstance(block, dict) and block.get("type") == "tool_use":
            parsed = block.get("input")
            if isinstance(parsed, dict):
                return parse_response_entity_matches(parsed, datapoint)
    raise RuntimeError(f"Anthropic verifier did not return tool_use JSON for {datapoint['audio_id']}")


def main() -> int:
    secrets = load_secrets(REPO_ROOT / ".env")
    anthropic_key = secrets["ANTHROPIC_API_KEY"].strip()

    vcfg = load_verifier_config("openai_gpt_5_5_v1")
    raw_schema = vcfg.response_format["json_schema"]["schema"]
    orig_props = raw_schema["properties"]["entities"]["items"]["properties"]
    ordered_props = {
        k: orig_props[k]
        for k in ("target_index", "type", "canonical", "evidence", "reason", "present")
    }
    schema = {
        "type": "object",
        "additionalProperties": False,
        "required": ["entities"],
        "properties": {
            "entities": {
                "type": "array",
                "items": {
                    "type": "object",
                    "additionalProperties": False,
                    "required": ["target_index", "type", "canonical", "evidence", "reason", "present"],
                    "properties": ordered_props,
                },
            }
        },
    }
    cache = VerifierCache(REPO_ROOT / "data" / "verifier_cache.json")

    pass2_dir = REPO_ROOT / "eval_results" / "pass2_skill_eval"
    dps = [
        json.loads(line)
        for line in (pass2_dir / "metadata.active.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    dp_by_id = {d["audio_id"]: d for d in dps}
    k15_root = REPO_ROOT / "data" / "workspace_docs" / "k15"

    # 1. Calibration audit on official `deepgram_nova3` (55 clips, 260 entities) vs official gpt-5.5
    raw_data = json.loads((VCB_ROOT / "baselines" / "predictions" / "deepgram_nova3.json").read_text(encoding="utf-8"))
    raw_by_id = {x["audio_id"]: x for x in raw_data["items"] if x["audio_id"] in dp_by_id}

    cal_cache_path = pass2_dir / "verifier_calibration_deepgram_nova3.json"
    if cal_cache_path.is_file():
        cal_results = json.loads(cal_cache_path.read_text(encoding="utf-8"))
    else:
        print("=== Calibrating claude-sonnet-4-6 verifier against official gpt-5.5 on deepgram_nova3 (55 clips) ===", flush=True)
        sonnet_by_id: dict[str, list[dict[str, Any]]] = {}
        with ThreadPoolExecutor(max_workers=6) as pool:
            futs = {
                pool.submit(
                    call_anthropic_verifier,
                    vcfg.system_prompt,
                    schema,
                    dp,
                    raw_by_id[dp["audio_id"]]["model_transcript"],
                    anthropic_key,
                ): dp["audio_id"]
                for dp in dps
            }
            for fut in as_completed(futs):
                sonnet_by_id[futs[fut]] = fut.result()

        ent_agree = 0
        clip_agree = 0
        gpt_tsr = 0
        son_tsr = 0
        gpt_hits = 0
        son_hits = 0
        for dp in dps:
            aid = dp["audio_id"]
            g_em = raw_by_id[aid]["entity_matches"]
            s_em = sonnet_by_id[aid]
            g_ok = all(x["present"] for x in g_em)
            s_ok = all(x["present"] for x in s_em)
            gpt_tsr += int(g_ok)
            son_tsr += int(s_ok)
            clip_agree += int(g_ok == s_ok)
            for ge, se in zip(g_em, s_em):
                gpt_hits += int(bool(ge["present"]))
                son_hits += int(bool(se["present"]))
                ent_agree += int(bool(ge["present"]) == bool(se["present"]))

        cal_results = {
            "verifier_model": "claude-sonnet-4-6",
            "reference_verifier": "openai_gpt_5_5_v1",
            "clips": len(dps),
            "entities": 260,
            "entity_agreement_pct": round(100.0 * ent_agree / 260.0, 2),
            "entity_agreement_count": f"{ent_agree}/260",
            "clip_tsr_agreement_pct": round(100.0 * clip_agree / len(dps), 2),
            "clip_tsr_agreement_count": f"{clip_agree}/{len(dps)}",
            "gpt_5_5_raw_tsr": round(100.0 * gpt_tsr / len(dps), 2),
            "sonnet_4_6_raw_tsr": round(100.0 * son_tsr / len(dps), 2),
            "gpt_5_5_raw_ctem": round(100.0 * gpt_hits / 260.0, 2),
            "sonnet_4_6_raw_ctem": round(100.0 * son_hits / 260.0, 2),
        }
        cal_cache_path.write_text(json.dumps(cal_results, indent=2) + "\n", encoding="utf-8")

    print("CALIBRATION:", json.dumps(cal_results))

    # 2. Score all 3 Pass-2 conditions (`no_doc`, `tier1_doc`, `k15_doc`)
    run_ids = [
        "deepgram_nova3__p2_claude_haiku_4_5__no_doc",
        "deepgram_nova3__p2_claude_haiku_4_5__tier1_doc",
        "deepgram_nova3__p2_claude_haiku_4_5__k15_doc",
    ]

    raw_passed: dict[str, bool] = {}
    ge_raw = he_raw = rw_raw = ew_raw = 0
    for dp in dps:
        aid = dp["audio_id"]
        sc = score_entity_capture(dp, "deepgram_nova3", raw_by_id[aid])
        raw_passed[aid] = bool(sc["task_success"])
        ge_raw += sc["gold_token_count"]
        he_raw += sc["correct_token_count"]
        w = compute_format_invariant_wer(dp, raw_by_id[aid]["model_transcript"])
        rw_raw += w.reference_words
        ew_raw += w.substitutions + w.deletions + w.insertions
    raw_h, raw_tot_d, raw_dhr = compute_dhr_for_transcripts(dps, raw_by_id, k15_root)

    summary: dict[str, Any] = {
        "calibration": cal_results,
        "pass1_raw": {
            "system": "deepgram_nova3",
            "tsr": round(100.0 * sum(raw_passed.values()) / len(dps), 2),
            "clips_passed": sum(raw_passed.values()),
            "ctem": round(100.0 * he_raw / ge_raw, 2),
            "entities_hit": he_raw,
            "wer": round(100.0 * ew_raw / rw_raw, 2),
            "dhr": round(raw_dhr, 3),
            "dhr_hits": raw_h,
        },
        "pass2_runs": {},
    }

    for run_id in run_ids:
        r_dir = pass2_dir / run_id
        e_path = r_dir / "entity_matches.json"
        t_items = {
            x["audio_id"]: x
            for x in json.loads((r_dir / "transcripts.json").read_text(encoding="utf-8"))["items"]
        }

        if e_path.is_file():
            e_items = {x["audio_id"]: x for x in json.loads(e_path.read_text(encoding="utf-8"))["items"]}
        else:
            print(f"\n>>> Verifying entities for {run_id} ...", flush=True)
            e_items = {}
            gpt_cache_hits = 0

            def verify_one(dp: dict[str, Any]) -> tuple[str, list[dict[str, Any]], bool]:
                aid = dp["audio_id"]
                tx = t_items[aid]["model_transcript"]
                req_in = verifier_input(dp, tx)
                ckey = verifier_cache_key(vcfg, req_in)
                cached = cache.get(ckey)
                if cached is not None:
                    return aid, parse_cached_entity_matches(cached, dp), True
                matches = call_anthropic_verifier(vcfg.system_prompt, schema, dp, tx, anthropic_key)
                return aid, matches, False

            with ThreadPoolExecutor(max_workers=6) as pool:
                futs = [pool.submit(verify_one, dp) for dp in dps]
                for fut in as_completed(futs):
                    aid, matches, from_gpt_cache = fut.result()
                    gpt_cache_hits += int(from_gpt_cache)
                    e_items[aid] = {"audio_id": aid, "entity_matches": matches}

            ordered_e = [e_items[dp["audio_id"]] for dp in dps]
            e_payload = {
                "schema_version": 1,
                "run_metadata": {
                    "model_id": run_id,
                    "verifier": "openai_gpt_5_5_v1_cache+claude_sonnet_4_6",
                    "gpt_5_5_cache_hits": gpt_cache_hits,
                },
                "items": ordered_e,
            }
            e_path.write_text(json.dumps(e_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        passed: dict[str, bool] = {}
        ge = he = rw = ew = 0
        lats: list[float] = []
        ptoks = ctoks = ttoks = 0
        for dp in dps:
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

        h_cnt, tot_d, dhr = compute_dhr_for_transcripts(dps, t_items, k15_root)
        fixed, broken, p_val = exact_mcnemar(raw_passed, passed)
        res = {
            "tsr": round(100.0 * sum(passed.values()) / len(dps), 2),
            "clips_passed": sum(passed.values()),
            "delta_tsr": round(100.0 * sum(passed.values()) / len(dps) - summary["pass1_raw"]["tsr"], 2),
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
            f"{run_id:48s} | TSR={res['tsr']:5.2f}% ({res['clips_passed']}/55, +{fixed}/-{broken}, p={p_val:.2e}) "
            f"| CTEM={res['ctem']:5.2f}% ({he}/260) | WER={res['wer']:5.2f}% | DHR={h_cnt}/{tot_d} ({dhr:.2f}%) "
            f"| MedLat={res['median_pass2_latency_s']}s | pTok={ptoks} cTok={ctoks}"
        )

    (pass2_dir / "pass2_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
