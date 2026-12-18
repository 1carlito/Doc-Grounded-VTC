# VoiceCodeBench — CLI Commands, Provider Keys & Usage Reference

Dataset & package location: [voice-code-bench](file:///Users/pc/paper-bench/voice-code-bench)  
Upstream source: `https://huggingface.co/datasets/besimple-ai/voice-code-bench`

---

## 1. Environment Setup & Installation

```bash
cd /Users/pc/paper-bench/voice-code-bench

# Create venv and install CLI + optional extras (using uv or python -m venv)
uv venv .venv
source .venv/bin/activate
uv pip install -e ".[dev]"      # installs CLI, provider SDKs (websockets, gcloud, aws), matplotlib, pytest
```

Optional system binaries:
* `ffmpeg` — needed only for streaming PCM conversion and 16 kHz resampling (`modal_inkling`, `meta_muse`, `inworld`, streaming adapters).
* `gcloud` — needed only for Google Cloud `chirp_3` if Application Default Credentials aren't already configured.

Run package unit tests or reproduce paper CSVs/figures from released baseline JSONs (zero API keys needed):
```bash
python -m pytest
./scripts/reproduce_release.sh
```

---

## 2. Provider Credentials (`scripts/.secret` or Environment Variables)

Copy `scripts/.secret.example` $\rightarrow$ `scripts/.secret` (already gitignored) or pass `--secret-path /Users/pc/paper-bench/.env`:

| Env Variable | Used By (`--stt-model-ids` / Verifier) | Notes |
| :--- | :--- | :--- |
| `OPENAI_API_KEY` | `openai_gpt_transcribe`, `openai_gpt_live_transcribe_streaming`, **and the default entity judge (`openai_gpt_5_5_v1`)** | Required whenever running `vcb-extract-entities` or `vcb-run` |
| `MISTRAL_API_KEY` | `mistral_voxtral_mini_transcribe_2`, `mistral_voxtral_mini_transcribe_realtime_streaming` | Batch + Realtime WS |
| `DEEPGRAM_API_KEY` | `deepgram_nova3`, `deepgram_nova3_streaming` | Uses `Authorization: Token <key>` |
| `ASSEMBLYAI_API_KEY` | `assemblyai_universal_3_5_pro`, `assemblyai_universal_3_6_pro_streaming` | Batch v3.5 Pro + Realtime v3.6 Pro |
| `ELEVENLABS_API_KEY` | `elevenlabs_scribe_v2`, `elevenlabs_scribe_v2_realtime_streaming` | Batch + Realtime |
| `GROQ_API_KEY` | `whisper_large_v3` | Hosted Whisper Large v3 on Groq |
| `XAI_API_KEY` | `xai_grok_voice_transcribe_2_0`, `xai_grok_voice_transcribe_2_0_streaming` | Grok Voice Transcribe 2.0 |
| `CARTESIA_API_KEY` | `cartesia_ink_2_streaming` | Streaming-only (`ink-2`) |
| `MODEL_API_KEY` | `meta_muse_voice_transcribe_1_0`, `meta_muse_voice_transcribe_1_0_streaming` | Meta Model API (`api.meta.ai`) |
| `INWORLD_API_KEY` | `inworld_stt_1`, `inworld_stt_1_streaming` | Sent as `Authorization: Basic <key>` |
| `MODAL_INKLING_ENDPOINT` | `modal_inkling` (`thinkingmachines/Inkling-NVFP4`) | OpenAI-compatible chat `audio_url` endpoint on Modal |
| `MODAL_PARAKEET_ENDPOINT` | `modal_nvidia_parakeet_tdt_0_6b_v3` | Custom Modal web endpoint for Parakeet TDT 0.6B v3 |
| `MODAL_PROXY_TOKEN_ID` / `MODAL_PROXY_TOKEN_SECRET` | `modal_inkling`, `modal_nvidia_parakeet_tdt_0_6b_v3` | `wk-...` and `ws-...` Modal proxy auth |
| `GOOGLE_CLOUD_PROJECT` | `google_cloud_chirp_3`, `google_cloud_chirp_3_streaming` | Uses `gcloud` ADC credentials |
| `AWS_TRANSCRIBE_ACCESS_KEY_ID` / `AWS_TRANSCRIBE_SECRET_ACCESS_KEY` | `amazon_transcribe_streaming` | AWS Transcribe streaming (`us-east-1`) |

---

## 3. All 23 Registered `--stt-model-ids`

* **Batch (`--stt-mode batch`, 12 models):**
  `openai_gpt_transcribe`, `mistral_voxtral_mini_transcribe_2`, `deepgram_nova3`, `assemblyai_universal_3_5_pro`, `elevenlabs_scribe_v2`, `whisper_large_v3`, `xai_grok_voice_transcribe_2_0`, `google_cloud_chirp_3`, `inworld_stt_1`, `meta_muse_voice_transcribe_1_0`, `modal_inkling`, `modal_nvidia_parakeet_tdt_0_6b_v3`
* **Streaming (`--stt-mode stream`, 11 models):**
  `openai_gpt_live_transcribe_streaming`, `mistral_voxtral_mini_transcribe_realtime_streaming`, `deepgram_nova3_streaming`, `assemblyai_universal_3_6_pro_streaming`, `elevenlabs_scribe_v2_realtime_streaming`, `xai_grok_voice_transcribe_2_0_streaming`, `cartesia_ink_2_streaming`, `google_cloud_chirp_3_streaming`, `amazon_transcribe_streaming`, `inworld_stt_1_streaming`, `meta_muse_voice_transcribe_1_0_streaming`

---

## 4. Core CLI Commands

### A. Smoke-Test Transcription Only (1 clip, no LLM judge cost)
```bash
vcb-transcribe \
  --stt-model-ids openai_gpt_transcribe \
  --limit 1 \
  --secret-path /Users/pc/paper-bench/.env \
  --output-dir runs/smoke-test
```

### B. Full End-to-End Run (Transcribe $\rightarrow$ LLM Entity Judge $\rightarrow$ CTEM/TSR + WER CSV)
```bash
vcb-run \
  --stt-model-ids openai_gpt_transcribe,deepgram_nova3 \
  --datapoint-concurrency 4 \
  --entity-concurrency 8 \
  --secret-path /Users/pc/paper-bench/.env \
  --output-dir runs/baseline-run \
  --resume
```
*(Tip: Pass `--metadata data/metadata.technical_it_dev.jsonl` to run & score **only** the 55 software/IT recordings instead of all 300!)*

### C. Judge & Score Custom Transcripts (e.g., Our Audio + Doc Pipeline)
Because `vcb-extract-entities` and `vcb-score-*` are decoupled from `vcb-transcribe`, any custom doc-grounded script only needs to write `runs/<exp>/<my_model_id>/transcripts.json` in VoiceCodeBench's JSON schema (`items: [{"audio_id": "...", "model_transcript": "..."}]`), then run:

```bash
# 1. Run official entity verifier (openai_gpt_5_5_v1) with shared deterministic cache
vcb-extract-entities \
  --metadata data/metadata.jsonl \
  --transcripts-dir runs/doc-exp/my_model_with_doc \
  --output-dir runs/doc-exp \
  --verifier-cache /Users/pc/paper-bench/data/verifier_cache.json \
  --verifier-mode live-fill \
  --concurrency 8 \
  --secret-path /Users/pc/paper-bench/.env \
  --resume

# 2. Score CTEM, TSR, and per-entity-type recall
vcb-score-entities \
  --dataset-root . \
  --metadata data/metadata.jsonl \
  --entity-matches-dir runs/doc-exp \
  --output-dir runs/doc-exp \
  --output-csv runs/doc-exp/results.csv

# 3. Score format-invariant WER into the same results.csv
vcb-score-wer \
  --dataset-root . \
  --metadata data/metadata.jsonl \
  --transcripts-dir runs/doc-exp \
  --output-dir runs/doc-exp \
  --output-csv runs/doc-exp/results.csv

# 4. Generate WER vs. Entity recovery scatter PDF
vcb-make-figures --model-set all
```

---

## 5. Generating Frozen Helper Docs (`scripts/generate_workspace_docs.py`)

Generates transcript-blind Markdown workspace docs (`gpt-5.5`, `reasoning_effort="none"`, `temperature=0.0`, `seed=42`) and validates verbatim inclusion of all canonical targets + $K$ sibling distractors:

```bash
# Dry-run prompt & transcript-blind payload preview (no API call)
/Users/pc/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/bin/python3 \
  /Users/pc/paper-bench/scripts/generate_workspace_docs.py --dry-run --num-distractors 15 --limit 1

# Generate / resume all 300 clips at K=15 (-> data/workspace_docs/k15/)
/Users/pc/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/bin/python3 \
  /Users/pc/paper-bench/scripts/generate_workspace_docs.py --domains all --num-distractors 15 --concurrency 8 --resume

# Generate smaller/larger distractor sweeps (e.g. K=4, K=8, K=30 -> data/workspace_docs/k4/, etc.)
/Users/pc/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/bin/python3 \
  /Users/pc/paper-bench/scripts/generate_workspace_docs.py --domains all --num-distractors 4 --concurrency 8 --resume
```

*(Note: Under our pure single-pass evaluation rule, only models that natively accept `(audio.wav + workspace_doc.md)` in a single pass are run in the doc-grounded track; audio-only baselines remain untouched reference bars.)*
