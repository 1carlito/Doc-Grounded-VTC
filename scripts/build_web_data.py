#!/usr/bin/env python3
"""Generate docs/data/report_data.js deterministically from eval_results/ and VCB baselines.

Re-run anytime (including after scoring `eval_results/helper_doc_eval_gpu`) to refresh
all charts, Table 1 rows, per-entity heatmaps, and playable audio diff examples on the website.
"""

from __future__ import annotations

from collections import defaultdict
import json
import math
from pathlib import Path
import statistics
import sys
from typing import Any
import zipfile

REPO_ROOT = Path(__file__).resolve().parents[1]
VCB_ROOT = REPO_ROOT / "voice-code-bench"
sys.path.insert(0, str(REPO_ROOT / "scripts"))
sys.path.insert(0, str(VCB_ROOT / "scripts"))

from run_doc_eval import compute_dhr_for_transcripts  # noqa: E402
from run_gpu_doc_eval import GPU_MODELS  # noqa: E402
from voice_code_bench.metrics import compute_format_invariant_wer, score_entity_capture  # noqa: E402

API_MODEL_DISPLAY = {
    "openai_gpt_audio_1_5": ("gpt-audio-1.5", "OpenAI", "True Omni", "API"),
    "openai_gpt_audio": ("gpt-audio", "OpenAI", "True Omni (Gen-1)", "API"),
    "openai_gpt_audio_mini": ("gpt-audio-mini", "OpenAI", "True Omni (Mini)", "API"),
    "gemini_3_1_pro": ("gemini-3.1-pro-preview", "Google", "True Omni (Pro)", "API"),
    "gemini_3_5_flash": ("gemini-3.5-flash", "Google", "True Omni", "API"),
    "gemini_3_5_flash_lite": ("gemini-3.5-flash-lite", "Google", "True Omni (Lite)", "API"),
    "gemini_transcribe_1": ("gemini-transcribe-1", "Google", "Dedicated Speech-LLM", "API"),
}

FEATURED_VCB_BASELINES = [
    ("openai_gpt_live_transcribe_streaming", "openai/gpt-live-transcribe", "OpenAI", "Streaming Speech-LLM"),
    ("openai_gpt_transcribe", "openai/gpt-transcribe", "OpenAI", "Batch Speech-LLM"),
    ("cartesia_ink_2_streaming", "cartesia/ink-2", "Cartesia", "Streaming ASR"),
    ("deepgram_nova3", "deepgram/nova-3", "Deepgram", "Dedicated ASR"),
    ("elevenlabs_scribe_v2", "elevenlabs/scribe_v2", "ElevenLabs", "Speech-LLM / ASR"),
    ("meta_muse_voice_transcribe_1_0_streaming", "meta/muse-voice-1.0", "Meta", "Streaming ASR"),
    ("whisper_large_v3", "openai/whisper-large-v3", "OpenAI (Open)", "Dedicated Seq2Seq"),
    ("assemblyai_universal_3_5_pro", "assemblyai/universal-3.5-pro", "AssemblyAI", "Speech-LLM"),
    ("mistral_voxtral_mini_transcribe_2", "mistral/voxtral-mini-2", "Mistral", "Speech-LLM"),
    ("google_cloud_chirp_3", "google/chirp-3", "Google Cloud", "Dedicated ASR"),
    ("xai_grok_voice_transcribe_2_0", "xai/grok-voice-2.0", "xAI", "Speech-LLM"),
    ("modal_nvidia_parakeet_tdt_0_6b_v3", "nvidia/parakeet-tdt-0.6b-v3", "NVIDIA (Open)", "FastConformer TDT"),
]

ENTITY_LABELS = {
    "cli_flag": "CLI Flag",
    "command": "Shell Command",
    "environment_variable": "Env Variable",
    "url": "URL",
    "file_path": "File Path",
    "version": "Version",
    "port_number": "Port Number",
    "ip_address": "IPv4 Address",
    "code_symbol": "Code Symbol",
    "email_address": "Email Address",
    "acronym_or_initialism": "Acronym",
    "time": "Time Window",
    "domain_term": "Domain Term",
    "plain_number": "Number",
}

SAMPLE_AUDIO_IDS = ["technical_it_dev_018", "technical_it_dev_019", "technical_it_dev_006"]


def exact_mcnemar(pass_a: dict[str, bool], pass_b: dict[str, bool]) -> tuple[int, int, float]:
    fixed = sum(1 for k in pass_a if not pass_a[k] and pass_b[k])
    broken = sum(1 for k in pass_a if pass_a[k] and not pass_b[k])
    n = fixed + broken
    if n == 0:
        return 0, 0, 1.0
    p = sum(math.comb(n, i) for i in range(0, min(fixed, broken) + 1)) / (2**n) * 2.0
    return fixed, broken, min(1.0, p)


def eval_single_run(
    run_dir: Path,
    run_id: str,
    dps: list[dict[str, Any]],
    k15_root: Path,
) -> dict[str, Any] | None:
    t_file = run_dir / "transcripts.json"
    e_file = run_dir / "entity_matches.json"
    if not t_file.is_file() or not e_file.is_file():
        return None
    t_items = {x["audio_id"]: x for x in json.loads(t_file.read_text(encoding="utf-8"))["items"]}
    e_items = {x["audio_id"]: x for x in json.loads(e_file.read_text(encoding="utf-8"))["items"]}
    if not all(dp["audio_id"] in t_items and dp["audio_id"] in e_items for dp in dps):
        return None

    passed: dict[str, bool] = {}
    ge = he = rw = ew = 0
    lats: list[float] = []
    ptoks: list[int] = []
    by_type_hit: dict[str, int] = defaultdict(int)
    by_type_tot: dict[str, int] = defaultdict(int)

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
        if isinstance(md.get("prompt_tokens"), int):
            ptoks.append(md["prompt_tokens"])
        for ent, em in zip(dp["entities"], e_items[aid]["entity_matches"]):
            by_type_tot[ent["type"]] += 1
            by_type_hit[ent["type"]] += int(bool(em["present"]))

    h_cnt, tot_d, dhr = compute_dhr_for_transcripts(dps, t_items, k15_root)
    per_type = {
        et: round(100.0 * by_type_hit[et] / by_type_tot[et], 1)
        for et in by_type_tot
    }
    return {
        "passed": passed,
        "tsr": round(100.0 * sum(passed.values()) / len(dps), 3),
        "clips_passed": sum(passed.values()),
        "clips_total": len(dps),
        "ctem": round(100.0 * he / ge, 3),
        "entities_hit": he,
        "entities_total": ge,
        "wer": round(100.0 * ew / rw, 3),
        "dhr": round(dhr, 3),
        "dhr_hits": h_cnt,
        "dhr_total": tot_d,
        "median_latency_s": round(statistics.median(lats), 2) if lats else None,
        "mean_prompt_tokens": round(statistics.mean(ptoks)) if ptoks else None,
        "per_type": per_type,
        "t_items": t_items,
        "e_items": e_items,
    }


def main() -> int:
    meta_rows = [
        json.loads(line)
        for line in (VCB_ROOT / "data" / "metadata.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    dps = [r for r in meta_rows if r["domain"] == "technical_it_dev"]
    dp_by_id = {r["audio_id"]: r for r in dps}
    k15_root = REPO_ROOT / "data" / "workspace_docs" / "k15"
    api_dir = REPO_ROOT / "eval_results" / "helper_doc_eval"
    gpu_dir = REPO_ROOT / "eval_results" / "helper_doc_eval_gpu"

    type_counts: dict[str, int] = defaultdict(int)
    for dp in dps:
        for ent in dp["entities"]:
            type_counts[ent["type"]] += 1
    ordered_types = [
        {"key": k, "label": ENTITY_LABELS.get(k, k), "count": cnt}
        for k, cnt in sorted(type_counts.items(), key=lambda x: -x[1])
    ]

    evaluated_models: list[dict[str, Any]] = []
    loaded_cache: dict[tuple[str, str], dict[str, Any]] = {}

    # 1. API models
    for mid, (display, vendor, arch, access) in API_MODEL_DISPLAY.items():
        cond_data: dict[str, Any] = {}
        for cond in ("no_doc", "tier1_doc", "k15_doc"):
            res = eval_single_run(api_dir / f"{mid}__{cond}", f"{mid}__{cond}", dps, k15_root)
            if res:
                loaded_cache[(mid, cond)] = res
                cond_data[cond] = {k: v for k, v in res.items() if k not in ("passed", "t_items", "e_items")}
        if len(cond_data) == 3:
            no_p = loaded_cache[(mid, "no_doc")]["passed"]
            t1_p = loaded_cache[(mid, "tier1_doc")]["passed"]
            k15_p = loaded_cache[(mid, "k15_doc")]["passed"]
            f1, b1, p1 = exact_mcnemar(no_p, t1_p)
            f2, b2, p2 = exact_mcnemar(no_p, k15_p)
            same_55 = sum(
                loaded_cache[(mid, "no_doc")]["t_items"][dp["audio_id"]]["model_transcript"]
                == loaded_cache[(mid, "k15_doc")]["t_items"][dp["audio_id"]]["model_transcript"]
                for dp in dps
            )
            evaluated_models.append({
                "id": mid,
                "name": display,
                "vendor": vendor,
                "architecture": arch,
                "access": access,
                "status": "completed",
                "conditions": cond_data,
                "tier1_stats": {"fixed": f1, "broken": b1, "p_value": p1, "delta_tsr": round(cond_data["tier1_doc"]["tsr"] - cond_data["no_doc"]["tsr"], 2)},
                "k15_stats": {"fixed": f2, "broken": b2, "p_value": p2, "delta_tsr": round(cond_data["k15_doc"]["tsr"] - cond_data["no_doc"]["tsr"], 2)},
                "identical_no_vs_k15": same_55,
            })

    # 2. GPU open-weight models
    gpu_status_map: dict[str, Any] = {}
    if (gpu_dir / "gpu_run_status.json").is_file():
        gpu_status_map = json.loads((gpu_dir / "gpu_run_status.json").read_text(encoding="utf-8"))

    gpu_models_list: list[dict[str, Any]] = []
    for mid, spec in GPU_MODELS.items():
        cond_data = {}
        raw_res = {}
        if gpu_dir.is_dir():
            for cond in ("no_doc", "tier1_doc", "k15_doc"):
                res = eval_single_run(gpu_dir / f"{mid}__{cond}", f"{mid}__{cond}", dps, k15_root)
                if res:
                    raw_res[cond] = res
                    loaded_cache[(mid, cond)] = res
                    cond_data[cond] = {k: v for k, v in res.items() if k not in ("passed", "t_items", "e_items")}
        if len(cond_data) == 3:
            f1, b1, p1 = exact_mcnemar(raw_res["no_doc"]["passed"], raw_res["tier1_doc"]["passed"])
            f2, b2, p2 = exact_mcnemar(raw_res["no_doc"]["passed"], raw_res["k15_doc"]["passed"])
            same_55 = sum(
                raw_res["no_doc"]["t_items"][dp["audio_id"]]["model_transcript"]
                == raw_res["k15_doc"]["t_items"][dp["audio_id"]]["model_transcript"]
                for dp in dps
            )
            entry = {
                "id": mid,
                "name": spec.hf_repo,
                "vendor": spec.hf_repo.split("/")[0],
                "architecture": "Open Speech-LLM",
                "access": "Open Weights",
                "leaderboard_rank": spec.rank,
                "params_b": spec.approx_params_b,
                "max_ctx": spec.max_ctx_tokens,
                "status": "completed",
                "conditions": cond_data,
                "tier1_stats": {"fixed": f1, "broken": b1, "p_value": p1, "delta_tsr": round(cond_data["tier1_doc"]["tsr"] - cond_data["no_doc"]["tsr"], 2)},
                "k15_stats": {"fixed": f2, "broken": b2, "p_value": p2, "delta_tsr": round(cond_data["k15_doc"]["tsr"] - cond_data["no_doc"]["tsr"], 2)},
                "identical_no_vs_k15": same_55,
            }
            evaluated_models.append(entry)
            gpu_models_list.append(entry)
        else:
            st_info = gpu_status_map.get(mid, {})
            raw_status = st_info.get("status", "not_run")
            if raw_status == "partial":
                note = f"4k Ctx Overflow on k15 (No Doc: {cond_data.get('no_doc', {}).get('tsr', 0):.1f}%)"
            elif raw_status == "unsupported_doc_slot":
                note = "Excluded: Audio-Only Processor (No Text Slot)"
            elif raw_status == "failed":
                note = "Failed 1-Token Sanity Gate (0.1B)"
            else:
                note = raw_status
            gpu_models_list.append({
                "id": mid,
                "name": spec.hf_repo,
                "vendor": spec.hf_repo.split("/")[0],
                "architecture": "Open Speech-LLM",
                "access": "Open Weights",
                "leaderboard_rank": spec.rank,
                "params_b": spec.approx_params_b,
                "max_ctx": spec.max_ctx_tokens,
                "status": raw_status,
                "status_note": note,
                "partial_conditions": cond_data,
            })

    evaluated_models.sort(key=lambda m: (-m["conditions"]["k15_doc"]["tsr"], -m["conditions"]["k15_doc"]["ctem"]))
    gpu_models_list.sort(key=lambda g: (0 if g["status"] == "completed" else 1, -g.get("conditions", {}).get("k15_doc", {}).get("tsr", -1), g["leaderboard_rank"]))

    # 3. Official VoiceCodeBench raw-audio baselines on the exact same 55 clips
    baselines: list[dict[str, Any]] = []
    for base_id, display, vendor, arch in FEATURED_VCB_BASELINES:
        p = VCB_ROOT / "baselines" / "predictions" / f"{base_id}.json"
        if not p.is_file():
            continue
        by_id = {x["audio_id"]: x for x in json.loads(p.read_text(encoding="utf-8"))["items"] if x["audio_id"] in dp_by_id}
        if len(by_id) != len(dps):
            continue
        tsr = ge = he = rw = ew = 0
        for dp in dps:
            aid = dp["audio_id"]
            sc = score_entity_capture(dp, base_id, by_id[aid])
            tsr += sc["task_success"]
            ge += sc["gold_token_count"]
            he += sc["correct_token_count"]
            w = compute_format_invariant_wer(dp, by_id[aid]["model_transcript"])
            rw += w.reference_words
            ew += w.substitutions + w.deletions + w.insertions
        baselines.append({
            "id": base_id,
            "name": display,
            "vendor": vendor,
            "architecture": arch,
            "access": "VCB Raw Baseline",
            "tsr": round(100.0 * tsr / len(dps), 3),
            "clips_passed": tsr,
            "clips_total": len(dps),
            "ctem": round(100.0 * he / ge, 3),
            "wer": round(100.0 * ew / rw, 3),
        })

    # 4. Two-Pass Post-ASR Repair Skill Evaluation & Verbatim Copyable Skills
    pass2_summary_path = REPO_ROOT / "eval_results" / "pass2_skill_eval" / "pass2_summary.json"
    pass2_payload: dict[str, Any] = {}
    if pass2_summary_path.is_file():
        pass2_payload = json.loads(pass2_summary_path.read_text(encoding="utf-8"))

    skills_payload = {
        "single_pass": (REPO_ROOT / "prompts" / "transcribe_v2_shared.txt").read_text(encoding="utf-8").strip(),
        "pass2_repair": (REPO_ROOT / "prompts" / "pass2_repair_skill_v1.txt").read_text(encoding="utf-8").strip(),
        "repo_extractor": (
            "#!/usr/bin/env bash\n"
            "# Generate a compact (~1-3k token) workspace entity reference for voice dictation\n"
            "{\n"
            '  echo "# Workspace Entity Reference"\n'
            '  echo "## Repository Files"\n'
            '  git ls-files | head -n 250\n'
            '  if [ -f .env.example ]; then\n'
            '    echo -e "\\n## Environment Variables"\n'
            '    grep -E "^[A-Z0-9_]+=" .env.example | cut -d= -f1\n'
            "  fi\n"
            '  if [ -f package.json ]; then\n'
            '    echo -e "\\n## Package Scripts"\n'
            '    node -e "const p=require(\'./package.json\'); console.log(Object.keys(p.scripts||{}).join(\'\\n\'))"\n'
            "  fi\n"
            '  echo -e "\\n## Branches & Tags"\n'
            "  git for-each-ref --count=20 --sort=-committerdate --format='%(refname:short)' refs/heads refs/tags\n"
            "} > repo_entities.md"
        ),
    }

    # Export standalone static skill files under docs/skills/
    skills_dir = REPO_ROOT / "docs" / "skills"
    skills_dir.mkdir(parents=True, exist_ok=True)
    (skills_dir / "single_pass_skill.txt").write_text(skills_payload["single_pass"] + "\n", encoding="utf-8")
    (skills_dir / "pass2_repair_skill.txt").write_text(skills_payload["pass2_repair"] + "\n", encoding="utf-8")
    (skills_dir / "extract_repo_entities.sh").write_text(skills_payload["repo_extractor"] + "\n", encoding="utf-8")

    # 5. Full 55-clip k15 workspace document catalog (generated transcript-blind by gpt-5.5)
    k15_catalog: list[dict[str, Any]] = []
    for dp in dps:
        aid = dp["audio_id"]
        doc_path = k15_root / "docs" / f"{aid}.md"
        audit_path = k15_root / "audit" / f"{aid}.json"
        doc_md = doc_path.read_text(encoding="utf-8")
        audit_obj = json.loads(audit_path.read_text(encoding="utf-8"))
        distractors_flat: list[str] = []
        for item in audit_obj.get("entity_audit", []):
            distractors_flat.extend(item.get("distractors", []))
        k15_catalog.append({
            "audio_id": aid,
            "title": audit_obj.get("workspace_title") or aid,
            "scenario": dp["scenario"].replace("_", " ").title(),
            "difficulty": dp["difficulty"],
            "generator_model": audit_obj.get("model", "gpt-5.5"),
            "words": len(doc_md.split()),
            "lines": len(doc_md.splitlines()),
            "target_count": len(dp["entities"]),
            "distractor_count": len(distractors_flat),
            "targets": [
                {"canonical": e["canonical"], "type": ENTITY_LABELS.get(e["type"], e["type"])}
                for e in dp["entities"]
            ],
            "distractors": distractors_flat,
            "markdown": doc_md,
        })

    payload = {
        "benchmark": {
            "clips": len(dps),
            "entities": sum(len(dp["entities"]) for dp in dps),
            "total_distractors": 3900,
            "distractors_per_entity": 15,
            "duration_minutes": round(sum(dp["duration"] for dp in dps) / 60.0, 1),
            "tier1_doc_words": len((REPO_ROOT / "prompts" / "context_tier1_general_cs_v1.md").read_text(encoding="utf-8").split()),
            "k15_median_words": int(statistics.median(len((k15_root / "docs" / f"{dp['audio_id']}.md").read_text(encoding="utf-8").split()) for dp in dps)),
            "hf_leaderboard_snapshot": "v1.18.0",
        },
        "entity_types": ordered_types,
        "evaluated_models": evaluated_models,
        "gpu_roster": gpu_models_list,
        "vcb_baselines": baselines,
        "pass2_eval": pass2_payload,
        "skills": skills_payload,
    }

    out_dir = REPO_ROOT / "docs" / "data"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_js = out_dir / "report_data.js"
    out_js.write_text(
        "window.VCB_REPORT_DATA = " + json.dumps(payload, ensure_ascii=False, indent=2) + ";\n",
        encoding="utf-8",
    )

    k15_js = out_dir / "k15_docs.js"
    k15_js.write_text(
        "window.VCB_K15_DOCS = " + json.dumps(k15_catalog, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    k15_zip = out_dir / "k15_workspace_docs_55.zip"
    with zipfile.ZipFile(k15_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for dp in dps:
            aid = dp["audio_id"]
            zf.write(k15_root / "docs" / f"{aid}.md", arcname=f"k15_docs/{aid}.md")
            zf.write(k15_root / "audit" / f"{aid}.json", arcname=f"k15_audit/{aid}.json")

    print(
        f"Wrote {out_js.name} ({out_js.stat().st_size / 1024:.1f} KB), "
        f"{k15_js.name} ({k15_js.stat().st_size / 1024:.1f} KB, {len(k15_catalog)} docs), "
        f"and {k15_zip.name} ({k15_zip.stat().st_size / 1024:.1f} KB)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
