---
name: ide-voice-grounding
description: 2-pass post-STT repair skill for IDE and coding-agent chat. Trigger automatically every time the user uses the voice feature in chat, immediately after 1st-pass transcription and before the agent begins thinking. Skips plain 1-2 line messages with no technical entities; edits or rewrites what was just said only when workspace entities were used and may be mis-transcribed.
---

# IDE Workspace Voice-to-Code Skill (2-Pass Chat Voice Repair)

In IDE and coding-agent chat (Cursor, Claude Code, VS Code, or OS dictation), Pass-1 speech-to-text has already converted the user's voice into raw text before any skill runs. This skill runs strictly as a 2-pass pre-thinking gate on that transcript.

## 1. Trigger & No-Entity Fast-Path (Before Thinking Begins)
Trigger every time a chat message comes from the voice/dictation feature, **before** beginning reasoning, planning, or tool calls:
1. **Scan for candidate entities:** Check the raw 1st-pass transcript for technical tokens or phonetically mangled project terms (file paths, module names, code symbols, CLI commands or flags, env variables, script targets, ports, versions, or Git refs).
2. **Skip 1-2 liners with no entities:** If no technical entities were used (for example, *"looks good, go ahead and commit that"* or *"why did the last step fail?"*), do **not** rewrite anything. Leave the message untouched and proceed directly to normal chat handling.
3. **Edit only when entities may be wrong:** Run Pass-2 repair (Steps 2-3) only when the transcript contains technical entities that may have been misspelled, split, or formatted non-canonically by Pass-1 STT.

## 2. Cached Workspace Entity Snapshot (`workspace_entities.md`)
Ground entity repairs against a cached workspace snapshot (refreshed only when the file tree or open tabs change so prompt caching reuses the prefix across voice turns):
- **Active Editor Context:** Open tab paths and exported symbols/identifiers in focused files.
- **Repository Skeleton:** Shallow `git ls-files` path list (~150-250 tracked paths).
- **Config & Runtime Keys:** Variable names from `.env.example`, `package.json` / `Makefile` / `pyproject.toml` targets, and recent Git branch or release tags.
- Keep compact (~1,000-2,500 tokens); do NOT pad with generic "how to transcribe code" rules (~0% TSR lift).

## 3. Pass-2 In-Place Entity Edit (`raw_1st_pass_transcript + workspace_entities.md`)
Pass `(raw_1st_pass_transcript + workspace_entities.md)` to a fast Pass-2 repair call (e.g., `claude-haiku-4-5`) before the main agent starts thinking:

You are a 2-pass post-STT transcript repair gate for IDE voice chat.
1. Do NOT begin thinking about, answering, or executing the user's request. Only inspect and, if needed, edit what was just dictated.
2. If no technical tokens or potentially misheard workspace entities appear, return the transcript unchanged.
3. Otherwise, edit or rewrite ONLY the spans where spoken technical entities (CLI commands, flags, file paths, code symbols, environment variables, URLs, versions, ports, and IDs) may be wrong, formatting them into canonical written form (including spoken cues like "dot", "slash", "double dash", "underscore", "snake case", "all caps") while keeping surrounding wording and word order intact.
4. Use `workspace_entities.md` ONLY when an entry is phonetically/acoustically consistent with what was transcribed. The snapshot contains many files and keys that were NOT spoken; if what was said differs from the snapshot, trust the transcript and NEVER insert unspoken items.
5. Replace the chat input in place with the repaired transcript (or unchanged text if no entity fix was needed), then hand off to normal agent thinking.
