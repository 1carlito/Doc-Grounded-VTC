# Doc-Grounded-VTC: Document-Grounded Voice-to-Code

Interactive technical report, evaluation suite, frozen `k15` repository entity documents, and copyable dictation skills built on [BeSimple AI's VoiceCodeBench](https://huggingface.co/datasets/besimple-ai/voice-code-bench) (`arXiv:2608.28916v2`).

* Live interactive report & leaderboard: https://doc-grounded-vtc.vercel.app (source: [docs/index.html](docs/index.html))
* Copyable production skills:
  * IDE workspace 2-pass chat voice repair skill: [docs/skills/ide_workspace_skill.md](docs/skills/ide_workspace_skill.md)
  * Non-IDE flagged-error entity memory skill (clinical OS / desktop dictation): [docs/skills/flagged_error_memory_skill.md](docs/skills/flagged_error_memory_skill.md)
* Benchmark prompts:
  * Single-pass multimodal transcription prompt: [prompts/transcribe_v2_shared.txt](prompts/transcribe_v2_shared.txt)
  * 2-pass post-ASR repair prompt (for audio-only STT engines): [prompts/pass2_repair_skill_v1.txt](prompts/pass2_repair_skill_v1.txt)
  * Static coding guide (`tier1_doc` control): [prompts/context_tier1_general_cs_v1.md](prompts/context_tier1_general_cs_v1.md)

## Summary of Findings (55 `technical_it_dev` Developer Clips, 260 Entities, 3,900 Distractors)

* Static coding prompts add ~0% improvement: Across evaluated models on `No Doc` vs. a 1,075-word `Static Coding Guide` ([prompts/context_tier1_general_cs_v1.md](prompts/context_tier1_general_cs_v1.md)), generic prompt rules produce zero statistically significant Task Success Rate (TSR) gain.
* Single-pass repository grounding more than doubles TSR: Pairing a single-pass disambiguation prompt with a transcript-blind ~1,064-word median repository entity document (`15` look-alike sibling distractors per target entity, `3,900` total traps) lifts `gemini-3.5-flash` 2.30× (`41.8% → 96.4%` TSR) and `gpt-audio-mini` 2.19× (`38.2% → 83.6%` TSR) with zero clip regressions.
* Unit-economics flip: `gpt-audio-mini` + Repo Doc (`83.6%` TSR, ~`$0.45/hr`) outperforms ungrounded `gpt-audio-1.5` (`50.9%` TSR, ~`$1.27/hr`) at ~36% of the cost and beats `#1` raw-audio baseline `openai/gpt-live-transcribe` (`50.9%` TSR, `$1.02/hr`) at 44% of the cost. Self-hosted open-weight `oruk/oruk-fourier-2b` (`2B`, single NVIDIA T4) reaches `56.4%` TSR at ~`$0.09/hr`.
* 2-pass post-ASR repair for audio-only STT: Running `claude-haiku-4-5` over frozen `deepgram/nova-3` (`41.8%` TSR, `9.9%` WER) without repository context cuts WER to `5.2%` while crashing TSR to `23.6%` (`+1/-11` flips); adding the `k15` repository entity doc lifts TSR to `81.8%` (`45/55`, `+23/-1`, ~`$0.46/hr` combined).

## Repository Layout

* `docs/`: Static web report (`docs/index.html`), precomputed data (`docs/data/`), social preview card (`docs/og-card.png`), Vercel config (`docs/vercel.json`), and copyable skill files (`docs/skills/`).
* `prompts/`: Single-pass transcription prompt, 2-pass repair prompt, static CS guide, and workspace-doc generator prompt.
* `data/workspace_docs/k15/`: Transcript-blind `gpt-5.5`-generated `k15` Markdown workspace documents (`docs/`) and per-entity distractor audits (`audit/`) for the 55 `technical_it_dev` recordings.
* `eval_results/`: Logged transcripts, entity judgments, and leaderboard CSVs across commercial API models (`helper_doc_eval/`), open-weight GPU Speech-LLMs (`helper_doc_eval_gpu/`), and 2-pass post-ASR repair (`pass2_skill_eval/`).
* `scripts/`: Single-pass API runner (`run_doc_eval.py`), GPU runner (`run_gpu_doc_eval.py`), 2-pass runner (`run_pass2_eval.py`), workspace-doc generator (`generate_workspace_docs.py`), and web data builder (`build_web_data.py`).
  
## Reproducing

1. Copy `.env.example` to `.env` and populate the required API keys, then clone the upstream VoiceCodeBench dataset into `./voice-code-bench`:

```bash
git clone https://huggingface.co/datasets/besimple-ai/voice-code-bench voice-code-bench
```

2. Run or resume evaluations:

```bash
# Commercial multimodal & speech APIs (No Doc, Static Coding Guide, Repo k15 Doc)
./run_eval.sh --conditions no_doc,with_doc
./run_eval.sh --conditions with_doc --context-doc prompts/context_tier1_general_cs_v1.md --context-tag tier1_doc

# Open-weight Speech-LLMs on CUDA GPU (all 3 tiers)
python3 scripts/run_gpu_doc_eval.py --resume

# 2-pass post-ASR repair over frozen audio-only STT
python3 scripts/run_pass2_eval.py --pass2-models claude_haiku_4_5
```

3. Rebuild the static web report data payload from `eval_results/`:

```bash
python3 scripts/build_web_data.py
```

## Other Work

* Carlos Bain and Max Bain, *"Context-Aware Interleaved Batching for WhisperX"* ([arXiv:2608.31170](https://arxiv.org/abs/2608.31170), 2026).
