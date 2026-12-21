#!/usr/bin/env bash
set -euo pipefail

# Single-pass Document-Grounded VoiceCodeBench Runner
# Default: runs/resumes the 55 `technical_it_dev` clips and saves outputs in `eval_results/helper_doc_eval/`.

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [[ -x "$REPO_DIR/.venv/bin/python" ]]; then
  PYTHON_BIN="$REPO_DIR/.venv/bin/python"
elif [[ -x "$REPO_DIR/voice-code-bench/.venv/bin/python" ]]; then
  PYTHON_BIN="$REPO_DIR/voice-code-bench/.venv/bin/python"
elif command -v python3.12 >/dev/null 2>&1; then
  PYTHON_BIN="$(command -v python3.12)"
elif command -v uv >/dev/null 2>&1; then
  exec uv run --python 3.12 python "$REPO_DIR/scripts/run_doc_eval.py" --resume "$@"
else
  PYTHON_BIN="python3"
fi

exec "$PYTHON_BIN" "$REPO_DIR/scripts/run_doc_eval.py" --resume "$@"
