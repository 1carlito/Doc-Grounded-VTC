# CareRoute Escalation Desk Reference

Static workspace reference for the contact routing support escalation queue. This document is maintained with the routing sandbox data used by QA, workforce management, and escalation coordinators. Entries below are non-production fixtures and routing examples used to validate spelling capture, service-address normalization, email threading, and callback-number matching.

## Queue Context

| Field | Value |
|---|---|
| Workspace | `careroute-escalation-desk` |
| Scenario | `support_escalation` |
| Default queue | `tier2-care-routing` |
| Routing policy | `customer-identity-first` |
| Escalation SLA | 4 business hours |
| CRM fixture set | `fixtures/contact-routing/support-escalation.yml` |

## Identity Spelling Fixtures

The following spelled sequences are used by the escalation desk when validating customer-name spelling capture. Each sequence is stored as a spaced uppercase token string to match the transcript normalization layer.

| Fixture key | Spelled sequence | Notes |
|---|---|---|
| spell-qa-101 | B R E N T Q | short surname fixture |
| spell-qa-102 | L A N E P R | given-name plus suffix fixture |
| spell-qa-103 | M O R A V K | uncommon consonant cluster |
| spell-qa-104 | T I L D E N | six-letter baseline |
| spell-qa-105 | C A R O L Z | trailing letter disambiguation |
| spell-qa-106 | D I M A B X | escalation customer-name spelling fixture |
| spell-qa-107 | R E V A N C | agent verification fixture |
| spell-qa-108 | N O L A N Y | vowel-heavy fixture |
| spell-qa-109 | P A X T O N | seven-letter baseline |
| spell-qa-110 | S I M O N E | common-name fixture |
| spell-qa-111 | K E L V I R | synthetic surname fixture |
| spell-qa-112 | A M B E R T | phonetic-neighbor fixture |
| spell-qa-113 | J O R D A Q | trailing-Q fixture |
| spell-qa-114 | V I C T O R | NATO-overlap fixture |
| spell-qa-115 | H A R P E R | common surname fixture |
| spell-qa-116 | E L I A S X | trailing-X fixture |

## Service Address Normalization Fixtures

Addresses in this table are used to test routing decisions that depend on service location, suite parsing, and regional escalation ownership. All entries are formatted as single-line postal addresses.

| Address ID | Service address | Region bucket |
|---|---|---|
| addr-aus-184 | 3618 Oakmere Drive, Suite 187, Austin, TX 78745 | Austin South |
| addr-aus-185 | 3620 Oakmere Drive, Suite 189, Austin, TX 78745 | Austin South |
| addr-aus-186 | 3621 Oakmere Drive, Suite 191, Austin, TX 78745 | Austin South |
| addr-aus-187 | 3622 Oakmere Drive, Suite 193, Austin, TX 78745 | Austin South |
| addr-aus-188 | 3624 Oakmere Drive, Suite 195, Austin, TX 78745 | Austin South |
| addr-aus-189 | 3626 Oakmere Drive, Suite 197, Austin, TX 78745 | Austin South |
| addr-aus-190 | 3628 Oakmere Drive, Suite 199, Austin, TX 78745 | Austin South |
| addr-aus-191 | 3630 Oakmere Drive, Suite 201, Austin, TX 78745 | Austin South |
| addr-aus-192 | 3632 Oakmere Drive, Suite 203, Austin, TX 78745 | Austin South |
| addr-aus-193 | 3634 Oakmere Drive, Suite 205, Austin, TX 78745 | Austin South |
| addr-aus-194 | 3636 Oakmere Drive, Suite 207, Austin, TX 78745 | Austin South |
| addr-aus-195 | 3638 Oakmere Drive, Suite 209, Austin, TX 78745 | Austin South |
| addr-aus-196 | 3640 Oakmere Drive, Suite 211, Austin, TX 78745 | Austin South |
| addr-aus-197 | 3642 Oakmere Drive, Suite 213, Austin, TX 78745 | Austin South |
| addr-aus-198 | 3644 Oakmere Drive, Suite 215, Austin, TX 78745 | Austin South |
| addr-aus-199 | 3646 Oakmere Drive, Suite 217, Austin, TX 78745 | Austin South |

## Primary Email Fixtures

Email fixtures are grouped by mailbox pattern and domain. The plus-addressing segment is retained because the escalation router uses it to preserve case-thread ownership across CRM, billing, and care queues.

| Contact key | Primary email | Mailbox pattern |
|---|---|---|
| email-care-201 | lane.parker+care@diverseemail.example.com | first.last plus care |
| email-care-202 | lane.parker+support@diverseemail.example.com | first.last plus support |
| email-care-203 | lane.parker+urgent@diverseemail.example.com | first.last plus urgent |
| email-care-204 | lane.parker+vip@diverseemail.example.com | first.last plus vip |
| email-care-205 | lane.parker+billing@diverseemail.example.com | first.last plus billing |
| email-care-206 | lane.parker+service@diverseemail.example.com | first.last plus service |
| email-care-207 | lane.parker+route@diverseemail.example.com | first.last plus route |
| email-care-208 | lane.parker+case@diverseemail.example.com | first.last plus case |
| email-care-209 | lane.parker+desk@diverseemail.example.com | first.last plus desk |
| email-care-210 | lane.parker+field@diverseemail.example.com | first.last plus field |
| email-care-211 | lane.parker+home@diverseemail.example.com | first.last plus home |
| email-care-212 | lane.parker+repair@diverseemail.example.com | first.last plus repair |
| email-care-213 | lane.parker+install@diverseemail.example.com | first.last plus install |
| email-care-214 | lane.parker+dispatch@diverseemail.example.com | first.last plus dispatch |
| email-care-215 | lane.parker+followup@diverseemail.example.com | first.last plus followup |
| email-care-216 | lane.parker+retention@diverseemail.example.com | first.last plus retention |

## Callback Number Fixtures

Callback numbers are stored in hyphenated NANP format. The routing simulator treats these as non-dialable reserved examples and uses them only for matching, masking, and duplicate-contact detection.

| Phone key | Callback number | Use case |
|---|---|---|
| cb-630-0118 | 630-555-0118 | duplicate detection |
| cb-630-0119 | 630-555-0119 | voicemail fallback |
| cb-630-0120 | 630-555-0120 | SMS opt-in fixture |
| cb-630-0121 | 630-555-0121 | callback retry fixture |
| cb-630-0122 | 630-555-0122 | masked display fixture |
| cb-630-0123 | 630-555-0123 | CRM merge fixture |
| cb-630-0124 | 630-555-0124 | escalation callback fixture |
| cb-630-0125 | 630-555-0125 | after-hours fixture |
| cb-630-0126 | 630-555-0126 | supervisor review fixture |
| cb-630-0127 | 630-555-0127 | abandoned-call fixture |
| cb-630-0128 | 630-555-0128 | warm-transfer fixture |
| cb-630-0129 | 630-555-0129 | consent audit fixture |
| cb-630-0130 | 630-555-0130 | outbound queue fixture |
| cb-630-0131 | 630-555-0131 | retry exhaustion fixture |
| cb-630-0132 | 630-555-0132 | number-change fixture |
| cb-630-0133 | 630-555-0133 | escalation closure fixture |

## Escalation Routing Matrix

| Condition | Queue | Owner group | Priority |
|---|---|---|---|
| verified identity and active service address | `tier2-care-routing` | Care Escalations | P2 |
| verified identity and address mismatch | `identity-resolution` | Account Integrity | P1 |
| unverified identity and callback present | `callback-validation` | Contact Safety | P2 |
| email thread present and no callback | `async-care-review` | Digital Care | P3 |
| service address in Austin South bucket | `regional-aus-south` | Field Coordination | P2 |
| repeated callback within 24 hours | `repeat-contact-watch` | Retention Desk | P2 |

## CRM Fixture Shape

```yaml
support_escalation_fixture:
  workspace: careroute-escalation-desk
  identity_fields:
    - spelled_sequence
    - primary_email
    - callback_number
  location_fields:
    - service_address
    - region_bucket
  routing_outputs:
    - queue
    - owner_group
    - priority
  transcript_normalization:
    preserve_plus_addressing: true
    preserve_suite_numbers: true
    preserve_spaced_uppercase_sequences: true
    phone_format: hyphenated_nanp
```

## Data Handling Notes

- Fixture values are synthetic and reserved for benchmark and QA use.
- Plus-addressed email aliases remain distinct during routing simulation.
- Suite numbers are parsed as part of the service address and are not stored as separate unit records.
- Callback numbers are compared after punctuation normalization but displayed in hyphenated form.
- Spelled sequences are compared as token arrays after whitespace normalization.

## Repository Locations

```text
fixtures/contact-routing/support-escalation.yml
fixtures/contact-routing/support-escalation.addresses.yml
fixtures/contact-routing/support-escalation.emails.yml
fixtures/contact-routing/support-escalation.phones.yml
fixtures/contact-routing/support-escalation.spellings.yml
src/routing/escalation_matrix.ts
src/routing/contact_identity.ts
src/routing/address_normalizer.ts
docs/contact-routing/escalation-desk.md
```
