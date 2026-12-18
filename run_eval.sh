#!/usr/bin/env bash
set -euo pipefail

# Single-pass Document-Grounded VoiceCodeBench Runner
# Default: runs/resumes the 55 `technical_it_dev` clips and saves all outputs in `eval_results/phase1_k15/`.
# To expand to all 300 clips later (reusing the 55 completed clips & cached judge calls):
#   ./run_eval.sh --domains all

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_BIN="/Users/pc/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/bin/python3"

if [[ ! -x "$PYTHON_BIN" ]]; then
  if command -v python3.12 >/dev/null 2>&1; then
    PYTHON_BIN="$(command -v python3.12)"
  else
    PYTHON_BIN="python3"
  fi
fi

exec "$PYTHON_BIN" "$REPO_DIR/scripts/run_doc_eval.py" --resume "$@"
