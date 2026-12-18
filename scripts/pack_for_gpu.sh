#!/usr/bin/env bash
set -euo pipefail

# Packages a lightweight tarball on your Mac for fast upload to AWS g4dn.xlarge.
# Default: packs ONLY the 55 `technical_it_dev` WAV files (~310 MB instead of 3.7 GB!)
# Pass `--all` to pack all 300 WAV files (~1.8 GB).

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MODE="${1:-tech55}"
PYTHON_BIN="/Users/pc/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/bin/python3"
if [[ ! -x "$PYTHON_BIN" ]]; then
  PYTHON_BIN="python3"
fi

if [[ "$MODE" == "--all" ]]; then
  OUT_TAR="$REPO_DIR/gpu_bundle_all300.tar.gz"
  DOMAINS="all"
else
  OUT_TAR="$REPO_DIR/gpu_bundle_tech55.tar.gz"
  DOMAINS="technical_it_dev"
fi

"$PYTHON_BIN" - "$REPO_DIR" "$DOMAINS" "$OUT_TAR" <<'PY'
import json
from pathlib import Path
import sys
import tarfile

repo = Path(sys.argv[1])
domains = sys.argv[2]
out_tar = Path(sys.argv[3])

meta_path = repo / "voice-code-bench" / "data" / "metadata.jsonl"
rows = [json.loads(line) for line in meta_path.read_text(encoding="utf-8").splitlines() if line.strip()]
if domains != "all":
    wanted = {d.strip() for d in domains.split(",") if d.strip()}
    rows = [r for r in rows if r["domain"] in wanted]

include_paths: list[Path] = [
    repo / "DESIGN.md",
    repo / "LEADERBOARD_ARCHITECTURES.md",
    repo / "run_eval.sh",
    meta_path,
]

for folder in (
    repo / "scripts",
    repo / "prompts",
    repo / "data" / "workspace_docs" / "k15",
    repo / "voice-code-bench" / "scripts",
    repo / "voice-code-bench" / "baselines" / "predictions",
):
    if folder.exists():
        for f in sorted(folder.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts and not f.name.endswith(".pyc"):
                include_paths.append(f)

for r in rows:
    wav = repo / "voice-code-bench" / "data" / r["file_name"]
    include_paths.append(wav)

seen: set[Path] = set()
with tarfile.open(out_tar, "w:gz", compresslevel=1) as tf:
    for p in include_paths:
        rp = p.resolve()
        if rp in seen or not rp.is_file():
            continue
        seen.add(rp)
        arcname = str(Path("vcb-doc-eval") / p.relative_to(repo))
        tf.add(rp, arcname=arcname)

size_mb = out_tar.stat().st_size / (1024 * 1024)
print(f"Created {out_tar} ({size_mb:.1f} MB, {len(rows)} audio clips, {len(seen)} files).")
PY
