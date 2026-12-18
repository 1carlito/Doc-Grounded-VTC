# Contact Routing Mailing Update Reference

Repository area: `ops/contact-routing/mailing-update/`  
Service owner: Customer Operations Platform  
Last reviewed: 2026-01-18

This document is a static reference for the contact-routing workspace used by agents and automated jobs that process mailing-address updates, confirmation emails, and verification callbacks. The examples below are synthetic fixtures used in routing tests, QA seed data, and address-normalization regression checks. They are not production customer records.

## Workflow scope

The mailing-update workflow accepts a customer identity token, a normalized mailing address, a confirmation email destination, and a verification phone number. Routing decisions are based on the queue profile, jurisdiction, and whether the update requires manual review. The same fixture set is used by the IVR transcript parser, CRM adapter, and outbound confirmation service.

Primary queues:

| Queue key | Purpose | SLA |
|---|---|---:|
| `mailing_update.standard` | Routine address changes with verified identity | 4h |
| `mailing_update.review` | Address changes requiring manual review | 1d |
| `mailing_update.returned_mail` | Updates triggered by returned mail | 2d |
| `mailing_update.executive` | Escalated account-contact corrections | 2h |

## Customer-name spelling fixtures

The following spelled-name sequences are used by the speech parser and contact-routing matcher. Each sequence is stored as space-separated uppercase letters to match the canonical transcript normalization format.

| Fixture ID | Spelled sequence | Notes |
|---|---|---|
| `spell-ct-001` | A R D E N V A L E | common two-syllable surname fixture |
| `spell-ct-002` | M I R A B E L L | vowel-heavy parser fixture |
| `spell-ct-003` | C A L D E R R O W | doubled-consonant fixture |
| `spell-ct-004` | N O R T H W I C K | directional prefix fixture |
| `spell-ct-005` | E L I A S T O N E | compound given-name fixture |
| `spell-ct-006` | V A L E N C R O F T | long surname fixture |
| `spell-ct-007` | I L A N G R O V E | mailing-update regression fixture |
| `spell-ct-008` | B R I A R H O L T | botanical surname fixture |
| `spell-ct-009` | S O R E N F I E L D | Nordic-name fixture |
| `spell-ct-010` | T A M A R I N D E | final-vowel fixture |
| `spell-ct-011` | O R L A N D E R | liquid-consonant fixture |
| `spell-ct-012` | K E S T R E L L | doubled-final fixture |
| `spell-ct-013` | H A R B O R L I N | harbor-prefix fixture |
| `spell-ct-014` | P E N R O S E L L | rose-suffix fixture |
| `spell-ct-015` | D A V E N T R Y | place-name fixture |
| `spell-ct-016` | L U M E N B R O O K | compound noun fixture |

Parser notes:

- Spaces are significant in the stored fixture value.
- Hyphenated spoken names are represented in this table only after CRM canonicalization.
- The matcher treats repeated letters as separate tokens and does not collapse them.

## Mailing-address normalization fixtures

Address fixtures are maintained in the same format emitted by the address-normalization adapter: street line, secondary unit when present, city, state abbreviation, and ZIP code. These examples cover Portland-area routing plus nearby Oregon jurisdictions used in regression tests.

| Fixture ID | Mailing address | Route bucket |
|---|---|---|
| `addr-or-101` | 1186 Aldercrest Lane, Suite 4, Portland, OR 97209 | Portland central |
| `addr-or-102` | 4027 Marquam Loop, Unit 8, Portland, OR 97201 | Portland central |
| `addr-or-103` | 7750 Tabor Ridge Drive, Floor 6, Portland, OR 97215 | Portland east |
| `addr-or-104` | 2411 Harborwyn Way, Floor 13, Portland, OR 97205 | Portland central |
| `addr-or-105` | 9305 Fernhaven Court, Apt 2B, Portland, OR 97229 | Portland west |
| `addr-or-106` | 1642 Willamette Quay, Suite 210, Portland, OR 97204 | Portland central |
| `addr-or-107` | 5883 Laurelhurst Terrace, Floor 9, Portland, OR 97214 | Portland east |
| `addr-or-108` | 3198 Cedar Mill Road, Unit 12, Portland, OR 97210 | Portland west |
| `addr-or-109` | 7061 Hawthorne Mews, Apt 5C, Portland, OR 97206 | Portland east |
| `addr-or-110` | 4520 Overlook Bend, Floor 3, Portland, OR 97217 | Portland north |
| `addr-or-111` | 8274 Sellwood Landing, Suite 18, Portland, OR 97202 | Portland south |
| `addr-or-112` | 1906 Pearlwater Avenue, Unit 7, Portland, OR 97227 | Portland central |
| `addr-or-113` | 6149 Roseway Commons, Apt 11D, Portland, OR 97213 | Portland east |
| `addr-or-114` | 2735 Skyline Hollow, Floor 5, Portland, OR 97221 | Portland west |
| `addr-or-115` | 8460 Belmont Orchard, Suite 300, Portland, OR 97216 | Portland east |
| `addr-or-116` | 5012 Irvington Place, Unit 14, Portland, OR 97212 | Portland north |

Normalization rules:

- `Floor`, `Suite`, `Unit`, and `Apt` are preserved as title-case secondary designators.
- Oregon state values are stored as `OR` after validation.
- ZIP codes are five digits in this fixture set; ZIP+4 values are tested in a separate postal-validation suite.

## Confirmation-email fixtures

The confirmation service uses the following synthetic email destinations for template rendering, bounce handling, and routing-key tests. Domains under `example.com` are reserved for non-production use.

| Fixture ID | Email address | Template group |
|---|---|---|
| `email-qa-201` | arden-row@brightworks.example.com | standard confirmation |
| `email-qa-202` | mira-bell@brightworks.example.com | standard confirmation |
| `email-qa-203` | calder-row@brightworks.example.com | review confirmation |
| `email-qa-204` | north-wick@brightworks.example.com | standard confirmation |
| `email-qa-205` | elia-stone@brightworks.example.com | returned-mail confirmation |
| `email-qa-206` | valen-croft@brightworks.example.com | standard confirmation |
| `email-qa-207` | briar-holt@brightworks.example.com | review confirmation |
| `email-qa-208` | miro-vale@brightworks.example.com | standard confirmation |
| `email-qa-209` | soren-field@brightworks.example.com | standard confirmation |
| `email-qa-210` | tamar-inde@brightworks.example.com | returned-mail confirmation |
| `email-qa-211` | orla-nder@brightworks.example.com | standard confirmation |
| `email-qa-212` | kest-rell@brightworks.example.com | review confirmation |
| `email-qa-213` | harbor-lin@brightworks.example.com | standard confirmation |
| `email-qa-214` | penrose-ll@brightworks.example.com | standard confirmation |
| `email-qa-215` | daven-try@brightworks.example.com | executive confirmation |
| `email-qa-216` | lumen-brook@brightworks.example.com | standard confirmation |

Email handling notes:

- Confirmation messages are generated only after the address update is accepted by the CRM adapter.
- The local part is treated as case-insensitive by the mailer, but fixtures are stored lowercase.
- Bounce simulation is controlled by template group and not by the mailbox string.

## Verification-phone fixtures

Phone fixtures are formatted as North American ten-digit numbers with hyphens. The `971` area code is used for Portland-region synthetic verification callbacks.

| Fixture ID | Verification phone | Channel |
|---|---|---|
| `phone-or-301` | 971-555-0101 | SMS |
| `phone-or-302` | 971-555-0102 | voice |
| `phone-or-303` | 971-555-0103 | SMS |
| `phone-or-304` | 971-555-0104 | voice |
| `phone-or-305` | 971-555-0105 | SMS |
| `phone-or-306` | 971-555-0106 | voice |
| `phone-or-307` | 971-555-0107 | SMS |
| `phone-or-308` | 971-555-0108 | voice |
| `phone-or-309` | 971-555-0109 | SMS |
| `phone-or-310` | 971-555-0110 | voice |
| `phone-or-311` | 971-555-0111 | SMS |
| `phone-or-312` | 971-555-0112 | voice |
| `phone-or-313` | 971-555-0113 | SMS |
| `phone-or-314` | 971-555-0114 | voice |
| `phone-or-315` | 971-555-0115 | SMS |
| `phone-or-316` | 971-555-0116 | voice |

Verification behavior:

- SMS and voice channels share the same identity-verification token store.
- Callback attempts are capped by queue profile and account risk tier.
- Numbers in this table are reserved fixtures and are never dialed by production jobs.

## Routing payload shape

The contact-routing adapter stores mailing-update payloads with the following fields:

```json
{
  "workflow": "mailing_update",
  "customerNameSpelling": "A R D E N V A L E",
  "mailingAddress": "1186 Aldercrest Lane, Suite 4, Portland, OR 97209",
  "confirmationEmail": "arden-row@brightworks.example.com",
  "verificationPhone": "971-555-0101",
  "queueKey": "mailing_update.standard",
  "source": "ivr_transcript"
}
```

Field constraints:

| Field | Required | Description |
|---|---:|---|
| `workflow` | yes | Static value for this workspace |
| `customerNameSpelling` | yes | Space-separated uppercase spelling sequence |
| `mailingAddress` | yes | Normalized postal address string |
| `confirmationEmail` | yes | Synthetic or verified customer email destination |
| `verificationPhone` | yes | Hyphenated NANP phone number |
| `queueKey` | yes | Routing queue selected by policy |
| `source` | yes | Originating channel or adapter |

## Repository layout

```text
ops/contact-routing/mailing-update/
├── README.md
├── fixtures/
│   ├── customer_name_spellings.csv
│   ├── mailing_addresses_or.csv
│   ├── confirmation_emails.csv
│   └── verification_phones_971.csv
├── policies/
│   ├── queue-selection.yaml
│   ├── manual-review.yaml
│   └── returned-mail.yaml
├── schemas/
│   ├── mailing-update-payload.schema.json
│   └── confirmation-event.schema.json
└── tests/
    ├── address-normalization.spec.ts
    ├── confirmation-routing.spec.ts
    └── verification-phone.spec.ts
```

## Operational notes

- Fixture IDs are stable across parser, router, and CRM-adapter tests.
- Address fixtures are intentionally similar to exercise transcript disambiguation and postal normalization.
- Email and phone fixtures are grouped by workflow behavior rather than by customer identity.
- Any production export must exclude this fixture directory and its generated snapshots.
