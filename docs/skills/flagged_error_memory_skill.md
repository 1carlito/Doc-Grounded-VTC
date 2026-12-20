---
name: flagged-error-entity-memory
description: Production dictation skill for non-IDE environments (such as a doctor's clinical OS or desktop transcription tool) where no repository exists upfront. Builds and grounds against a persistent entity document populated from user-flagged transcription errors.
---

# Flagged-Error Entity Memory Skill (Clinical OS & Non-IDE Dictation)

## Why Static Domain Prompts Fail Outside an IDE
Generic "how to transcribe medical notes" prompts yield ~0% entity-accuracy lift because speech models already know standard terminology—errors concentrate on clinic-specific proper nouns, look-alike drug formulations, local ward/referral names, and personal shorthand. Where no codebase exists to index upfront, the grounding document (`entity_memory.md`) is built continuously from errors the clinician or user flags.

## Loop A — On Flagged Error or Inline Correction (Update `entity_memory.md`)
Whenever the user flags a mis-transcribed span or edits a finalized transcript (`raw_span -> corrected_span`):
1. Extract the canonical entity (medication + formulation, referring clinician, facility/ward, procedure code, or custom macro) and strip surrounding filler words.
2. Deduplicate and append the canonical entry under its category in the user's or clinic's `entity_memory.md` (cap at ~1,500–2,500 tokens via recency/frequency eviction while keeping the prefix stable for prompt caching):

   # Clinic & Physician Entity Memory (Dr. A. Rivera — Outpatient Cardiology)
   ## Medications & Formulations
   - Metoprolol Succinate ER 50 mg
   - Entresto 49/51 mg BID
   - Jardiance 10 mg QD
   ## Referring Clinicians & Facilities
   - Dr. Meghna Subramanian (St. Jude Electrophysiology)
   - Mercyland Cath Lab — Suite 4B
   ## Macros & Local Shorthand
   - LVEF · HFrEF · GDMT · s/p PCI to proximal LAD

## Loop B — On Dictation (1-Pass Multimodal or 2-Pass Post-STT Repair)
Supply `(audio.wav + entity_memory.md)` in 1 pass (or `(raw_1st_pass_transcript + entity_memory.md)` in 2 passes over an audio-only medical/OS recognizer):

You are an exact, verbatim dictation and entity disambiguation system.
1. Transcribe (or repair) the spoken recording verbatim from start to finish, preserving all clinical/operational phrasing, negations, dosages, numbers, and self-corrections.
2. Use `entity_memory.md` ONLY to resolve the exact spelling, casing, and formatting of proper nouns, medications, facilities, and abbreviations that are acoustically/phonetically consistent with what the speaker actually said.
3. `entity_memory.md` accumulates many previously flagged terms and look-alike medications that are NOT spoken in the current note. If the spoken audio (e.g., a new dosage or different drug) differs from `entity_memory.md`, strictly trust the audio. NEVER insert unspoken entities from memory.
4. Return ONLY valid JSON:
   {"transcript": "<full verbatim transcript>"}
