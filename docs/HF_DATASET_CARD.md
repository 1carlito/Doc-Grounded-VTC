---
license: apache-2.0
task_categories:
  - automatic-speech-recognition
language:
  - en
tags:
  - speech
  - audio
  - code
  - voice-agents
  - context-grounding
  - benchmark
pretty_name: Document-Grounded VoiceCodeBench (Helper Docs & Context Ladder)
---

# Document-Grounded VoiceCodeBench

Companion context-grounding benchmark and evaluation suite built on [besimple-ai/voice-code-bench](https://huggingface.co/datasets/besimple-ai/voice-code-bench) (`arXiv:2608.28916v2`), measuring how single-pass speech models (`True Omni` vs. `Speech-LLMs`) utilize static domain priming vs. noisy repository documentation when transcribing software engineering voice commands.

## Three-Tier Context Protocol

All conditions share one leak-free transcription prompt (`prompts/transcribe_v2_shared.txt`, `0 / 1,482` entity overlap):

1. `no_doc` — Raw audio + shared prompt only.
2. `tier1_doc` (General CS Doc) — Raw audio + static `1,075`-word software engineering & coding-agent reference (`prompts/context_tier1_general_cs_v1.md`).
3. `k15_doc` (Repo Workspace Doc) — Raw audio + transcript-blind per-clip workspace `.md` (`data/workspace_docs/k15/docs/<audio_id>.md`, `1,064`-word median across the `55` `technical_it_dev` clips; `1,367`-word median across all `300` clips) embedding every target entity alongside 15 look-alike sibling distractors (`22,230` audited distractors across all `300` clips; `3,900` across the `55` `technical_it_dev` clips).

## Headline Results (`55` `technical_it_dev` Clips, `260` Entities)

| Model | Type | TSR: No Doc | TSR: General Doc | TSR: Repo `k15` Doc | CTEM (`No → Gen → k15`) | WER (`No → k15`) | `k15` DHR |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `gpt-audio-1.5` | True Omni | `50.91%` | `50.91%` | `96.36%` | `83.1 → 83.1 → 99.2%` | `3.00 → 2.16%` | `0.077%` |
| `gpt-audio` | True Omni (Gen-1) | `43.64%` | `54.55%` | `96.36%` | `80.8 → 86.9 → 99.2%` | `3.94 → 2.91%` | `0.000%` |
| `gemini-3.5-flash` | True Omni | `41.82%` | `45.45%` | `96.36%` | `81.2 → 82.3 → 98.8%` | `3.02 → 2.00%` | `0.026%` |
| `gpt-audio-mini` | True Omni (Mini) | `38.18%` | `36.36%` | `83.64%` | `75.8 → 78.1 → 96.2%` | `8.33 → 5.05%` | `0.000%` |
| `gemini-transcribe-1` | Speech-LLM | `47.27%` | `47.27%` | `47.27%` *(55/55 identical)* | `82.7 → 82.7 → 82.7%` | `2.77 → 2.77%` | `0.051%` |
| `gemini-3.5-flash-lite` | True Omni (Lite) | `23.64%` | `23.64%` | `45.45%` | `71.5 → 70.8 → 83.8%` | `5.32 → 4.26%` | `0.026%` |
| `oruk/oruk-fourier-2b` | Open Speech-LLM | `43.64%` | `41.82%` | `56.36%` | `82.3 → 81.9 → 87.3%` | `8.55 → 7.76%` | `0.000%` |
| `Musci-ASR-qwen-1019-hf` | Open Speech-LLM | `45.45%` | `40.00%` | `52.73%` | `81.5 → 80.0 → 85.4%` | `8.43 → 6.67%` | `0.026%` |
| `oruk/orukqwen-asr-1.7b` | Open Speech-LLM | `40.00%` | `40.00%` | `50.91%` | `78.5 → 78.5 → 83.5%` | `7.41 → 6.06%` | `0.103%` |
| `Qwen/Qwen3-ASR-1.7B-hf` | Open Speech-LLM | `36.36%` | `38.18%` | `47.27%` | `75.8 → 78.1 → 83.1%` | `6.19 → 5.22%` | `0.179%` |
| `Voxtral-Mini-3B-2507` | Open Speech-LLM | `34.55%` | `36.36%` | `43.64%` | `75.4 → 76.5 → 81.2%` | `8.57 → 7.79%` | `0.026%` |
| `Qwen/Qwen3-ASR-0.6B-hf` | Open Speech-LLM | `18.18%` | `27.27%` | `34.55%` | `63.1 → 66.2 → 68.8%` | `7.05 → 7.28%` | `0.744%` |
| `granite-speech-5.0-2b` | Open Speech-LLM | `14.55%` | `3.64%` | `3.64%` *(collapse)* | `61.9 → 30.0 → 31.5%` | `9.75 → 88.31%` | `3.205%` *(125 dumped)* |

## Reproducing or Submitting a New Model

```bash
# API evaluation (3 conditions)
./run_eval.sh --output-dir eval_results/helper_doc_eval --system-prompt prompts/transcribe_v2_shared.txt --context-doc prompts/context_tier1_general_cs_v1.md --context-tag tier1_doc
./run_eval.sh --output-dir eval_results/helper_doc_eval --system-prompt prompts/transcribe_v2_shared.txt --conditions with_doc

# Open-weight GPU Speech-LLMs (all 3 conditions in one pass)
./run_gpu_eval.sh
```
