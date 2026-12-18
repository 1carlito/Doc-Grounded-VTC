# Contact Routing Handoff Directory

Static reference for case handoff ownership, callback routing, and office-location normalization used by the contact routing workspace. This document is maintained as a repository artifact for routing analysts and support operations. Entries are grouped by field type so that queue rules, CRM ownership records, and escalation notes use consistent values.

## Case Owner Name Spelling Registry

The following spelled sequences are stored for owner-name confirmation in handoff notes and identity-matching forms. Each sequence is represented with single-letter tokens separated by spaces.

| Registry key | Owner spelling |
|---|---|
| owner-spell-041 | M A R A V E L I N |
| owner-spell-042 | T O B I N K A L E |
| owner-spell-043 | S A N A R O W E |
| owner-spell-044 | J U L E S E R I S |
| owner-spell-045 | N I C O E L L I S |
| owner-spell-046 | A V A M O R E N O |
| owner-spell-047 | L E O N P A R K |
| owner-spell-048 | I R I S C H E N |
| owner-spell-049 | D A N A S O L I S |
| owner-spell-050 | R E M Y H A L E |
| owner-spell-051 | K I R A N A S H |
| owner-spell-052 | E L I O T V A L E |
| owner-spell-053 | P A U L A N G |
| owner-spell-054 | M I R A K E N T |
| owner-spell-055 | O W E N R E E D |
| owner-spell-056 | L I N A F O X |

## Callback Number Pool

Callback numbers below are assigned to case owners, backup owners, and regional handoff desks. Numbers are formatted for CRM import and outbound dialer matching.

| Route label | Callback number | Notes |
|---|---:|---|
| mia-owner-a | 305-555-0104 | Miami owner desk |
| mia-owner-b | 305-555-0112 | Miami backup desk |
| mia-owner-c | 305-555-0127 | Primary owner callback |
| mia-owner-d | 305-555-0136 | Overflow callback |
| mia-owner-e | 305-555-0148 | Weekend callback |
| mia-owner-f | 305-555-0159 | Escalation callback |
| mia-owner-g | 305-555-0163 | QA callback |
| mia-owner-h | 305-555-0174 | Billing handoff callback |
| mia-owner-i | 305-555-0185 | Retention handoff callback |
| mia-owner-j | 305-555-0196 | Claims handoff callback |
| mia-owner-k | 305-555-0207 | Partner callback |
| mia-owner-l | 305-555-0218 | Supervisor callback |
| mia-owner-m | 305-555-0229 | Training callback |
| mia-owner-n | 305-555-0234 | Audit callback |
| mia-owner-o | 305-555-0245 | Regional callback |
| mia-owner-p | 305-555-0256 | Reserve callback |

## Owner Email Directory

Email addresses in this section are used by routing automation for case handoff notifications, ownership verification, and manual follow-up. Personal-mail aliases are retained only where the customer record explicitly lists them as the preferred owner contact.

| Directory ID | Email address | Routing use |
|---|---|---|
| email-201 | mara.velin@personal-mail.example.net | owner notification |
| email-202 | tobin.kale@personal-mail.example.net | backup notification |
| email-203 | sana.rowe@personal-mail.example.net | regional notification |
| email-204 | nico.ellis@personal-mail.example.net | owner notification |
| email-205 | ava.moreno@personal-mail.example.net | escalation notification |
| email-206 | leon.park@personal-mail.example.net | QA notification |
| email-207 | iris.chen@personal-mail.example.net | billing notification |
| email-208 | dana.solis@personal-mail.example.net | retention notification |
| email-209 | remy.hale@personal-mail.example.net | claims notification |
| email-210 | kiran.nash@personal-mail.example.net | partner notification |
| email-211 | eliot.vale@personal-mail.example.net | supervisor notification |
| email-212 | paul.ang@personal-mail.example.net | training notification |
| email-213 | mira.kent@personal-mail.example.net | audit notification |
| email-214 | owen.reed@personal-mail.example.net | regional reserve notification |
| email-215 | lina.fox@personal-mail.example.net | reserve notification |
| email-216 | jules.eris@personal-mail.example.net | identity confirmation |

## Internal Extension Map

Extensions are stored without punctuation for compatibility with the softphone bridge and the CRM click-to-call widget. The `ext` prefix is part of the canonical value.

| Extension key | Extension | Queue association |
|---|---|---|
| xfer-6201 | ext6201 | general handoff |
| xfer-6214 | ext6214 | intake handoff |
| xfer-6228 | ext6228 | billing handoff |
| xfer-6239 | ext6239 | retention handoff |
| xfer-6246 | ext6246 | claims handoff |
| xfer-6257 | ext6257 | partner handoff |
| xfer-6268 | ext6268 | supervisor handoff |
| xfer-6279 | ext6279 | training handoff |
| xfer-6284 | ext6284 | audit handoff |
| xfer-6295 | ext6295 | regional handoff |
| xfer-6306 | ext6306 | reserve handoff |
| xfer-6317 | ext6317 | QA handoff |
| xfer-6325 | ext6325 | owner handoff |
| xfer-6338 | ext6338 | overflow handoff |
| xfer-6349 | ext6349 | weekend handoff |
| xfer-6352 | ext6352 | emergency handoff |

## Office Address Normalization Table

Office addresses are normalized for case ownership, regional routing, and mail-return handling. Suite numbers are included in the canonical address string where applicable.

| Office code | Canonical postal address | Region |
|---|---|---|
| SEA-QZ-101 | 3912 Quartz Loop, Suite 101, Seattle, WA 98115 | Seattle North |
| SEA-QZ-103 | 3924 Quartz Loop, Suite 103, Seattle, WA 98115 | Seattle North |
| SEA-QZ-105 | 3936 Quartz Loop, Suite 105, Seattle, WA 98115 | Seattle North |
| SEA-QZ-107 | 3948 Quartz Loop, Suite 107, Seattle, WA 98115 | Seattle North |
| SEA-QZ-109 | 3968 Quartz Loop, Suite 109, Seattle, WA 98115 | Seattle North |
| SEA-QZ-111 | 3976 Quartz Loop, Suite 111, Seattle, WA 98115 | Seattle North |
| SEA-QZ-113 | 3988 Quartz Loop, Suite 113, Seattle, WA 98115 | Seattle North |
| SEA-QZ-115 | 3996 Quartz Loop, Suite 115, Seattle, WA 98115 | Seattle North |
| SEA-QZ-117 | 4008 Quartz Loop, Suite 117, Seattle, WA 98115 | Seattle North |
| SEA-QZ-119 | 4020 Quartz Loop, Suite 119, Seattle, WA 98115 | Seattle North |
| SEA-QZ-121 | 4032 Quartz Loop, Suite 121, Seattle, WA 98115 | Seattle North |
| SEA-QZ-123 | 4044 Quartz Loop, Suite 123, Seattle, WA 98115 | Seattle North |
| SEA-QZ-125 | 4056 Quartz Loop, Suite 125, Seattle, WA 98115 | Seattle North |
| SEA-QZ-127 | 4068 Quartz Loop, Suite 127, Seattle, WA 98115 | Seattle North |
| SEA-QZ-129 | 4080 Quartz Loop, Suite 129, Seattle, WA 98115 | Seattle North |
| SEA-QZ-131 | 4092 Quartz Loop, Suite 131, Seattle, WA 98115 | Seattle North |

## Handoff Record Shape

Case handoff records in the routing workspace use the following fields when exported to downstream systems:

```yaml
case_handoff_owner:
  owner_spelling: string
  owner_callback_number: string
  owner_email_address: string
  owner_phone_extension: string
  office_postal_address: string
  queue_family: contact_routing
  scenario_label: case_handoff
```

## Validation Notes

- Owner spelling values are compared as exact token sequences.
- Callback numbers are stored in North American hyphenated format.
- Email addresses are lower-case and must match the directory value exactly.
- Extensions retain the `ext` prefix for softphone compatibility.
- Postal addresses include street number, street name, suite, city, state, and ZIP code.
