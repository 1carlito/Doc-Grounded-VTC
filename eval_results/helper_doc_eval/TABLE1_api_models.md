# Table 1 — Context Type vs. Technical Entity Accuracy (API models)

**Setup:** 55 `technical_it_dev` VoiceCodeBench clips (260 target entities). All three conditions use the identical leak-free system prompt (`prompts/transcribe_v2_shared.txt`, sha256 `e23a271e3a7c…`) and an identical `REFERENCE CONTEXT` wrapper; only the document content differs.

| Condition | Document |
| :--- | :--- |
| **No doc** | Prompt only |
| **General doc** | `prompts/context_tier1_general_cs_v1.md`, same static ~1,075-word general software-engineering guide for every clip (0 test entities) |
| **k15 doc** | Per-clip workspace doc (`data/workspace_docs/k15/docs/<id>.md`) containing every spoken entity plus 15 look-alike distractors each |

## Main table

| Model | TSR: No doc | TSR: General doc | TSR: k15 doc | CTEM: No doc | CTEM: General doc | CTEM: k15 doc | WER: No doc | WER: General doc | WER: k15 doc |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `gpt-audio-1.5` | 50.91% (28/55) | 50.91% (28/55) | **96.36% (53/55)** | 83.08% | 83.08% | **99.23%** | 3.00% | 3.58% | **2.16%** |
| `gpt-audio` | 43.64% (24/55) | 54.55% (30/55) | **96.36% (53/55)** | 80.77% | 86.92% | **99.23%** | 3.94% | 6.68% | **2.91%** |
| `gemini-3.5-flash` | 41.82% (23/55) | 45.45% (25/55) | **96.36% (53/55)** | 81.15% | 82.31% | **98.85%** | 3.02% | 2.22% | **2.00%** |
| `gpt-audio-mini` | 38.18% (21/55) | 36.36% (20/55) | **83.64% (46/55)** | 75.77% | 78.08% | **96.15%** | 8.33% | 9.11% | **5.05%** |
| `gemini-transcribe-1` | 47.27% (26/55) | 47.27% (26/55) | 47.27% (26/55) | 82.69% | 82.69% | 82.69% | 2.77% | 2.77% | 2.77% |
| `gemini-3.5-flash-lite` | 23.64% (13/55) | 23.64% (13/55) | **45.45% (25/55)** | 71.54% | 70.77% | **83.85%** | 5.32% | 4.80% | **4.26%** |

## Paired clip-level significance vs. No doc (exact McNemar test on TSR pass/fail)

| Model | General doc: fixed / broken | p | k15 doc: fixed / broken | p |
| :--- | :---: | :---: | :---: | :---: |
| `gpt-audio-1.5` | +3 / −3 | 1.00 | **+25 / −0** | **6.0e-08** |
| `gemini-3.5-flash` | +6 / −4 | 0.75 | **+30 / −0** | **1.9e-09** |
| `gpt-audio-mini` | +2 / −3 | 1.00 | **+25 / −0** | **6.0e-08** |
| `gemini-transcribe-1` | +0 / −0 | 1.00 | +0 / −0 | 1.00 |

## Distractor hallucination (k15 sibling distractors appearing in the transcript, out of 3,900)

| Model | No doc | General doc | k15 doc |
| :--- | :---: | :---: | :---: |
| `gpt-audio-1.5` | 2 | 2 | 3 |
| `gemini-3.5-flash` | 4 | 3 | 1 |
| `gpt-audio-mini` | 1 | 0 | 0 |
| `gemini-transcribe-1` | 2 | 2 | 2 |

No-doc and general-doc counts are the background rate (look-alike strings produced without ever seeing them). The k15 doc does not raise it.

## Key findings
1. **Project-specific context drives the gain; general CS knowledge doesn't.** The k15 doc lifts the Omni models by +45 to +55 TSR points with **zero clip regressions** (all p < 1e-7). The general doc changes nothing significant (p ≥ 0.75).
2. **No distractor copying.** With 15 look-alikes per entity in the doc, hallucinated distractors stay at the no-doc background rate (0–3 of 3,900).
3. **`gemini-transcribe-1` ignores text context entirely.** Its transcripts are byte-identical across no doc and k15 doc in **55/55** clips, despite the doc reaching the model (about +2,500 prompt tokens).

*Source runs:* `eval_results/helper_doc_eval/<model>__{no_doc,tier1_doc,k15_doc}/`. Phase 1 k15 results (`eval_results/phase1_k15`, v1 prompt) are superseded by this table.
