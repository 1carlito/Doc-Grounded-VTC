---
title: Document-Grounded VoiceCodeBench Report
emoji: 🎙️
colorFrom: teal
colorTo: slate
sdk: static
app_file: index.html
pinned: true
license: apache-2.0
short_description: Repo context vs. CS priming for technical voice-to-text
---

# Document-Grounded Voice Transcription for Software Engineering

Static web report & interactive leaderboard (`sdk: static` on Hugging Face Spaces, GitHub Pages, or Vercel).

To refresh `data/report_data.js` after new evaluation runs finish (such as `eval_results/helper_doc_eval_gpu`):

```bash
python3 scripts/build_web_data.py
```
