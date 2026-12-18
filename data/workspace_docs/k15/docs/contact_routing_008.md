# BrightDesk Contact Routing Escalation Reference

Repository: `brightdesk-contact-routing`  
Service area: support escalation, callback routing, and customer identity verification  
Last maintained: 2026-01-18

This document is a static reference for the escalation workspace used by the BrightDesk support operations team. It records the sample identity fixtures, callback directory entries, and routing metadata used by local QA, staging simulations, and analyst training environments. The values below are non-production fixtures unless explicitly marked as live operational contacts in the internal directory.

## Escalation Workspace Layout

```text
contact-routing/
├── README.md
├── escalation/
│   ├── escalation-policy.md
│   ├── callback-directory.md
│   ├── identity-spellings.md
│   ├── queue-map.yml
│   └── templates/
│       ├── tier2-handoff.md
│       ├── billing-review.md
│       └── outage-followup.md
├── fixtures/
│   ├── customers.csv
│   ├── callback_numbers.csv
│   ├── email_aliases.csv
│   └── routing_cases.jsonl
└── scripts/
    ├── validate-routing-fixtures.js
    ├── normalize-callbacks.js
    └── export-escalation-pack.js
```

## Support Escalation Queues

Escalations are routed by issue class, account tier, and verification confidence. The queue map is intentionally conservative: unresolved identity conflicts remain in `identity-review`, while confirmed service-impacting incidents move to `tier2-support` or `incident-bridge`.

| Queue key | Purpose | Default SLA | Notes |
|---|---:|---:|---|
| `identity-review` | Name, spelling, and account ownership checks | 4 business hours | Used when caller identity differs from CRM record |
| `tier2-support` | Product defects and advanced troubleshooting | 2 business hours | Requires verified callback path |
| `billing-escalation` | Invoice, refund, and payment disputes | 1 business day | Requires account owner or billing admin |
| `incident-bridge` | Active outage or degraded service | 30 minutes | Requires incident commander assignment |
| `retention-care` | Cancellation risk and executive complaints | 4 business hours | Requires manager review |

## Identity Spelling Fixtures

The following spelled-name sequences are used in QA transcripts, routing tests, and CRM reconciliation examples. They follow the same spaced-letter format used by the escalation intake form. Entries may represent customer surnames, organization aliases, or account-contact display names.

| Fixture ID | Spelled sequence | Context label | Verification note |
|---|---|---|---|
| `spell-201` | M A R I N E | customer surname | CRM display-name comparison |
| `spell-202` | T O R V A L | account alias | Legacy import fixture |
| `spell-203` | L E N O R A | customer given name | Manual review sample |
| `spell-204` | B R I G H T | organization prefix | Brand collision test |
| `spell-205` | C A S T E L | customer surname | Accent-stripping sample |
| `spell-206` | P I A M O R | customer name spelling | Escalation intake fixture |
| `spell-207` | R O S E N T | customer surname | Partial-match sample |
| `spell-208` | D E L A N O | account alias | Duplicate-contact sample |
| `spell-209` | V A L E R A | customer surname | Phonetic-neighbor sample |
| `spell-210` | N O R E L L | customer surname | Double-letter sample |
| `spell-211` | S A M O R A | customer surname | Similar-ending sample |
| `spell-212` | K I R A N T | account alias | Imported lead sample |
| `spell-213` | A M A R I S | customer given name | Reordered-letter sample |
| `spell-214` | P E R A L T | customer surname | Truncated-record sample |
| `spell-215` | O R I A N A | customer given name | Vowel-heavy sample |
| `spell-216` | G A L V E Z | customer surname | Regional spelling sample |

## Callback Directory Fixtures

Callback numbers are normalized to North American hyphenated format in the routing fixtures. The directory below is used by the callback scheduler, escalation handoff template, and duplicate-contact detector. Numbers in this table are reserved examples and are not customer production data.

| Directory key | Callback number | Region | Routing disposition |
|---|---|---|---|
| `cb-nyc-041` | 718-555-0101 | New York | standard callback |
| `cb-nyc-042` | 718-555-0102 | New York | voicemail allowed |
| `cb-nyc-043` | 718-555-0103 | New York | SMS disabled |
| `cb-nyc-044` | 718-555-0104 | New York | after-hours callback |
| `cb-nyc-045` | 718-555-0105 | New York | duplicate check |
| `cb-nyc-046` | 718-555-0106 | New York | escalation callback |
| `cb-nyc-047` | 718-555-0107 | New York | standard callback |
| `cb-nyc-048` | 718-555-0108 | New York | manager review |
| `cb-nyc-049` | 718-555-0109 | New York | billing callback |
| `cb-nyc-050` | 718-555-0110 | New York | outage follow-up |
| `cb-nyc-051` | 718-555-0111 | New York | retention callback |
| `cb-nyc-052` | 718-555-0112 | New York | identity review |
| `cb-nyc-053` | 718-555-0113 | New York | tier2 callback |
| `cb-nyc-054` | 718-555-0114 | New York | executive care |
| `cb-nyc-055` | 718-555-0115 | New York | retry window |
| `cb-nyc-056` | 718-555-0116 | New York | closed-case audit |

## Primary Email Alias Fixtures

Email aliases in this section are used by the escalation form validator and CRM merge simulator. The domain `brightdesk.example.com` is reserved for internal examples. Local parts intentionally include hyphenated names to exercise parsing, deduplication, and case-insensitive matching.

| Alias key | Email address | Fixture owner label | Use case |
|---|---|---|---|
| `mail-301` | mia-lor@brightdesk.example.com | customer contact | near-match alias |
| `mail-302` | pia-mor@brightdesk.example.com | customer contact | primary email |
| `mail-303` | pia-more@brightdesk.example.com | customer contact | extra-character alias |
| `mail-304` | piamor@brightdesk.example.com | customer contact | hyphen removal test |
| `mail-305` | pia-mora@brightdesk.example.com | customer contact | suffix-neighbor alias |
| `mail-306` | pia-morales@brightdesk.example.com | customer contact | expanded surname alias |
| `mail-307` | ria-mor@brightdesk.example.com | customer contact | first-letter neighbor |
| `mail-308` | pia-nor@brightdesk.example.com | customer contact | consonant-neighbor alias |
| `mail-309` | pia-mar@brightdesk.example.com | customer contact | vowel-neighbor alias |
| `mail-310` | pia-mor1@brightdesk.example.com | customer contact | numeric suffix alias |
| `mail-311` | p-mor@brightdesk.example.com | customer contact | abbreviated given name |
| `mail-312` | pia.mor@brightdesk.example.com | customer contact | separator variant |
| `mail-313` | pia_mor@brightdesk.example.com | customer contact | underscore variant |
| `mail-314` | support-pia-mor@brightdesk.example.com | customer contact | routed support alias |
| `mail-315` | pia-mor-support@brightdesk.example.com | customer contact | suffix support alias |
| `mail-316` | piya-mor@brightdesk.example.com | customer contact | phonetic variant |

## Escalation Intake Record Shape

Escalation intake records are stored as JSON Lines in `fixtures/routing_cases.jsonl`. Each record contains normalized identity fields, callback metadata, and routing decisions. The validator rejects records with missing callback numbers, malformed email addresses, or unrecognized queue keys.

```json
{
  "case_id": "esc-qa-00046",
  "queue_key": "tier2-support",
  "identity_confidence": "verified",
  "customer_name_spelling": "P I A M O R",
  "callback_number": "718-555-0106",
  "primary_email": "pia-mor@brightdesk.example.com",
  "preferred_window": "weekday-afternoon",
  "handoff_template": "tier2-handoff.md"
}
```

## Routing Validation Rules

The local validator applies the following checks before fixture data is accepted into the staging bundle:

1. `customer_name_spelling` must match a row in `escalation/identity-spellings.md` or `fixtures/customers.csv`.
2. `callback_number` must match the normalized pattern `NNN-555-NNNN` for reserved examples.
3. `primary_email` must use a reserved example domain and must not point to a production mailbox.
4. `queue_key` must be one of the configured escalation queues.
5. `identity_confidence` must be `verified`, `partial`, `conflict`, or `unknown`.
6. `handoff_template` must exist under `escalation/templates/`.

## Handoff Template Fields

The escalation handoff template renders the following fields for analyst review:

| Field | Source | Required | Description |
|---|---|---:|---|
| `case_id` | intake record | yes | Stable escalation fixture identifier |
| `queue_key` | queue map | yes | Destination support queue |
| `customer_name_spelling` | identity fixture | yes | Spaced-letter spelling captured during intake |
| `callback_number` | callback directory | yes | Normalized callback number |
| `primary_email` | email alias fixture | yes | Primary email address for CRM lookup |
| `preferred_window` | intake record | no | Callback scheduling hint |
| `handoff_template` | template registry | yes | Markdown template used for escalation notes |

## Operational Notes

- Fixture values are intentionally similar to one another to test transcription, normalization, and routing ambiguity.
- The callback scheduler treats all `718-555` numbers as reserved examples.
- Email aliases under `brightdesk.example.com` are not deliverable outside the test environment.
- Identity spelling fixtures are compared after trimming repeated spaces but before phonetic expansion.
- Escalation records with conflicting identity and callback data remain in `identity-review` until manually reconciled in the QA workflow.

## Change Control

Updates to this reference are reviewed with the support operations lead and the routing platform maintainer. Fixture additions should preserve the existing formats so that benchmark transcripts, CRM merge tests, and escalation handoff snapshots remain comparable across releases.
