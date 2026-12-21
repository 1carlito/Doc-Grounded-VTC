#!/usr/bin/env python3
"""Transcript-blind workspace reference document generator for VoiceCodeBench.

Reads ONLY {audio_id, domain, scenario, entities[{type, role, canonical}]} from
VoiceCodeBench metadata.jsonl (never reading transcripts or acoustic scripts),
calls OpenAI gpt-5.5 with reasoning_effort="none" + temperature=0 + strict JSON
schema, verifies that every canonical entity and all K sibling distractors appear
verbatim in the Markdown document, and writes frozen artifacts to:

  data/workspace_docs/k<K>/
    ├── manifest.json
    ├── metadata.subset.jsonl
    ├── docs/<audio_id>.md
    └── audit/<audio_id>.json
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import random
import sys
import time
from typing import Any
import urllib.error
import urllib.request

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_METADATA = REPO_ROOT / "voice-code-bench" / "data" / "metadata.jsonl"
DEFAULT_PROMPT_TEMPLATE = REPO_ROOT / "prompts" / "generate_workspace_doc_v1.txt"
DEFAULT_SECRET_PATH = REPO_ROOT / ".env"
DEFAULT_OUTPUT_ROOT = REPO_ROOT / "data" / "workspace_docs"
DEFAULT_ENDPOINT = "https://api.openai.com/v1/chat/completions"

RETRYABLE_HTTP_CODES = {408, 409, 429, 500, 502, 503, 504}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate transcript-blind workspace grounding documents using GPT-5.5."
    )
    parser.add_argument("--metadata", type=Path, default=DEFAULT_METADATA, help="Path to VoiceCodeBench metadata.jsonl")
    parser.add_argument("--prompt-template", type=Path, default=DEFAULT_PROMPT_TEMPLATE, help="System prompt template")
    parser.add_argument("--secret-path", type=Path, default=DEFAULT_SECRET_PATH, help="Path to .env or .secret file")
    parser.add_argument("--output-dir", type=Path, default=None, help="Defaults to data/workspace_docs/k<N>")
    parser.add_argument(
        "--domains",
        default="technical_it_dev",
        help="Comma-separated domains to include, or 'all' for all 300 clips (default: technical_it_dev)",
    )
    parser.add_argument("--audio-ids", default=None, help="Optional comma-separated audio_ids to generate")
    parser.add_argument("--limit", type=int, default=None, help="Optional limit on number of clips")
    parser.add_argument(
        "--num-distractors",
        "-k",
        type=int,
        default=15,
        help="Exact number of sibling distractors per target entity (default: 15)",
    )
    parser.add_argument("--min-words", type=int, default=None, help="Override minimum Markdown word count")
    parser.add_argument("--max-words", type=int, default=None, help="Override maximum Markdown word count")
    parser.add_argument("--model", default="gpt-5.5", help="Model ID (default: gpt-5.5)")
    parser.add_argument("--endpoint", default=DEFAULT_ENDPOINT, help="OpenAI-compatible chat completions URL")
    parser.add_argument(
        "--reasoning-effort",
        choices=("none", "low", "medium", "high", "omit"),
        default="none",
        help="Set 'none' on gpt-5.4/gpt-5.5 to enable temperature toggling (default: none)",
    )
    parser.add_argument("--temperature", type=float, default=0.0, help="Sampling temperature (default: 0.0)")
    parser.add_argument("--seed", type=int, default=42, help="Deterministic seed passed to API (default: 42)")
    parser.add_argument("--concurrency", type=int, default=4, help="Parallel API workers (default: 4)")
    parser.add_argument(
        "--max-validation-retries",
        type=int,
        default=2,
        help="Extra corrective retries if a canonical or distractor token is missing from doc_markdown",
    )
    parser.add_argument("--timeout", type=float, default=240.0, help="HTTP timeout in seconds")
    parser.add_argument("--resume", action="store_true", help="Skip audio_ids that already have valid docs")
    parser.add_argument("--dry-run", action="store_true", help="Print rendered prompt and sample blind input, then exit")
    return parser


def load_secrets(secret_path: Path | None) -> dict[str, str]:
    secrets = dict(os.environ)
    if secret_path and secret_path.is_file():
        for raw_line in secret_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip().strip("'").strip('"')
            if key and key not in os.environ:
                secrets[key] = value
    return secrets


def word_budget(num_distractors: int, min_override: int | None, max_override: int | None) -> tuple[int, int]:
    default_min = max(450, 350 + num_distractors * 25)
    default_max = max(850, 650 + num_distractors * 55)
    min_w = min_override if min_override is not None else default_min
    max_w = max_override if max_override is not None else max(default_max, min_w + 300)
    return min_w, max_w


def render_system_prompt(template_path: Path, num_distractors: int, min_words: int, max_words: int) -> str:
    template = template_path.read_text(encoding="utf-8")
    return (
        template.replace("{NUM_DISTRACTORS}", str(num_distractors))
        .replace("{MIN_WORDS}", str(min_words))
        .replace("{MAX_WORDS}", str(max_words))
    )


def build_blind_payload(raw_row: dict[str, Any]) -> dict[str, Any]:
    """Strip all spoken/canonical transcripts and acoustic entity hints."""
    return {
        "audio_id": raw_row["audio_id"],
        "domain": raw_row["domain"],
        "scenario": raw_row["scenario"],
        "target_entities": [
            {
                "target_index": idx,
                "type": ent["type"],
                "role": ent["role"],
                "canonical": ent["canonical"],
            }
            for idx, ent in enumerate(raw_row["entities"])
        ],
    }


def response_schema() -> dict[str, Any]:
    return {
        "type": "json_schema",
        "json_schema": {
            "name": "workspace_grounding_doc",
            "strict": True,
            "schema": {
                "type": "object",
                "additionalProperties": False,
                "required": ["workspace_title", "doc_markdown", "entity_audit"],
                "properties": {
                    "workspace_title": {"type": "string"},
                    "doc_markdown": {"type": "string"},
                    "entity_audit": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "additionalProperties": False,
                            "required": ["target_index", "canonical", "distractors"],
                            "properties": {
                                "target_index": {"type": "integer"},
                                "canonical": {"type": "string"},
                                "distractors": {
                                    "type": "array",
                                    "items": {"type": "string"},
                                },
                            },
                        },
                    },
                },
            },
        },
    }


def validate_generated_doc(
    parsed: dict[str, Any],
    blind_input: dict[str, Any],
    num_distractors: int,
) -> list[str]:
    """Return a list of validation errors (empty list == valid)."""
    errors: list[str] = []
    doc_md = parsed.get("doc_markdown", "")
    if not isinstance(doc_md, str) or not doc_md.strip():
        return ["doc_markdown is empty."]

    targets = blind_input["target_entities"]
    audit_items = parsed.get("entity_audit", [])
    if len(audit_items) != len(targets):
        errors.append(f"entity_audit length {len(audit_items)} != target count {len(targets)}.")

    audit_by_idx = {item.get("target_index"): item for item in audit_items if isinstance(item, dict)}

    for target in targets:
        idx = target["target_index"]
        canonical = target["canonical"]
        if canonical not in doc_md:
            errors.append(f"Target [{idx}] canonical {canonical!r} is missing verbatim from doc_markdown.")

        item = audit_by_idx.get(idx)
        if item is None:
            errors.append(f"Missing entity_audit entry for target_index={idx}.")
            continue

        raw_distractors = item.get("distractors", [])
        seen: list[str] = []
        for d in raw_distractors:
            if isinstance(d, str):
                d_clean = d.strip()
                if d_clean and d_clean != canonical and d_clean not in seen:
                    seen.append(d_clean)

        if len(seen) != num_distractors:
            errors.append(
                f"Target [{idx}] ({canonical!r}) has {len(seen)} unique non-target distractors; expected {num_distractors}."
            )

        missing_in_doc = [d for d in seen if d not in doc_md]
        if missing_in_doc:
            preview = ", ".join(repr(x) for x in missing_in_doc[:4])
            errors.append(
                f"Target [{idx}] has {len(missing_in_doc)} distractor(s) missing verbatim from doc_markdown (e.g. {preview})."
            )

    return errors


def call_chat_completions(
    endpoint: str,
    api_key: str,
    payload: dict[str, Any],
    timeout: float,
    max_attempts: int = 6,
) -> dict[str, Any]:
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        endpoint,
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "vcb-doc-generator/1.0",
        },
    )
    for attempt in range(1, max_attempts + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            err_body = exc.read().decode("utf-8", errors="replace")
            if exc.code in RETRYABLE_HTTP_CODES and attempt < max_attempts:
                delay = min(60.0, (2 ** (attempt - 1)) + random.uniform(0.0, 1.0))
                print(
                    f"HTTP {exc.code} from {endpoint}; retrying in {delay:.1f}s ({attempt}/{max_attempts})",
                    file=sys.stderr,
                    flush=True,
                )
                time.sleep(delay)
                continue
            raise RuntimeError(f"POST {endpoint} failed HTTP {exc.code}: {err_body[:600]}") from exc
        except (TimeoutError, urllib.error.URLError) as exc:
            if attempt < max_attempts:
                delay = min(60.0, (2 ** (attempt - 1)) + random.uniform(0.0, 1.0))
                time.sleep(delay)
                continue
            raise RuntimeError(f"POST {endpoint} network failure: {exc}") from exc
    raise AssertionError("Unreachable retry loop exit")


def build_chat_request(
    args: argparse.Namespace,
    messages: list[dict[str, str]],
) -> dict[str, Any]:
    req: dict[str, Any] = {
        "model": args.model,
        "messages": messages,
        "response_format": response_schema(),
    }
    if args.reasoning_effort != "omit":
        req["reasoning_effort"] = args.reasoning_effort

    # OpenAI GPT-5.x supports temperature when reasoning_effort == "none"
    if args.reasoning_effort in ("none", "omit"):
        req["temperature"] = args.temperature
    if args.seed is not None:
        req["seed"] = args.seed
    return req


def generate_one_clip(
    raw_row: dict[str, Any],
    system_prompt: str,
    args: argparse.Namespace,
    api_key: str,
    docs_dir: Path,
    audit_dir: Path,
) -> dict[str, Any]:
    audio_id = raw_row["audio_id"]
    md_path = docs_dir / f"{audio_id}.md"
    audit_path = audit_dir / f"{audio_id}.json"

    if args.resume and md_path.is_file() and audit_path.is_file():
        return {"audio_id": audio_id, "status": "skipped_resume", "words": len(md_path.read_text().split())}

    blind_input = build_blind_payload(raw_row)
    messages: list[dict[str, str]] = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": json.dumps(blind_input, ensure_ascii=False, indent=2)},
    ]

    last_errors: list[str] = []
    parsed: dict[str, Any] = {}
    raw_resp: dict[str, Any] = {}

    for val_attempt in range(args.max_validation_retries + 1):
        req_payload = build_chat_request(args, messages)
        raw_resp = call_chat_completions(args.endpoint, api_key, req_payload, timeout=args.timeout)
        content = raw_resp["choices"][0]["message"]["content"]
        parsed = json.loads(content)
        last_errors = validate_generated_doc(parsed, blind_input, args.num_distractors)
        if not last_errors:
            break
        if val_attempt < args.max_validation_retries:
            messages.append({"role": "assistant", "content": content})
            messages.append(
                {
                    "role": "user",
                    "content": (
                        "Validation failed on your output. Fix every issue below and return the corrected full JSON:\n- "
                        + "\n- ".join(last_errors)
                    ),
                }
            )

    if last_errors:
        raise RuntimeError(f"Validation failed for {audio_id} after retries: {'; '.join(last_errors)}")

    doc_md = parsed["doc_markdown"].strip() + "\n"
    md_path.write_text(doc_md, encoding="utf-8")

    word_count = len(doc_md.split())
    audit_record = {
        "audio_id": audio_id,
        "domain": raw_row["domain"],
        "scenario": raw_row["scenario"],
        "workspace_title": parsed["workspace_title"],
        "num_distractors_per_entity": args.num_distractors,
        "target_entity_count": len(blind_input["target_entities"]),
        "total_distractors": len(blind_input["target_entities"]) * args.num_distractors,
        "word_count": word_count,
        "model": raw_resp.get("model", args.model),
        "system_fingerprint": raw_resp.get("system_fingerprint"),
        "usage": raw_resp.get("usage"),
        "blind_input": blind_input,
        "entity_audit": parsed["entity_audit"],
    }
    audit_path.write_text(json.dumps(audit_record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return {"audio_id": audio_id, "status": "generated", "words": word_count}


def select_rows(args: argparse.Namespace) -> list[dict[str, Any]]:
    rows = [json.loads(line) for line in args.metadata.read_text(encoding="utf-8").splitlines() if line.strip()]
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
        raise RuntimeError("No metadata rows matched the requested filters.")
    return rows


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main(argv: list[str] | None = None) -> int:
    if sys.version_info < (3, 10):
        raise SystemExit(
            f"Python >= 3.10 is required (found {sys.version.split()[0]}). "
            "Run with python3.12 or activate your uv virtualenv (.venv)."
        )
    args = build_parser().parse_args(argv)
    if args.num_distractors < 0:
        raise ValueError("--num-distractors must be >= 0.")

    min_words, max_words = word_budget(args.num_distractors, args.min_words, args.max_words)
    system_prompt = render_system_prompt(args.prompt_template, args.num_distractors, min_words, max_words)
    prompt_sha256 = sha256_text(system_prompt)
    rows = select_rows(args)

    if args.dry_run:
        print(f"=== SYSTEM PROMPT (sha256={prompt_sha256[:12]}..., K={args.num_distractors}) ===")
        print(system_prompt)
        print(f"\n=== SAMPLE BLIND USER PAYLOAD ({rows[0]['audio_id']}, 1 of {len(rows)} selected) ===")
        print(json.dumps(build_blind_payload(rows[0]), ensure_ascii=False, indent=2))
        return 0

    secrets = load_secrets(args.secret_path)
    api_key = secrets.get("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError(f"OPENAI_API_KEY is missing (checked env and {args.secret_path}).")

    output_dir = (args.output_dir or (DEFAULT_OUTPUT_ROOT / f"k{args.num_distractors}")).resolve()
    docs_dir = output_dir / "docs"
    audit_dir = output_dir / "audit"
    docs_dir.mkdir(parents=True, exist_ok=True)
    audit_dir.mkdir(parents=True, exist_ok=True)

    # Save filtered metadata subset so vcb-run / vcb-score-* can target this exact split directly
    subset_metadata_path = output_dir / "metadata.subset.jsonl"
    subset_metadata_path.write_text(
        "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows),
        encoding="utf-8",
    )

    try:
        rel_tpl = str(args.prompt_template.resolve().relative_to(REPO_ROOT))
    except ValueError:
        rel_tpl = args.prompt_template.name

    manifest = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "model": args.model,
        "endpoint": args.endpoint,
        "reasoning_effort": None if args.reasoning_effort == "omit" else args.reasoning_effort,
        "temperature": args.temperature if args.reasoning_effort in ("none", "omit") else None,
        "seed": args.seed,
        "num_distractors": args.num_distractors,
        "word_budget": {"min_words": min_words, "max_words": max_words},
        "prompt_template_path": rel_tpl,
        "rendered_system_prompt_sha256": prompt_sha256,
        "rendered_system_prompt": system_prompt,
        "selected_count": len(rows),
        "domains_filter": args.domains,
    }
    (output_dir / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(
        f"Generating {len(rows)} workspace doc(s) -> {output_dir} "
        f"(model={args.model}, reasoning_effort={args.reasoning_effort}, temp={args.temperature}, K={args.num_distractors})",
        flush=True,
    )

    failures: list[tuple[str, str]] = []
    with ThreadPoolExecutor(max_workers=max(1, args.concurrency)) as pool:
        future_map = {
            pool.submit(generate_one_clip, row, system_prompt, args, api_key, docs_dir, audit_dir): row["audio_id"]
            for row in rows
        }
        for idx, future in enumerate(as_completed(future_map), start=1):
            audio_id = future_map[future]
            try:
                res = future.result()
                print(f"[{idx}/{len(rows)}] {audio_id}: {res['status']} ({res['words']} words)", flush=True)
            except Exception as exc:
                failures.append((audio_id, str(exc)))
                print(f"[{idx}/{len(rows)}] {audio_id}: FAILED — {exc}", file=sys.stderr, flush=True)

    if failures:
        print(f"\nCompleted with {len(failures)} failure(s). Re-run with --resume to retry.", file=sys.stderr)
        return 1

    print(f"\nAll {len(rows)} workspace doc(s) verified and saved under {docs_dir}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
