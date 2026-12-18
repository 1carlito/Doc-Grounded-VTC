# Open ASR Leaderboard (77 Models) — Architecture Classification

Source table: Hugging Face Open ASR Leaderboard (`v1.18.0`, English short-form + VoiceCodeBench CTEM).

## Architecture Legend & Summary Counts

| Architecture Bucket | Confirmed (Open / Published) | Suspected (Closed APIs) | Total | How It Works |
| :--- | :---: | :---: | :---: | :--- |
| **True Omni (Any-to-Any LLM)** | 1 | 0 | **1** | Native multimodal LLM trained across text, image, and audio (`gemma-4-E4B-it`). |
| **Speech-LLM (Audio Encoder $\rightarrow$ LLM Decoder)** | 28 | 6 | **34** | Single-pass end-to-end model: audio encoder + adapter projected directly into a pretrained LLM decoder (`Qwen3`, `Mistral`, `Gemma-4`, `Granite`, `Llama`, `GPT`). |
| **Cascaded (ASR $\rightarrow$ LLM / Reranker / ITN)** | 2 | 5 | **7** | Sequential 2-stage pipeline: acoustic ASR generates draft/candidates $\rightarrow$ LLM, consensus reranker, or neural ITN rewrites/formats text. |
| **Ensemble (Multi-Model Fusion)** | 4 | 0 | **4** | Multiple ASR models/streams fused via token-space merging, ROVER confusion networks, or a per-clip arbiter. |
| **Dedicated ASR (Non-LLM)** | 26 | 5 | **31** | Pure acoustic-to-token models without a pretrained text LLM: Seq2Seq (`Whisper`, `Canary`, `Conformer`), Transducer (`Parakeet TDT`, `Zipformer`, `RNN-T`), `CTC`, or `SSM`. |
| **Total** | **61** | **16** | **77** | *(Closed APIs with published architectural papers/docs—`#7`, `#9`, `#11`, `#15`, `#16`, `#24`, `#36`—are counted under Confirmed.)* |

---

## Full 77-Model Table & Single-Pass Helper-Doc Eligibility

Under our **pure single-pass rule** (no external `ASR -> GPT-5.5` post-editing):
* **`Yes — Full Doc` (`24` of 77, all open-weight Speech-LLMs / Omni):** Accepts our full raw `k15` Markdown doc (`6,155`–`11,855` chars / `~2k` tokens) + audio natively in one pass (`4k`–`262k` token windows).
* **`Partial — ≤8,192 chars` (`1` of 77: `#36 openai/gpt-transcribe`):** Single-pass native `prompt`, capped at `8,192` chars (`71/300` raw `k15` docs fit; `300/300` fit at smaller `K` like `K=4`/`K=8`). *(Off-board OpenAI `gpt-4o-audio-preview` and Google `gemini-3.5-transcribe / flash / pro` accept `300/300` full `k15` docs natively via API.)*
* **`No — Keyterms / ≤224 tok` (`12` of 77):** Only accepts keyword arrays or Whisper's 224-token prompt; cannot ingest full Markdown docs.
* **`No` (`40` of 77):** Pure audio-only models, closed endpoints without prompt fields, or closed dictation apps (kept only as raw-audio baseline reference scores).

* **Access:** `Open` = Open-weight checkpoint; `API` = Proprietary cloud API; `App` = Dictation app backend.

| Rank | Model | Access | WER (%) | VCB CTEM (%) | Architecture Type | Sub-Architecture & Backing Evidence (*Suspected* noted for undisclosed APIs) | Native Doc / Prompt Input |
| :---: | :--- | :---: | :---: | :---: | :--- | :--- | :---: |
| 1 | `yoob/yoob-asr-pro-v1` | API | 4.47 | 84.21 | **Speech-LLM** *(Suspected)* | Undisclosed proprietary API; WER/CTEM ratio (ultra-low WER, mid-80s CTEM) aligns with fine-tuned Conformer + compact LLM decoder or heavily scaled Seq2Seq. | Unknown |
| 2 | `zoom/scribe_v2.1_pro` | API | 4.87 | 90.82 | **Cascaded** *(Suspected)* | Undisclosed Zoom meeting transcription stack; extreme CTEM (`90.82%`) + higher finalization latency strongly points to Conformer ASR + neural/LLM formatting & entity rescorer. | None (closed) |
| 3 | `ishiki-labs/ishiki-asr-1.0` | Open | 5.02 | 79.76 | **Ensemble** | Published: Cortical multi-stream ensemble fusing Whisper acoustic encoders into a Qwen token space via weight-space programming. | None |
| 4 | `eesi-ai/nur-v1` | API | 5.07 | 81.98 | **Dedicated ASR** *(Suspected)* | Undisclosed conversational voice API; `81.98%` CTEM (typical of strong non-LLM Conformer/Seq2Seq without LLM entity formatting). | Unknown |
| 5 | `OtterAI/speech-v3.1` | App | 5.21 | 90.96 | **Cascaded** *(Suspected)* | Undisclosed meeting dictation pipeline; `#1` overall CTEM (`90.96%`) strongly indicates acoustic ASR + domain/LLM post-processing & structured ITN. | App-only |
| 6 | `p99lab/audrey-1` | API | 5.37 | 88.26 | **Speech-LLM** *(Suspected)* | Undisclosed API supporting free-form context prompts and structured entity/address formatting (`88.26%` CTEM); likely Audio-Encoder + LLM decoder. | Keyterms / Short |
| 7 | `Sonaflow/bessel-consensus3-r1` | API | 5.40 | 61.88 | **Cascaded** | Published: Multi-ASR candidate generation followed by Bessel audio-grounded consensus/reranking layer. | None |
| 8 | `Banafo/KrokoMusci` | Open | 5.49 | 85.56 | **Ensemble** | Published: Ensemble combining `Kroko` (Zipformer transducer) + `Musci` (`Qwen3-ASR` Speech-LLM). | None |
| 9 | `microsoft/azure-speech-09-2026` | API | 5.50 | 87.79 | **Speech-LLM** | Published ("Azure LLM-Speech"): Multimodal speech foundation LLM replacing legacy cascaded Azure STT. | Keyterms / Short |
| 10 | `oruk/oruk-fourier-2b` | Open | 5.52 | 90.01 | **Speech-LLM** | Confirmed (`config.json`): Fine-tune of `Qwen/Qwen3-ASR-1.7B` (AuT audio encoder + Qwen3 LLM decoder). | Full Text |
| 11 | `modulate/velma-2-stt-batch` | API | 5.57 | 87.45 | **Ensemble** | Published: Modulate "Ensemble Listening Model (ELM)" coordinating specialized acoustic/semantic sub-models. | None |
| 12 | `TheStageAI/thewhisper-large-v3-turbo` | Open | 5.65 | 83.13 | **Dedicated ASR** | Confirmed (`config.json`): Quantized/optimized `openai/whisper-large-v3-turbo` Transformer Seq2Seq. | Keyterms / Short (224 tok) |
| 13 | `opusclip/steno-v1-preview` | API | 5.67 | 90.08 | **Speech-LLM** *(Suspected)* | Undisclosed OpusClip model; `90.08%` CTEM matches `Qwen3-ASR` / `Voxtral` Speech-LLM signature on structured flags & handles. | Unknown |
| 14 | `Musci-research/Musci-ASR-qwen-1019-hf` | Open | 5.70 | 89.88 | **Speech-LLM** | Confirmed (`config.json`): GRPO fine-tune of `Qwen3-ASR` (Audio encoder + Qwen3 LLM decoder). | Full Text |
| 15 | `mistral/voxtral-small-transcribe-3` | API | 5.89 | 89.47 | **Speech-LLM** | Published: Bidirectional audio encoder + MLP adapter + `Mistral Small 4` LLM decoder. | Keyterms / Short (`context_bias`) |
| 16 | `mistral/voxtral-mini-transcribe-3` | API | 5.93 | 89.61 | **Speech-LLM** | Published: Audio encoder + MLP adapter + `Ministral 3B` LLM decoder. | Keyterms / Short (`context_bias`) |
| 17 | `elevenlabs/scribe_v2` | API | 5.93 | — | **Speech-LLM** *(Suspected)* | Undisclosed batch STT engine with 100-term keyterm prompting & 90-language zero-shot switching; likely Encoder-Decoder or Speech-LLM with structured entity heads. | Keyterms / Short |
| 18 | `reson8/rumble-2` | API | 5.95 | 89.68 | **Speech-LLM** *(Suspected)* | Closed flagship sibling of open `#32 Rumble-2-Flash` (which is `Qwen3-ASR`); `89.68%` CTEM confirms larger Speech-LLM backbone (likely `Qwen3-ASR-1.7B+`). | Keyterms / Short |
| 19 | `salesforce-sovereign-intelligence/SOV-Transcribe-1` | Open | 5.96 | 88.39 | **Speech-LLM** | Confirmed (`config.json`): `whisper-large-v3` encoder + `google/gemma-4-26B-A4B-it` MoE LLM decoder. | Full Text |
| 20 | `HojoAI/Hojo-ASR-V1.5` | Open | 5.97 | 80.16 | **Speech-LLM** | Confirmed (model card): Multi-frame acoustic encoder + adapter + `Qwen3` LLM decoder. | Full Text |
| 21 | `oruk/orukqwen-asr-1.7b` | Open | 5.97 | 86.84 | **Speech-LLM** | Confirmed (`config.json`): RL/model-soup fine-tune of `Qwen/Qwen3-ASR-1.7B`. | Full Text |
| 22 | `gabsy/gabsy-ear` | App | 5.98 | 86.91 | **Cascaded** *(Suspected)* | Undisclosed dictation-app pipeline; dictation apps typically pair fast ASR (Whisper/Parakeet/Qwen-ASR) with lightweight LLM cleanup/formatting. | App-only |
| 23 | `FluidVoice-Labs/fluid-speech-pro` | Open | 6.06 | 83.87 | **Dedicated ASR** | Confirmed (`config.json`): `ParakeetForTDT` (FastConformer Token-and-Duration Transducer, 0.6B). | None |
| 24 | `sophea/asr-k1` | API | 6.11 | — | **Ensemble** | Published (arXiv): Learned per-clip arbiter / ROVER ensemble routing across 1.7B speech models and Whisper variants. | None |
| 25 | `nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-FP8` | Open | 6.12 | 86.30 | **Speech-LLM** | Confirmed (`config.json`): NeMo SpeechLM combining FastConformer encoder + 30B-A4B MoE Nemotron LLM (FP8). | Full Text |
| 26 | `nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B` | Open | 6.13 | 85.70 | **Speech-LLM** | Confirmed (`config.json`): Full-precision BF16 checkpoint of `#25` (FastConformer + 30B-A4B MoE LLM). | Full Text |
| 27 | `Qwen/Qwen3-ASR-1.7B-hf` | Open | 6.15 | 86.64 | **Speech-LLM** | Confirmed (`config.json`): AuT audio encoder + `Qwen3` 1.7B LLM decoder. | Full Text |
| 28 | `assemblyai/universal-3-5-pro` | API | 6.21 | 86.50 | **Speech-LLM** *(Suspected)* | Undisclosed async foundation STT supporting `keyterms_prompt` contextual biasing; likely Conformer encoder + LLM/autoregressive semantic decoder. | Keyterms / Short |
| 29 | `moondream/parakeet-ultra` | Open | 6.56 | 84.41 | **Dedicated ASR** | Confirmed (`config.json`): Post-trained `nvidia/parakeet-tdt-0.6b-v3` (FastConformer TDT). | None |
| 30 | `smallestai/pulse` | API | 6.57 | 86.98 | **Dedicated ASR** *(Suspected)* | Undisclosed sub-70ms streaming STT; ultra-low latency + inline emotion/PII heads points to streaming Conformer/Transducer + neural ITN rather than a heavy LLM. | Keyterms / Short |
| 31 | `Banafo/Kroko-ASR-XL-EN-Offline (fast-gpu-asr)` | Open | 6.59 | 80.77 | **Dedicated ASR** | Confirmed (tags): Zipformer Transducer running on `fast-gpu-asr`. | None |
| 32 | `Reson8/Rumble-2-Flash` | Open | 6.60 | 85.29 | **Speech-LLM** | Confirmed (`config.json`): Distilled/fine-tuned `Qwen/Qwen3-ASR-0.6B` (Audio encoder + Qwen3 LLM). | Full Text |
| 33 | `ibm-granite/granite-speech-5.0-2b` | Open | 6.68 | 72.94 | **Speech-LLM** | Confirmed (`config.json`): Conformer speech encoder + adapter + `Granite-4.0-1B` LLM decoder. | Full Text |
| 34 | `CohereLabs/cohere-transcribe-03-2026` | Open | 6.72 | 79.62 | **Dedicated ASR** | Published: 2B Conformer encoder + lightweight scratch-trained Transformer decoder (non-LLM). | None |
| 35 | `Edge0/ARK-ASR-0.6B` | Open | 6.75 | 82.66 | **Speech-LLM** | Confirmed (`config.json`): Whisper-style RoPE encoder + MLP adapter + `Qwen2` 0.6B causal LLM decoder. | Full Text |
| 36 | `openai/gpt-transcribe` | API | 6.80 | 90.01 | **Speech-LLM** | Published: OpenAI audio-to-text GPT decoder model accepting unstructured text/keyword prompts (`8,192`-char API cap). | Partial (≤8,192 chars) |
| 37 | `sprag/symphony` | API | 6.85 | 90.35 | **Cascaded** *(Suspected)* | Undisclosed voice-agent STT; outlier gap between mediocre WER (`6.85%`, `#37`) and `#3` CTEM (`90.35%`) is a classic signature of Speech-LLM or post-ASR LLM entity/ITN cleanup. | Unknown |
| 38 | `gladia/solaria-3` | API | 6.86 | 84.48 | **Cascaded** *(Suspected)* | Undisclosed batch enterprise ASR (historically Whisper/Conformer-derived backbone + custom vocabulary & structured post-processing pipeline). | Keyterms / Short |
| 39 | `nvidia/parakeet-tdt-0.6b-v2 (fast-gpu-asr)` | Open | 6.91 | 80.16 | **Dedicated ASR** | Confirmed: FastConformer Token-and-Duration Transducer (0.6B) via `fast-gpu-asr`. | None |
| 40 | `OpenMOSS-Team/MOSS-Transcribe-Diarize` | Open | 6.91 | 80.70 | **Speech-LLM** | Confirmed (`config.json`): Whisper audio encoder + `Qwen3` causal LLM decoder (`0.9B`). | Full Text |
| 41 | `nvidia/canary-qwen-2.5b` | Open | 6.92 | 83.20 | **Speech-LLM** | Confirmed (NeMo SALM): FastConformer encoder + `Qwen-2.5` LLM decoder (`2.5B`). | Full Text |
| 42 | `nvidia/parakeet-tdt-0.6b-v2` | Open | 6.93 | 85.70 | **Dedicated ASR** | Confirmed: FastConformer Token-and-Duration Transducer (0.6B, English). | None |
| 43 | `nvidia/parakeet-tdt-0.6b-v3 (fast-gpu-asr)` | Open | 6.95 | 77.67 | **Dedicated ASR** | Confirmed: Multilingual FastConformer TDT (0.6B) via `fast-gpu-asr`. | None |
| 44 | `ibm-granite/granite-speech-5.0-470m-turboctc-nc` | Open | 6.98 | 57.96 | **Dedicated ASR** | Confirmed (`config.json`): Pure non-autoregressive Conformer **CTC** encoder (`GraniteSpeech5ForCTC`). | None |
| 45 | `meta/muse-voice-transcribe` | API | 7.00 | 78.27 | **Dedicated ASR** *(Suspected)* | Closed ultra-low-latency streaming ASR w/ 20-speaker diarization; `78.27%` CTEM + streaming focus fits causal Conformer Transducer/Seq2Seq with shallow vocab biasing. | Keyterms / Short |
| 46 | `ibm-granite/granite-speech-4.1-2b` | Open | 7.03 | 73.75 | **Speech-LLM** | Confirmed (`config.json`): Conformer encoder + projector + `Granite-4.0-1B` LLM decoder. | Full Text |
| 47 | `nvidia/parakeet-tdt-0.6b-v3` | Open | 7.04 | 78.81 | **Dedicated ASR** | Confirmed (`config.json`): Multilingual FastConformer TDT (0.6B). | None |
| 48 | `fonada/kapture-v3` | API | 7.05 | 84.68 | **Dedicated ASR** *(Suspected)* | Closed telephony/Hinglish low-latency (~60ms) STT; latency profile matches Conformer Seq2Seq/Transducer + ITN. | Unknown |
| 49 | `FermionResearch/Phonon-2.5-English` | Open | 7.05 | 82.12 | **Dedicated ASR** | Confirmed (model card): Low-bit MLX quantization of `nvidia/parakeet-tdt-0.6b-v3` (FastConformer TDT). | None |
| 50 | `Qwen/Qwen3-ASR-0.6B-hf` | Open | 7.07 | 80.84 | **Speech-LLM** | Confirmed (`config.json`): AuT audio encoder + `Qwen3` 0.6B LLM decoder. | Full Text |
| 51 | `ibm-granite/granite-speech-4.1-2b-nar` | Open | 7.16 | 53.78 | **Cascaded** | Confirmed (model card): 2-stage CTC draft recognizer $\rightarrow$ non-autoregressive `Granite-4.0-1B` LLM conditional transcript editor. | None |
| 52 | `FermionResearch/Phonon-2.5` | Open | 7.16 | 83.00 | **Dedicated ASR** | Confirmed (model card): Multilingual low-bit MLX quantization of `parakeet-tdt-0.6b-v3` (TDT). | None |
| 53 | `SpeedAudio261119/SpeedASR-v1-65M` | Open | 7.38 | 77.46 | **Dedicated ASR** | Confirmed (model card): 65.5M-parameter Icefall Zipformer Transducer. | None |
| 54 | `ibm-granite/granite-speech-5.0-470m-turboctc` | Open | 7.41 | 58.03 | **Dedicated ASR** | Confirmed (`config.json`): Multilingual pure Conformer **CTC** (`GraniteSpeech5ForCTC`). | None |
| 55 | `mistralai/Voxtral-Small-24B-2507` | Open | 7.44 | 88.06 | **Speech-LLM** | Confirmed (`config.json`): Audio-chat Speech-LLM (`audio-text-to-text`) built on `Mistral-Small-24B`. | Full Text |
| 56 | `nvidia/nemotron-speech-streaming-en-0.6b` | Open | 7.47 | 75.57 | **Dedicated ASR** | Confirmed (`config.json`): Cache-aware streaming FastConformer **RNN-T** (`0.6B`). | None |
| 57 | `ibm-granite/granite-4.0-1b-speech` | Open | 7.69 | 72.81 | **Speech-LLM** | Confirmed (`config.json`): Conformer encoder + `Granite-4.0-1B` LLM decoder. | Full Text |
| 58 | `soundsgoodai/Zipformer-cr-ctc-transducer-XL-290M (beam)` | Open | 8.07 | 72.54 | **Dedicated ASR** | Confirmed: 290M Zipformer hybrid CTC/Transducer (modified beam search). | None |
| 59 | `openai/whisper-large-v3` | Open | 8.24 | 87.31 | **Dedicated ASR** | Confirmed (`config.json`): 1.55B scratch-trained Transformer Encoder-Decoder Seq2Seq. | Keyterms / Short (224 tok) |
| 60 | `mistralai/Voxtral-Mini-3B-2507` | Open | 8.32 | 84.68 | **Speech-LLM** | Confirmed (`config.json`): Audio-chat Speech-LLM (`audio-text-to-text`) built on `Ministral-3B`. | Full Text |
| 61 | `nvidia/canary-1b-v2` | Open | 8.43 | 75.84 | **Dedicated ASR** | Confirmed (`config.json`): FastConformer Encoder + scratch-trained Transformer Decoder (non-LLM). | None |
| 62 | `FunAudioLLM/Fun-ASR-Nano-2512-hf` | Open | 8.54 | 69.77 | **Speech-LLM** | Confirmed (`config.json`): 70-layer audio encoder + `Qwen3` causal LLM decoder. | Full Text |
| 63 | `OpenLLM-France/Luciole-8B-Audio-1.0` | Open | 8.73 | 76.99 | **Speech-LLM** | Confirmed (`config.json`): NeMo SALM pairing `parakeet-tdt-0.6b-v3` encoder + `Luciole-8B` LLM. | Full Text |
| 64 | `openai/whisper-large-v3-turbo` | Open | 8.75 | 85.76 | **Dedicated ASR** | Confirmed (`config.json`): 809M pruned-decoder Transformer Seq2Seq (4 decoder layers). | Keyterms / Short (224 tok) |
| 65 | `lokutor/conv-2.0` | API | 9.22 | 64.30 | **Dedicated ASR** *(Suspected)* | Closed compact on-prem/CPU voice-agent micro-model; low CTEM (`64.30%`) + CPU footprint strongly indicates small CTC or Transducer. | None (closed) |
| 66 | `espnet/owsm_ctc_v4_1B` | Open | 9.26 | 49.93 | **Dedicated ASR** | Confirmed (model card): 1B Encoder-only E-Branchformer **CTC** (`OWSM-CTC v4`). | None |
| 67 | `Edge0/Audio8-ASR-0.1B` | Open | 9.30 | 75.37 | **Speech-LLM** | Confirmed (`config.json`): Ultra-tiny `ArkasrForConditionalGeneration` (audio encoder + causal LM decoder w/ hotword support). | Full Text |
| 68 | `hf-audio/omniasr-llm-7b-v2` | Open | 9.51 | 65.65 | **Speech-LLM** | Confirmed (`config.json`): Meta Omnilingual 128-layer audio encoder + 12-layer `Llama` LLM decoder (1,600+ languages). | Full Text |
| 69 | `microsoft/VibeVoice-ASR-HF` | Open | 9.54 | 83.20 | **Speech-LLM** | Confirmed (`config.json`): Speech/diarization encoder + 28-layer `Qwen2` LLM decoder (`audio-text-to-text`). | Full Text |
| 70 | `mistralai/Voxtral-Mini-4B-Realtime-2602` | Open | 9.72 | 83.67 | **Speech-LLM** | Confirmed (`config.json`): Causal streaming audio encoder + `Ministral-3-3B` LLM decoder. | Full Text |
| 71 | `soundsgoodai/Zipformer-cr-ctc-transducer-XL-290M (greedy)` | Open | 9.95 | 56.07 | **Dedicated ASR** | Confirmed: Same 290M Zipformer checkpoint as `#58` using greedy CTC decoding (note CTEM drop: `72.54%` $\rightarrow$ `56.07%`). | None |
| 72 | `futo-org/asr4all-l` | Open | 9.97 | 53.78 | **Dedicated ASR** | Confirmed (`config.json`): Edge/on-device streaming **CTC** model (`Asr4AllForCTC`). | None |
| 73 | `qvac/TranscribePsy-250M-EU-sub` | Open | 10.48 | 76.65 | **Dedicated ASR** | Confirmed (model card): 254M pruned FastConformer Transducer derived from `parakeet-tdt-0.6b-v3`. | None |
| 74 | `abr-ai/niagara-84m-batch.en` | Open | 10.90 | 45.48 | **Dedicated ASR** | Confirmed (model card): 84M CPU/edge **State-Space Model (SSM)** acoustic recognizer. | None |
| 75 | `nvidia/nemotron-3.5-asr-streaming-0.6b` | Open | 11.09 | 59.78 | **Dedicated ASR** | Confirmed (`config.json`): Cache-aware multilingual streaming FastConformer **RNN-T** (`0.6B`). | None |
| 76 | `google/gemma-4-E4B-it` | Open | 13.20 | 77.73 | **True Omni** | Confirmed (`config.json`): Native general-purpose `any-to-any` multimodal LLM (text, image, audio). | Full Text |
| 77 | `hf-audio/omniasr-ctc-7b-v2` | Open | 13.28 | 55.53 | **Dedicated ASR** | Confirmed (`config.json`): Meta Omnilingual 7B pure **CTC** encoder (`OmniASRForCTC`). | None |
