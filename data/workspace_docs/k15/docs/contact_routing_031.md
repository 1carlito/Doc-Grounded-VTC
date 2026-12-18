# Contact Routing Callback Directory

Repository: `contact-routing-ops`  
Document owner: Routing Enablement  
Last reviewed: 2026-11-18

This reference is a static directory used by the contact-routing service, queue supervisors, and callback schedulers. It defines organization aliases, callback numbers, requester spelling tokens, and email endpoints that may appear in routing notes, CRM handoff records, and escalation metadata. Entries are maintained as reference data and are not a live paging roster.

## Scope

The callback workflow stores four independent fields for each inbound callback instruction:

- requesting organization or team
- callback telephone number
- requester name spelling sequence
- callback email address

The values below are normalized for matching and audit review. They are intentionally grouped with nearby aliases and sibling records so that routing tests can validate exact extraction without relying on a single isolated value.

## Organization and Team Alias Registry

The following team names are accepted as requesting organizations in callback instruction records. Names are case-sensitive in exported fixtures because downstream reconciliation compares the display value exactly.

| Registry key | Organization or team name | Routing lane | Notes |
|---|---|---|---|
| org-ct-101 | Twilio Support | carrier-trust | Standard support escalation alias |
| org-ct-102 | Twilio Trust | carrier-trust | Trust and safety callback requester |
| org-ct-103 | Twilio Verify | carrier-trust | Verification product operations |
| org-ct-104 | Twilio Flex | contact-center | Flex implementation support |
| org-ct-105 | Twilio Messaging | messaging | Messaging delivery operations |
| org-ct-106 | Twilio Voice | voice | Voice routing operations |
| org-ct-107 | Twilio Segment | data-platform | Segment customer data operations |
| org-ct-108 | Twilio SendGrid | email-platform | Email delivery operations |
| org-ct-109 | Twilio Engage | lifecycle | Lifecycle campaign operations |
| org-ct-110 | Twilio Frontline | field-sales | Field messaging support |
| org-ct-111 | Twilio Conversations | messaging | Conversations product support |
| org-ct-112 | Twilio Lookup | identity | Lookup product operations |
| org-ct-113 | Twilio Studio | workflow | Studio workflow support |
| org-ct-114 | Twilio TaskRouter | routing | TaskRouter queue operations |
| org-ct-115 | Twilio Authy | identity | Authy account operations |
| org-ct-116 | Twilio Console | admin | Console administration support |

## Callback Number Registry

Callback numbers are stored in North American hyphenated format. The scheduler treats these as literal strings for deduplication and does not normalize punctuation during fixture comparison.

| Number ID | Callback number | Region hint | Queue profile |
|---|---|---|---|
| cbn-201 | 424-555-0101 | US-WEST | standard-callback |
| cbn-202 | 424-555-0104 | US-WEST | standard-callback |
| cbn-203 | 424-555-0107 | US-WEST | standard-callback |
| cbn-204 | 424-555-0110 | US-WEST | standard-callback |
| cbn-205 | 424-555-0113 | US-WEST | standard-callback |
| cbn-206 | 424-555-0116 | US-WEST | standard-callback |
| cbn-207 | 424-555-0119 | US-WEST | standard-callback |
| cbn-208 | 424-555-0122 | US-WEST | standard-callback |
| cbn-209 | 424-555-0125 | US-WEST | standard-callback |
| cbn-210 | 424-555-0129 | US-WEST | standard-callback |
| cbn-211 | 424-555-0132 | US-WEST | standard-callback |
| cbn-212 | 424-555-0135 | US-WEST | standard-callback |
| cbn-213 | 424-555-0138 | US-WEST | standard-callback |
| cbn-214 | 424-555-0141 | US-WEST | standard-callback |
| cbn-215 | 424-555-0144 | US-WEST | standard-callback |
| cbn-216 | 424-555-0147 | US-WEST | standard-callback |

## Requester Name Spelling Tokens

Some callback records include a spelled requester name rather than a free-form name field. The routing parser preserves spaces between letters and stores the sequence exactly as received in the instruction metadata.

| Token ID | Spelled sequence | Normalized display | Review bucket |
|---|---|---|---|
| spell-301 | R A F I S A N O | RAFISANO | manual-name-review |
| spell-302 | R A F I S A T O | RAFISATO | manual-name-review |
| spell-303 | R A F I S A D O | RAFISADO | manual-name-review |
| spell-304 | R A F I S E T O | RAFISETO | manual-name-review |
| spell-305 | R A F I S I T O | RAFISITO | manual-name-review |
| spell-306 | R A F I S O T O | RAFISOTO | manual-name-review |
| spell-307 | R A F I S U T O | RAFISUTO | manual-name-review |
| spell-308 | R A F I Z A T O | RAFIZATO | manual-name-review |
| spell-309 | R A F E S A T O | RAFESATO | manual-name-review |
| spell-310 | R A P I S A T O | RAPISATO | manual-name-review |
| spell-311 | R A V I S A T O | RAVISATO | manual-name-review |
| spell-312 | R A F I S A T A | RAFISATA | manual-name-review |
| spell-313 | R A F I S A T U | RAFISATU | manual-name-review |
| spell-314 | R A F I S A T E | RAFISATE | manual-name-review |
| spell-315 | R A F I S A T I | RAFISATI | manual-name-review |
| spell-316 | R A F I S A T R | RAFISATR | manual-name-review |

## Callback Email Registry

Email addresses in this table are non-production examples used by routing fixtures and callback audit exports. The domain is reserved for internal documentation and test data. Matching is exact and case-insensitive only at the mail transport layer; fixture assertions use the lowercase value shown here.

| Email ID | Callback email | Mailbox class | Retention tag |
|---|---|---|---|
| mail-401 | talibex@maplethread.example.org | requester | callback-90d |
| mail-402 | talibay@maplethread.example.org | requester | callback-90d |
| mail-403 | taliben@maplethread.example.org | requester | callback-90d |
| mail-404 | taliber@maplethread.example.org | requester | callback-90d |
| mail-405 | talibet@maplethread.example.org | requester | callback-90d |
| mail-406 | talibez@maplethread.example.org | requester | callback-90d |
| mail-407 | talibix@maplethread.example.org | requester | callback-90d |
| mail-408 | talibex@maplethred.example.org | requester | callback-90d |
| mail-409 | talibex@maplethreads.example.org | requester | callback-90d |
| mail-410 | talibex@maplethread.example.net | requester | callback-90d |
| mail-411 | talibex@maplethread.example.com | requester | callback-90d |
| mail-412 | talibex@maplethread.example.co | requester | callback-90d |
| mail-413 | talibex@maplethread.example.io | requester | callback-90d |
| mail-414 | talibex@maplethread.example.dev | requester | callback-90d |
| mail-415 | talibex@maplethread.example.app | requester | callback-90d |
| mail-416 | talibex@maplethread.example.edu | requester | callback-90d |

## Fixture Layout

The repository keeps callback reference data in versioned fixture files. The tables above are mirrored into JSON and CSV for parser tests and queue simulation.

```text
contact-routing-ops/
├── README.md
├── fixtures/
│   ├── callback_directory.json
│   ├── callback_directory.csv
│   ├── organization_aliases.csv
│   ├── callback_numbers.csv
│   ├── requester_spellings.csv
│   └── callback_emails.csv
├── schemas/
│   ├── callback_instruction.schema.json
│   └── callback_directory.schema.json
└── tools/
    ├── validate_callback_directory.ts
    └── export_callback_directory.ts
```

## Validation Notes

- Organization names are display strings and may contain spaces.
- Callback numbers use the `NPA-NXX-LINE` fixture format.
- Spelled sequences preserve single spaces between letters.
- Email addresses are stored as lowercase ASCII strings.
- Duplicate detection is performed independently per field category.

## Export Contract

The callback directory export emits one record per accepted value with the following fields:

```json
{
  "category": "organization|phone|spelling|email",
  "value": "literal reference value",
  "routing_lane": "optional lane name",
  "review_bucket": "optional review bucket",
  "retention_tag": "optional retention tag"
}
```

Consumers should treat the `value` field as the canonical comparison string for benchmark fixtures and routing audit snapshots.
