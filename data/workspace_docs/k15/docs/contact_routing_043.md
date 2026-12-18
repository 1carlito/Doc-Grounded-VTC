# Callback Routing Directory

Static reference for the contact-routing workspace used by intake coordinators, queue owners, and after-hours operators. This document is maintained as a local repository artifact for routing metadata, callback identity checks, and escalation directory entries. It is not a live CRM export; values are synchronized from the weekly routing registry and reviewed during queue ownership rotation.

## Scope

The callback routing layer maps inbound voicemail, webform, and transferred-contact records to the correct requesting organization, callback number, requester spelling token, and callback email. Entries in this file are used by routing tests, transcription QA fixtures, and manual reconciliation when a callback instruction contains multiple similar identifiers.

## Requesting organization directory

Organization names below are normalized display names used in routing notes and queue assignment records. Names are intentionally kept in title case to match the intake console.

| Queue code | Requesting organization or team | Primary routing lane | Notes |
|---|---|---|---|
| CR-201 | Meridian Legal Intake | legal-callbacks | Standard civil intake lane |
| CR-202 | Lumen Lease Intake | housing-callbacks | Lease review overflow |
| CR-203 | Lumen Legal Intake | legal-callbacks | General legal intake callback queue |
| CR-204 | Lumen Ledger Intake | finance-callbacks | Billing dispute intake |
| CR-205 | Lumen Labor Intake | employment-callbacks | Employment screening lane |
| CR-206 | Lumen Local Intake | municipal-callbacks | Local ordinance questions |
| CR-207 | Lumen Legacy Intake | estate-callbacks | Estate and probate intake |
| CR-208 | Lumen Liability Intake | claims-callbacks | Liability claim triage |
| CR-209 | Lumen Licensing Intake | compliance-callbacks | Licensing and permit matters |
| CR-210 | Lumen Litigation Intake | litigation-callbacks | Active litigation routing |
| CR-211 | Lumen Landlord Intake | housing-callbacks | Landlord-side housing matters |
| CR-212 | Lumen Loan Intake | finance-callbacks | Loan servicing questions |
| CR-213 | Lumen Loss Intake | insurance-callbacks | Loss notice callbacks |
| CR-214 | Lumen Liaison Intake | partner-callbacks | Partner liaison queue |
| CR-215 | Lumen Language Intake | interpreter-callbacks | Interpreter coordination |
| CR-216 | Lumen Logistics Intake | operations-callbacks | Courier and document logistics |

## Callback number registry

Callback numbers are stored in hyphenated North American format. The routing service treats these as literal strings for matching and does not normalize punctuation during fixture comparison.

| Registry ID | Callback number | Region hint | Assignment |
|---|---|---|---|
| PHX-140 | 623-555-0104 | Phoenix metro | intake overflow |
| PHX-141 | 623-555-0141 | Phoenix metro | legal intake callback |
| PHX-142 | 623-555-0114 | Phoenix metro | housing callback |
| PHX-143 | 623-555-0411 | Phoenix metro | compliance callback |
| PHX-144 | 623-555-0144 | Phoenix metro | litigation callback |
| PHX-145 | 623-555-0140 | Phoenix metro | document callback |
| PHX-146 | 623-555-0142 | Phoenix metro | partner callback |
| PHX-147 | 623-555-0143 | Phoenix metro | interpreter callback |
| PHX-148 | 623-555-0145 | Phoenix metro | finance callback |
| PHX-149 | 623-555-0146 | Phoenix metro | claims callback |
| PHX-150 | 623-555-0147 | Phoenix metro | estate callback |
| PHX-151 | 623-555-0148 | Phoenix metro | municipal callback |
| PHX-152 | 623-555-0149 | Phoenix metro | operations callback |
| PHX-153 | 623-555-1041 | Phoenix metro | supervisor callback |
| PHX-154 | 623-555-1141 | Phoenix metro | quality review callback |
| PHX-155 | 623-555-1410 | Phoenix metro | after-hours callback |

## Requester spelling token list

Spelled requester-name tokens are represented as uppercase letters separated by single spaces. These tokens are used in benchmark fixtures where the caller spells a name or account label. The token column is compared exactly.

| Token ID | Spelled sequence | Routing note |
|---|---|---|
| SP-301 | R E V A W A R D | requester spelling token |
| SP-302 | R E V A W O R D | common vowel substitution |
| SP-303 | R E V A R D | shortened spelling token |
| SP-304 | R E V A W A R T | terminal consonant variant |
| SP-305 | R E V A W E R D | medial vowel variant |
| SP-306 | R E V A W A R N | terminal nasal variant |
| SP-307 | R E V A W A R K | terminal stop variant |
| SP-308 | R E V A W A R L | terminal liquid variant |
| SP-309 | R E V A W A R M | terminal bilabial variant |
| SP-310 | R E V A W A R S | terminal sibilant variant |
| SP-311 | R E V A W A R B | terminal voiced stop variant |
| SP-312 | R E V A W A R P | terminal unvoiced stop variant |
| SP-313 | R E V A W A R G | terminal velar variant |
| SP-314 | R E V A W A R F | terminal fricative variant |
| SP-315 | R E V A W A R V | terminal voiced fricative variant |
| SP-316 | R E V A W A R Z | terminal zed variant |

## Callback email aliases

Email addresses in this section are fixture-safe addresses under reserved example domains. They are used for callback confirmation, routing ownership, and transcript reconciliation. Local parts preserve punctuation because the matcher treats hyphens and periods as significant.

| Alias ID | Callback email | Owner lane | Status |
|---|---|---|---|
| EM-401 | tess-arden@cleverwaydesk.example.com | legal-callbacks | active |
| EM-402 | tess-arden@cleverwaydesk.example.net | legal-callbacks | inactive mirror |
| EM-403 | tess.arden@cleverwaydesk.example.com | legal-callbacks | punctuation variant |
| EM-404 | tessa-arden@cleverwaydesk.example.com | legal-callbacks | given-name variant |
| EM-405 | tess-arden@cleverwaydesk.example.org | legal-callbacks | domain variant |
| EM-406 | tess-arden@cleverwaysdesk.example.com | legal-callbacks | host spelling variant |
| EM-407 | tess-arden@cleverway-desk.example.com | legal-callbacks | host hyphen variant |
| EM-408 | tess-arden@cleverwaydesk.example.co | legal-callbacks | suffix variant |
| EM-409 | tess-arden@cleverwaydesk.example.io | legal-callbacks | suffix variant |
| EM-410 | tess-arden@cleverwaydesk.example.dev | legal-callbacks | suffix variant |
| EM-411 | tess-arden@cleverwaydesk.example.app | legal-callbacks | suffix variant |
| EM-412 | tess-arden@cleverwaydesk.example.test | legal-callbacks | test-domain variant |
| EM-413 | tess-arden@cleverwaydesk.example.invalid | legal-callbacks | invalid-domain fixture |
| EM-414 | tess-arden@cleverwaydesk.example.local | legal-callbacks | local fixture |
| EM-415 | tess-arden@cleverwaydesk.example.mail | legal-callbacks | mail fixture |
| EM-416 | tess-arden@cleverwaydesk.example.support | legal-callbacks | support fixture |

## Matching behavior

The callback router performs four independent comparisons before assigning a callback instruction to a lane:

1. Organization display name comparison against the requesting organization directory.
2. Literal callback number comparison against the callback number registry.
3. Exact spelled-sequence comparison against the requester spelling token list.
4. Exact email-address comparison against the callback email alias table.

A record may match one, several, or all fields. The routing lane is considered high confidence when the organization and at least one direct callback identifier match the same lane. Spelled-sequence matches are treated as supporting evidence rather than a standalone routing key.

## Repository layout

```text
contact-routing/
  README.md
  docs/
    callback-routing-directory.md
    queue-ownership.md
    transcript-fixture-notes.md
  fixtures/
    callback_instructions/
      contact_routing_041.json
      contact_routing_042.json
      contact_routing_043.json
      contact_routing_044.json
  scripts/
    validate-routing-fixtures.ts
    export-callback-directory.ts
```

## Data hygiene notes

- Organization names are display labels, not legal entity names.
- Phone numbers remain in the registry even when temporarily unassigned, so historical fixtures continue to resolve.
- Spelled sequences are not converted to lowercase or compacted strings.
- Email aliases under example domains are non-deliverable and safe for test artifacts.
- Similar-looking entries are retained to exercise transcription and routing disambiguation behavior.

## Change control

Directory updates are reviewed with the queue ownership rotation. Fixture additions should preserve literal formatting for phone numbers, spelled sequences, and email addresses. Deprecated entries remain visible for at least two release cycles when they appear in benchmark fixtures or historical callback records.
