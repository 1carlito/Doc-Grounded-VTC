# CedarPost Contact Routing Reference

Static workspace reference for the contact-routing queue used by CedarPost support operations. This document is maintained with the routing fixtures that seed the mailing-update sandbox, verification prompts, and confirmation-message templates. Entries below are non-production examples used for agent desktop previews, IVR routing tests, and address-normalization regression checks.

## Repository Layout

```text
contact-routing/
├── README.md
├── fixtures/
│   ├── mailing-update-cases.md
│   ├── address-normalization.csv
│   ├── confirmation-email-samples.csv
│   └── verification-phone-samples.csv
├── prompts/
│   ├── mailing-update.yaml
│   ├── identity-spelling.yaml
│   └── confirmation-delivery.yaml
├── scripts/
│   ├── validate-fixtures.ts
│   └── render-agent-preview.ts
└── docs/
    ├── routing-queues.md
    └── compliance-notes.md
```

## Mailing Update Queue

The `mailing_update` scenario covers customer requests to change a postal mailing destination, confirm a callback number, and send a confirmation notice. The queue is routed through the `contact_routing` workflow and uses the following static fixture groups:

| Fixture group | Purpose | Source file |
|---|---|---|
| identity spelling | customer-name spelling variants for transcription checks | `fixtures/mailing-update-cases.md` |
| postal address | normalized mailing destinations | `fixtures/address-normalization.csv` |
| confirmation email | outbound confirmation recipients | `fixtures/confirmation-email-samples.csv` |
| verification phone | callback and verification numbers | `fixtures/verification-phone-samples.csv` |

## Identity Spelling Fixtures

The following spelled-name sequences are used to test letter-by-letter capture in the agent desktop. They intentionally include repeated vowels, adjacent consonants, and similar cadence patterns.

| Case ID | Spelled sequence | Notes |
|---|---|---|
| IS-201 | M A R I N E L L A | long-form surname fixture |
| IS-202 | C A L D E R O N | common routing sample |
| IS-203 | T E R A V I N E | vowel alternation sample |
| IS-204 | V E D A C A D E | mailing-update identity fixture |
| IS-205 | L A R K S P U R | address-linked spelling sample |
| IS-206 | N O V A C A R E | healthcare-style name sample |
| IS-207 | B E L L A M Y | double-letter sample |
| IS-208 | R O S E M A R Y | common given-name sample |
| IS-209 | D A V E N P O R T | longer surname sample |
| IS-210 | C E D A R P O S T | organization-name sample |
| IS-211 | A V E R I L L | repeated-letter ending sample |
| IS-212 | S O L A N D E R | botanical surname sample |
| IS-213 | P E N D E R G A S T | extended consonant cluster sample |
| IS-214 | K I N S L E Y | short surname sample |
| IS-215 | O R T E G A | common surname sample |
| IS-216 | H A R B O R V I E W | compound-name sample |

## Postal Address Fixtures

Address fixtures are formatted as single-line mailing destinations after normalization. Unit identifiers, city names, and ZIP codes are retained exactly as displayed for regression comparison.

| Address ID | Postal address | Region bucket |
|---|---|---|
| PA-301 | 1180 Cedar Glen Avenue, Unit B4, Tampa, FL 33602 | Tampa central |
| PA-302 | 3103 Larkspur Road, Unit T7, Tampa, FL 33602 | Tampa central |
| PA-303 | 3108 Larkspur Road, Unit T8, Tampa, FL 33602 | Tampa central |
| PA-304 | 4021 Harbor Pine Drive, Apt 12C, Tampa, FL 33607 | Tampa west |
| PA-305 | 77 Bayshore Landing, Suite 5, Tampa, FL 33606 | Tampa bayfront |
| PA-306 | 9012 Palm Vista Lane, Unit 3A, Tampa, FL 33609 | Tampa west |
| PA-307 | 1440 Orange Blossom Trail, Apt 2D, Tampa, FL 33604 | Tampa north |
| PA-308 | 620 Magnolia Crest Court, Unit H2, Tampa, FL 33603 | Tampa north |
| PA-309 | 2550 Willow Bend Road, Unit T9, Tampa, FL 33602 | Tampa central |
| PA-310 | 3103 Larkspur Court, Unit T7, Tampa, FL 33602 | street-name trap |
| PA-311 | 3103 Larkspur Road, Unit P7, Tampa, FL 33602 | unit trap |
| PA-312 | 3103 Larkspur Road, Unit T17, Tampa, FL 33602 | unit-length trap |
| PA-313 | 3103 Larkspur Road, Apt T7, Tampa, FL 33602 | designator trap |
| PA-314 | 3103 Larkspur Road, Unit T7, Temple Terrace, FL 33617 | city trap |
| PA-315 | 3103 Larkspur Road, Unit T7, Tampa, FL 33603 | ZIP trap |
| PA-316 | 3105 Larkspur Road, Unit T7, Tampa, FL 33602 | house-number trap |

## Confirmation Email Fixtures

Email fixtures use reserved example domains and are safe for local rendering. Hyphenated local parts and similar domain stems are included to exercise confirmation capture.

| Email ID | Confirmation email | Template family |
|---|---|---|
| CE-401 | mara-linden@cedarpost.example.org | standard |
| CE-402 | zev-cairn@cedarpost.example.org | standard |
| CE-403 | zev-cairns@cedarpost.example.org | local-part plural trap |
| CE-404 | zev.cairn@cedarpost.example.org | punctuation trap |
| CE-405 | zev-cairn@cedarposts.example.org | domain plural trap |
| CE-406 | zev-cairn@cedarpost.example.com | TLD trap |
| CE-407 | zed-cairn@cedarpost.example.org | phonetic local trap |
| CE-408 | zev-kairn@cedarpost.example.org | consonant trap |
| CE-409 | zev-cairn@cedar-mail.example.org | domain stem trap |
| CE-410 | nova-reed@cedarpost.example.org | standard |
| CE-411 | lark-spur@cedarpost.example.org | address-linked sample |
| CE-412 | tessa-vail@cedarpost.example.org | standard |
| CE-413 | orion-bell@cedarpost.example.org | standard |
| CE-414 | harbor-view@cedarpost.example.org | compound sample |
| CE-415 | cedar-care@cedarpost.example.org | organization sample |
| CE-416 | vera-cade@cedarpost.example.org | spelling-linked sample |

## Verification Phone Fixtures

Phone fixtures are stored in North American hyphenated format. The set includes adjacent line numbers and area-code variants for verification routing tests.

| Phone ID | Verification phone | Routing note |
|---|---|---|
| VP-501 | 480-555-0118 | Arizona sample |
| VP-502 | 480-555-0119 | adjacent sample |
| VP-503 | 480-555-0120 | mailing-update verification fixture |
| VP-504 | 480-555-0121 | adjacent sample |
| VP-505 | 480-555-0122 | adjacent sample |
| VP-506 | 480-555-1020 | digit-order trap |
| VP-507 | 408-555-0120 | area-code trap |
| VP-508 | 813-555-0120 | Tampa area sample |
| VP-509 | 727-555-0120 | regional sample |
| VP-510 | 602-555-0120 | Arizona alternate |
| VP-511 | 480-555-0102 | transposition trap |
| VP-512 | 480-555-0210 | transposition trap |
| VP-513 | 480-555-1120 | prefix trap |
| VP-514 | 480-556-0120 | exchange trap |
| VP-515 | 481-555-0120 | area-code adjacent trap |
| VP-516 | 480-555-0129 | line-number trap |

## Agent Desktop Field Mapping

The mailing-update panel renders four primary fields from the fixture payload. The field names are stable because downstream QA snapshots compare the rendered labels and values.

```yaml
scenario: mailing_update
workflow: contact_routing
fields:
  customer_name_spelling:
    source: identity_spelling.spelled_sequence
    validation: uppercase_letter_sequence
  mailing_address:
    source: postal_address.normalized_single_line
    validation: us_postal_single_line
  confirmation_email:
    source: confirmation_email.address
    validation: reserved_domain_email
  verification_phone:
    source: verification_phone.nanp_hyphenated
    validation: nanp_hyphenated
```

## Normalization Notes

Postal addresses are compared after whitespace compaction only; punctuation, unit designators, city names, state abbreviations, and ZIP codes remain significant. Email addresses are compared case-insensitively by the renderer but are stored in lowercase in fixtures. Phone numbers are compared as displayed, including hyphens. Spelled sequences are compared as tokenized uppercase letters separated by single spaces.

## Local Validation

The fixture validator checks that each row has a stable case identifier, a display value, and a routing note. It also verifies that reserved domains remain under `example.org` or `example.com` and that phone numbers use the `555` exchange for non-production safety.

```bash
pnpm tsx scripts/validate-fixtures.ts --scenario mailing_update
pnpm tsx scripts/render-agent-preview.ts --scenario mailing_update --fixture-set default
```

## Change Control

Fixture changes are reviewed with the contact-routing QA owner. Updates that alter spelling cadence, address ambiguity, email punctuation, or phone-number adjacency require snapshot refreshes for the mailing-update panel and the confirmation-delivery preview.
