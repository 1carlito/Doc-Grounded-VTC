# Document-Grounded VoiceCodeBench — Technical Report & Evaluation Design

## 1. Thesis & Gap in Prior Work

Modern speech-to-text (STT) systems achieve low Word Error Rates (`4.5%–7%` WER) on general speech while still corrupting exact technical and workflow-critical entities (`file_path`, `command`, `cli_flag`, `code_symbol`, `environment_variable`, `url`, `version`). On **VoiceCodeBench** (`arXiv:2608.28916`), even strong models like `openai/gpt-transcribe` achieve only **`61.0%` Task Success Rate (TSR)** overall—and drop to **`41.8%` TSR (`23/55`) on the `technical_it_dev` software engineering split** (`0/23` tracked baselines pass TSR on clips like `technical_it_dev_018`).

Existing benchmarks leave a clear gap:
* **VoiceCodeBench** enforces a **raw-audio-only protocol**, banning all reference documents and context hints.
* **ContextASR-Bench** *(2025)* only tests **flat pre-extracted hotword lists** or single domain tags, not realistic unstructured workspace documents.
* **ProfASR-Bench** *(2025)* tests short speaker/domain profile prompts on synthetic TTS audio and reports a "Context-Utilization Gap."

**Core Research Question:**  
When speech-capable models (`Speech-LLMs` and `Omni` multimodal models) are given a **realistic, noisy pre-existing workspace document** (`README.md`, directory tree, `.env.example`, CLI reference, `CHANGELOG.md`) alongside raw audio in **a single native pass** (with **zero external post-ASR LLM editing**), how much does exact entity recovery (`CTEM`, `TSR`) improve—and how does performance scale with distractor density ($K$)?

---

## 2. Dataset & Frozen Helper Documents (`data/workspace_docs/`)

* **Base Audio & Annotations:** [voice-code-bench](file:///Users/pc/paper-bench/voice-code-bench) (`300` human-recorded WAV files, `5.587` hours, `85` speakers, `1,482` target entities across `26` entity types and `8` domains, including `55` pure `technical_it_dev` clips and `20` `dense_mixed_stress` clips).
* **Transcript-Blind Helper-Doc Generation:**
  * Prompt template: [generate_workspace_doc_v1.txt](file:///Users/pc/paper-bench/prompts/generate_workspace_doc_v1.txt)
  * Generator & validator: [generate_workspace_docs.py](file:///Users/pc/paper-bench/scripts/generate_workspace_docs.py)
  * Pinned generator config: `gpt-5.5`, `reasoning_effort="none"`, `temperature=0.0`, `seed=42`, strict JSON schema.
  * **Anti-Cheating Guarantees:**
    1. Generator receives **only** `{audio_id, domain, scenario, target_entities[{type, role, canonical}]}`—it never sees `transcripts.canonical`, `transcripts.acoustic`, or `entities[].acoustic`.
    2. Every target entity is embedded alongside **exact $K$ distinct, structurally matched sibling distractors** in the same section/table/tree with randomized position and zero highlighting.
    3. Automated validation asserts **100% verbatim presence** of all target canonical strings and all $K \times \text{entity\_count}$ distractors.
* **Completed Artifact (`K = 15`):**
  * Location: `/Users/pc/paper-bench/data/workspace_docs/k15/` ([manifest.json](file:///Users/pc/paper-bench/data/workspace_docs/k15/manifest.json))
  * Coverage: **`300 / 300`** docs verified (`1,482 / 1,482` targets, `22,230 / 22,230` sibling distractors; `785`–`2,006` words, median `1,367` words / `8,927` chars).
  * Planned distractor-scaling sweep: `K = 4`, `K = 8`, `K = 15` (done), `K = 30`.

---

## 3. Strict Single-Pass Protocol (No External LLM Post-Correction)

To avoid turning speech evaluation into a text-LLM editing test, **no external post-ASR LLM (`ASR -> GPT-5.5`) is bolted onto audio-only models**:

1. **Eligibility Rule:** A model enters the document-grounded track only if **that single model** natively accepts `(audio.wav + workspace_doc.md)` in one inference call. Audio-only models (`Parakeet-TDT`, `Zipformer`, `CTC`, closed non-promptable APIs) remain untouched as raw-audio baseline reference bars.
2. **Paired Conditions per Model:**
   * **`No-Doc` Baseline:** `Audio` + fixed verbatim transcription prompt (`temperature=0`, strict `{"transcript": "..."}` JSON output schema so wrapper chatter cannot corrupt WER).
   * **`+ Helper Doc` (`k15`, then `k4`/`k8`/`k30`):** `Audio` + identical transcription instruction + frozen `docs/<audio_id>.md`.
3. **Model Lineup:**
   * **Phase 1 — CPU + API Models (`.env` keys, zero local GPU required, saved in `eval_results/phase1_k15/`):**
     * **Google Gemini (1M context):** `gemini-transcribe-1` (Dedicated Speech-LLM), `gemini-3.5-flash` (True Omni)
     * **OpenAI Chat Audio (128k context):** `gpt-audio-1.5` (Flagship Omni), `gpt-audio-mini` (Small Omni) (`modalities=["text"]`)
     * *(Note: `openai/gpt-transcribe` on `/v1/audio/transcriptions` caps `prompt` at `8,192` chars—fits `71/300` raw `k15` docs, and fits `300/300` raw docs at `K=4` / `K=8`.)*
   * **Phase 2 — Open-Weight Speech-LLMs on GPU ([run_gpu_doc_eval.py](file:///Users/pc/paper-bench/scripts/run_gpu_doc_eval.py), saved in `eval_results/phase2_gpu_k15/`):**
     * **15 `g4dn.xlarge`-ready (`≤4B`) HF `transformers` models:** `oruk/oruk-fourier-2b` (`65k` ctx), `Musci-research/Musci-ASR-qwen-1019-hf` (`65k`), `oruk/orukqwen-asr-1.7b` (`65k`), `Qwen/Qwen3-ASR-1.7B-hf` & `0.6B-hf` (`65k`), `Reson8/Rumble-2-Flash` (`65k`), `mistralai/Voxtral-Mini-3B-2507` & `Voxtral-Mini-4B-Realtime-2602` (`131k`), `ibm-granite/granite-speech-5.0-2b` (`16k`) / `4.1-2b` / `4.0-1b-speech`, `Edge0/ARK-ASR-0.6B` & `Audio8-ASR-0.1B` (`32k`), `OpenMOSS-Team/MOSS-Transcribe-Diarize` (`131k`), `FunAudioLLM/Fun-ASR-Nano-2512-hf` (`40k`).
     * *(Larger `7B–30B` checkpoints in [LEADERBOARD_ARCHITECTURES.md](file:///Users/pc/paper-bench/LEADERBOARD_ARCHITECTURES.md) require `24–80 GB` Ampere/Ada GPUs.)*

---

## 4. Metrics & Reproducibility Guarantees

* **Official VoiceCodeBench Metrics (unmodified CLI scorer):**
  * **TSR (Task Success Rate):** % of clips where **all** target entities are recovered without error.
  * **CTEM (Canonical Token/Entity Match):** % of individual target entities recovered, overall and by all 26 entity types.
  * **Format-Invariant WER:** Evaluates non-entity conversational fidelity alongside entity spans (`metrics.py`).
* **Distractor Hallucination Rate (`DHR`):**
  * Deterministic check counting how many of the $K \times \text{entity\_count}$ known sibling distractors from `audit/<audio_id>.json` falsely appear in `model_transcript` (catches doc-dumping or over-biasing at zero API cost).
* **Reproducibility Controls:**
  * Shared deterministic `VerifierCache` (`--verifier-cache data/verifier_cache.json --verifier-mode live-fill`) on `openai_gpt_5_5_v1` so identical transcripts always receive identical entity judgments.
  * Every `transcripts.json` logs returned `model` snapshot ID, `system_fingerprint`, `doc_sha256`, `prompt_sha256`, wall-clock latency (`ms`), and token counts in `run_metadata`.
