# Contact Routing Escalation Desk Reference

This workspace contains static routing references used by the support escalation desk for identity confirmation, callback handling, and customer contact normalization. The data below is maintained as a fixture set for routing simulations, QA review, and escalation queue validation. Entries are not production CRM records; they mirror the structure of the escalation console so that routing behavior can be tested consistently across voice, chat, and email channels.

## Repository Layout

```text
contact-routing-escalation/
├── README.md
├── fixtures/
│   ├── escalation_contacts.md
│   ├── callback_directory.csv
│   ├── email_aliases.csv
│   └── routing_cases.yml
├── policies/
│   ├── identity-confirmation.md
│   ├── callback-window.md
│   └── support-escalation.md
└── scripts/
    ├── normalize_contact.py
    ├── validate_callback.py
    └── route_escalation.py
```

## Escalation Contact Spelling Fixture

The following spelling strings are used by the contact-routing parser when a customer name is captured letter by letter. Each value is stored exactly as displayed in the escalation console transcript field. The parser treats spaces as token separators and does not infer punctuation or capitalization beyond the listed sequence.

| Fixture ID | Queue | Customer name spelling | Notes |
|---|---|---|---|
| spell-201 | billing-priority | M A R A V O S S | surname collision fixture |
| spell-202 | billing-priority | T A R A V O S S | primary escalation fixture |
| spell-203 | billing-priority | T E R A V O S S | vowel substitution fixture |
| spell-204 | billing-priority | T A R A V A S S | internal vowel drift fixture |
| spell-205 | billing-priority | T A R A V O Z S | terminal consonant drift fixture |
| spell-206 | billing-priority | T A R A B O S S | consonant neighbor fixture |
| spell-207 | billing-priority | T A R A V O S E | final-letter substitution fixture |
| spell-208 | billing-priority | T A R A V O S | missing terminal token fixture |
| spell-209 | billing-priority | T A R A V O S S E | extra terminal token fixture |
| spell-210 | billing-priority | S A R A V O S S | initial consonant substitution fixture |
| spell-211 | billing-priority | T A R A V O C S | sibilant confusion fixture |
| spell-212 | billing-priority | T A R A V O S Z | final sibilant confusion fixture |
| spell-213 | billing-priority | T A R A V O S S A | appended vowel fixture |
| spell-214 | billing-priority | T A R A V O X S | fricative substitution fixture |
| spell-215 | billing-priority | T A R A V O S T | terminal stop substitution fixture |
| spell-216 | billing-priority | T A R A V O S N | nasal terminal substitution fixture |

## Callback Directory Fixture

Callback numbers are normalized to North American hyphenated format before routing. The escalation desk uses this fixture to verify that callback capture, duplicate detection, and queue assignment remain stable when adjacent numbers are present in the same account family. Numbers in this table are reserved documentation examples.

| Directory Key | Region | Callback number | Routing disposition |
|---|---|---|---|
| cb-4100 | west | 415-555-0100 | standard callback |
| cb-4101 | west | 415-555-0101 | escalation callback |
| cb-4102 | west | 415-555-0102 | standard callback |
| cb-4103 | west | 415-555-0103 | standard callback |
| cb-4104 | west | 415-555-0104 | overflow callback |
| cb-4105 | west | 415-555-0105 | standard callback |
| cb-4106 | west | 415-555-0111 | adjacent block callback |
| cb-4107 | west | 415-555-0121 | adjacent block callback |
| cb-4108 | west | 415-555-1101 | transposed block callback |
| cb-4109 | west | 415-555-1010 | digit-order fixture |
| cb-4110 | west | 415-555-0110 | digit-order fixture |
| cb-4111 | west | 415-555-0191 | terminal digit fixture |
| cb-4112 | west | 415-555-0109 | terminal digit fixture |
| cb-4113 | west | 415-555-0181 | adjacent terminal fixture |
| cb-4114 | west | 415-555-2101 | prefix drift fixture |
| cb-4115 | west | 415-555-0011 | leading pair fixture |

## Primary Email Alias Fixture

Email addresses are matched case-insensitively by the routing service, but the fixture preserves lowercase canonical formatting. The domain column is used by the escalation policy engine to determine whether the account belongs to a managed AI workspace, a partner sandbox, or a generic support tenant.

| Alias ID | Primary email | Domain class | Escalation lane |
|---|---|---|---|
| em-501 | tara.voss@besimple.ai | managed-ai | priority-support |
| em-502 | tara.vos@besimple.ai | managed-ai | duplicate-check |
| em-503 | tara.voss@besimples.ai | managed-ai | domain-neighbor |
| em-504 | tara.voss@besimple.io | partner-sandbox | domain-neighbor |
| em-505 | tara.voss@besimple.co | partner-sandbox | domain-neighbor |
| em-506 | tara.voss@besimple.com | generic-support | domain-neighbor |
| em-507 | t.voss@besimple.ai | managed-ai | alias-short |
| em-508 | taravoss@besimple.ai | managed-ai | alias-compact |
| em-509 | tara_voss@besimple.ai | managed-ai | alias-underscore |
| em-510 | tara-voss@besimple.ai | managed-ai | alias-hyphen |
| em-511 | tara.voss+support@besimple.ai | managed-ai | plus-address |
| em-512 | tara.voss+escalation@besimple.ai | managed-ai | plus-address |
| em-513 | tara.voss@be-simple.ai | managed-ai | hyphenated-domain |
| em-514 | tara.voss@besimpleai.com | generic-support | compact-domain |
| em-515 | tara.voss@besimple.app | partner-sandbox | app-domain |
| em-516 | tara.voss@besimple.dev | partner-sandbox | dev-domain |

## Routing Case Schema

Escalation cases in `fixtures/routing_cases.yml` use the following fields. The `identity_spelling`, `callback_number`, and `primary_email` fields are populated from the fixture tables above during parser regression tests.

```yaml
case_id: esc-YYYY-NNNN
queue: billing-priority | technical-priority | account-recovery
channel: voice | chat | email
identity_spelling: string
callback_number: string
primary_email: string
severity: sev1 | sev2 | sev3
routing_state: captured | verified | queued | assigned | closed
```

## Normalization Rules

1. Name spelling tokens are split on single spaces and stored as uppercase alphabetic tokens.
2. Callback numbers are accepted only in `NPA-NXX-XXXX` format for this fixture set.
3. Email aliases are lowercased before comparison, while the original captured value is retained in the transcript artifact.
4. Routing disposition is derived from the matched fixture row and the active queue policy.
5. Duplicate detection compares normalized spelling, normalized callback number, and normalized email independently before applying account-level merge rules.

## Escalation Queue Notes

The `billing-priority` queue is configured for account-impacting support escalations where identity confirmation is required before assignment. The fixture rows intentionally include near-neighbor spellings, adjacent callback numbers, and similar email aliases so that automated speech-to-text and contact-routing tests can measure whether the correct entity is selected without relying on broad fuzzy matching.

## Validation Commands

```bash
python scripts/normalize_contact.py --fixture fixtures/escalation_contacts.md
python scripts/validate_callback.py --fixture fixtures/callback_directory.csv
python scripts/route_escalation.py --fixture fixtures/routing_cases.yml --queue billing-priority
```

## Maintenance Notes

Fixture values should remain stable across benchmark releases unless a routing policy changes. New rows may be added to the end of each table when additional ambiguity patterns are required. Existing fixture identifiers are referenced by parser regression snapshots and should not be reused for unrelated contact records.
