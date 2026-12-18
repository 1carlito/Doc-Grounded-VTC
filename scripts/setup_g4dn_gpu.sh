#!/usr/bin/env bash
set -euo pipefail

# Turnkey environment setup for AWS EC2 g4dn.xlarge (1x NVIDIA T4 16GB + 125GB local NVMe SSD).
# Places Hugging Face cache, temp files, and Python venv on the 125GB ephemeral NVMe SSD
# so root EBS never fills up, and installs CUDA PyTorch + Transformers + Audio dependencies.

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

# 1. Auto-detect or mount g4dn.xlarge's 125 GB ephemeral NVMe SSD
NVME_DIR=""
if [[ -d "/opt/dlami/nvme" && -w "/opt/dlami/nvme" ]]; then
  NVME_DIR="/opt/dlami/nvme/vcb_gpu"
elif [[ -d "/mnt/nvme" && -w "/mnt/nvme" ]]; then
  NVME_DIR="/mnt/nvme/vcb_gpu"
elif [[ -b "/dev/nvme1n1" ]]; then
  echo "Mounting /dev/nvme1n1 to /mnt/nvme ..."
  sudo mkdir -p /mnt/nvme
  if ! mountpoint -q /mnt/nvme; then
    sudo mkfs.ext4 -F /dev/nvme1n1 >/dev/null 2>&1 || true
    sudo mount /dev/nvme1n1 /mnt/nvme
  fi
  sudo chown -R "$(whoami):$(whoami)" /mnt/nvme
  NVME_DIR="/mnt/nvme/vcb_gpu"
else
  NVME_DIR="$REPO_DIR/.gpu_scratch"
fi

mkdir -p "$NVME_DIR/hf_cache" "$NVME_DIR/tmp" "$NVME_DIR/uv_cache" "$NVME_DIR/uv_python"
export TMPDIR="$NVME_DIR/tmp"
export UV_CACHE_DIR="$NVME_DIR/uv_cache"
export UV_PYTHON_INSTALL_DIR="$NVME_DIR/uv_python"

# 2. Install uv if missing
if ! command -v uv >/dev/null 2>&1; then
  curl -LsSf https://astral.sh/uv/install.sh | sh
  export PATH="$HOME/.local/bin:$PATH"
fi

# 3. Create Python 3.12 GPU virtualenv on NVMe
VENV_DIR="$NVME_DIR/venv_py312"
uv python install 3.12
uv venv --python 3.12 "$VENV_DIR"

# 4. Install CUDA PyTorch + Hugging Face Speech-LLM dependencies
uv pip install --python "$VENV_DIR/bin/python" --upgrade \
  torch torchaudio \
  "transformers>=4.56.0" \
  accelerate \
  "huggingface_hub[hf_transfer]" \
  "mistral-common[audio]" \
  soundfile librosa soxr scipy sentencepiece protobuf tiktoken einops

# 5. Write convenient launcher `run_gpu_eval.sh` pinned to NVMe paths
cat > "$REPO_DIR/run_gpu_eval.sh" <<EOF
#!/usr/bin/env bash
set -euo pipefail
export HF_HOME="$NVME_DIR/hf_cache"
export HUGGINGFACE_HUB_CACHE="$NVME_DIR/hf_cache/hub"
export TMPDIR="$NVME_DIR/tmp"
export HF_HUB_ENABLE_HF_TRANSFER=1
export TOKENIZERS_PARALLELISM=false

exec "$VENV_DIR/bin/python" "$REPO_DIR/scripts/run_gpu_doc_eval.py" --resume "\$@"
EOF
chmod +x "$REPO_DIR/run_gpu_eval.sh"

echo ""
echo "=== g4dn.xlarge GPU Setup Complete ==="
echo "NVMe scratch & HF_HOME : $NVME_DIR"
echo "Smoke test (1 clip)    : ./run_gpu_eval.sh --models oruk_fourier_2b --limit 1"
echo "Full 55-clip sweep     : ./run_gpu_eval.sh"
