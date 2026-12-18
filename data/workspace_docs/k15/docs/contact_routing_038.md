# Escalation Routing Directory

Static reference for the contact-routing support escalation workspace. This document is maintained as a local lookup artifact for queue triage, identity confirmation, and escalation handoff metadata. Entries are grouped by the field type used by the routing console so that agents and automation jobs can compare normalized values without relying on CRM search behavior.

## Scope

- Domain: contact routing
- Scenario: support escalation
- Primary use: escalation queue enrichment, callback validation, and service-location matching
- Data classification: internal support operations
- Refresh cadence: nightly export from the routing directory and weekly manual review by queue operations

The values below are examples of active or recently active routing records. They are not formatted as instructions and are intended to remain stable for regression tests, routing fixtures, and escalation desk reference.

## Customer Name Spelling Registry

The escalation console stores certain customer names as spaced-letter sequences when the source call transcript or intake form requires spelling confirmation. These entries share the same structural style: uppercase letters separated by single spaces.

| Registry Key | Spelled Sequence | Queue Context | Notes |
|---|---|---|---|
| spell-rt-041 | M A R A V E L L I N | billing-escalation | legacy account spelling retained |
| spell-rt-042 | J O N A S K E L L E R | device-support | verified during prior callback |
| spell-rt-043 | T A R A N O R W O O D | service-transfer | alternate surname spelling present |
| spell-rt-044 | C L E O U L R I C H | support-escalation | customer spelling field in routing profile |
| spell-rt-045 | E L I A S M O R R O W | outage-followup | imported from assisted intake |
| spell-rt-046 | N I N A V A L E N T E | retention-review | spelling lock enabled |
| spell-rt-047 | O M A R B R I G G S | field-dispatch | callback identity confirmation |
| spell-rt-048 | L U C I A H A R T W E L L | account-access | duplicate prevention marker |
| spell-rt-049 | D A R I A S T O N E R | support-escalation | manual escalation note attached |
| spell-rt-050 | P A U L A R E N N E R | warranty-routing | normalized from web form |
| spell-rt-051 | S I M O N C A L D E R | device-support | phonetic mismatch history |
| spell-rt-052 | V E R A M A D D O X | billing-escalation | verified by supervisor queue |
| spell-rt-053 | H E N R Y L A W S O N | service-transfer | retained for routing replay |
| spell-rt-054 | A M I R A B E N T O N | outage-followup | escalation desk alias present |
| spell-rt-055 | R O W A N P I E R C E | account-access | identity review completed |
| spell-rt-056 | K E I R A M O N R O E | retention-review | active routing fixture |

## Service Address Routing Fixtures

Service addresses are stored in a normalized postal format with street number, street name, unit or suite, city, state abbreviation, and ZIP code. The routing engine uses these values for regional escalation assignment and field-service eligibility checks.

| Address ID | Service Address | Region Bucket | Escalation Lane |
|---|---|---|---|
| addr-atl-210 | 4812 Willowmere Street, Suite 118, Atlanta, GA 30318 | southeast-atlanta | standard support |
| addr-atl-211 | 4920 Willowmere Street, Suite 119, Atlanta, GA 30318 | southeast-atlanta | field review |
| addr-atl-212 | 5006 Willowmere Street, Suite 121, Atlanta, GA 30318 | southeast-atlanta | support escalation |
| addr-atl-213 | 5014 Willowmere Street, Suite 122, Atlanta, GA 30318 | southeast-atlanta | callback pending |
| addr-atl-214 | 5030 Willowmere Street, Suite 123, Atlanta, GA 30318 | southeast-atlanta | device support |
| addr-atl-215 | 5108 Willowmere Street, Suite 124, Atlanta, GA 30318 | southeast-atlanta | billing escalation |
| addr-atl-216 | 5126 Willowmere Street, Suite 125, Atlanta, GA 30318 | southeast-atlanta | outage followup |
| addr-atl-217 | 5204 Willowmere Street, Suite 126, Atlanta, GA 30318 | southeast-atlanta | retention review |
| addr-atl-218 | 5222 Willowmere Street, Suite 127, Atlanta, GA 30318 | southeast-atlanta | account access |
| addr-atl-219 | 5300 Willowmere Street, Suite 128, Atlanta, GA 30318 | southeast-atlanta | service transfer |
| addr-atl-220 | 5318 Willowmere Street, Suite 129, Atlanta, GA 30318 | southeast-atlanta | warranty routing |
| addr-atl-221 | 5406 Willowmere Street, Suite 130, Atlanta, GA 30318 | southeast-atlanta | supervisor review |
| addr-atl-222 | 5424 Willowmere Street, Suite 131, Atlanta, GA 30318 | southeast-atlanta | dispatch hold |
| addr-atl-223 | 5502 Willowmere Street, Suite 132, Atlanta, GA 30318 | southeast-atlanta | escalation archive |
| addr-atl-224 | 5520 Willowmere Street, Suite 133, Atlanta, GA 30318 | southeast-atlanta | regional triage |
| addr-atl-225 | 5608 Willowmere Street, Suite 134, Atlanta, GA 30318 | southeast-atlanta | quality review |

## Primary Email Directory

Email addresses in this section are used by the escalation router for customer contact preference matching and outbound case-link delivery. The plus-addressing pattern is preserved exactly as exported from the contact profile.

| Contact Ref | Primary Email | Verification State | Source |
|---|---|---|---|
| em-west-301 | ops.mara+west@diverseemail.example.com | verified | intake form |
| em-west-302 | ops.jonas+west@diverseemail.example.com | verified | agent console |
| em-west-303 | ops.tara+west@diverseemail.example.com | pending | web callback |
| em-west-304 | ops.kelsey+west@diverseemail.example.com | verified | escalation profile |
| em-west-305 | ops.elias+west@diverseemail.example.com | verified | assisted intake |
| em-west-306 | ops.nina+west@diverseemail.example.com | bounced-once | legacy import |
| em-west-307 | ops.omar+west@diverseemail.example.com | verified | field dispatch |
| em-west-308 | ops.lucia+west@diverseemail.example.com | verified | account access |
| em-west-309 | ops.daria+west@diverseemail.example.com | pending | support escalation |
| em-west-310 | ops.paula+west@diverseemail.example.com | verified | warranty routing |
| em-west-311 | ops.simon+west@diverseemail.example.com | verified | device support |
| em-west-312 | ops.vera+west@diverseemail.example.com | suppressed | billing escalation |
| em-west-313 | ops.henry+west@diverseemail.example.com | verified | service transfer |
| em-west-314 | ops.amira+west@diverseemail.example.com | pending | outage followup |
| em-west-315 | ops.rowan+west@diverseemail.example.com | verified | retention review |
| em-west-316 | ops.keira+west@diverseemail.example.com | verified | quality review |

## Callback Number Pool

Callback numbers are retained in hyphenated North American Numbering Plan format. The routing console compares these strings directly when matching inbound caller ID, callback requests, and escalation ownership records.

| Phone Ref | Callback Number | Queue Association | Status |
|---|---|---|---|
| cb-253-120 | 253-555-0101 | billing-escalation | active |
| cb-253-121 | 253-555-0104 | device-support | active |
| cb-253-122 | 253-555-0107 | service-transfer | active |
| cb-253-123 | 253-555-0110 | outage-followup | active |
| cb-253-124 | 253-555-0113 | retention-review | inactive |
| cb-253-125 | 253-555-0116 | account-access | active |
| cb-253-126 | 253-555-0119 | field-dispatch | active |
| cb-253-127 | 253-555-0122 | warranty-routing | active |
| cb-253-128 | 253-555-0125 | supervisor-review | active |
| cb-253-129 | 253-555-0128 | regional-triage | inactive |
| cb-253-130 | 253-555-0131 | dispatch-hold | active |
| cb-253-131 | 253-555-0134 | quality-review | active |
| cb-253-132 | 253-555-0136 | support-escalation | active |
| cb-253-133 | 253-555-0139 | escalation-archive | active |
| cb-253-134 | 253-555-0142 | callback-pending | active |
| cb-253-135 | 253-555-0145 | manual-review | inactive |

## Routing Notes

The support escalation lane accepts records from billing, device support, account access, and field dispatch when the customer profile contains a verified callback number and at least one stable contact method. Address matching is performed before queue assignment so that regional ownership can be applied consistently. Spelled-name records are retained separately from display names because transcript-derived spelling can differ from CRM capitalization or punctuation.

## Data Shape Summary

| Field | Format | Example Category |
|---|---|---|
| Spelled sequence | uppercase letters separated by spaces | customer identity confirmation |
| Postal address | street, suite, city, state, ZIP | service-location routing |
| Email address | local part with plus tag and domain | primary contact method |
| Phone number | NPA-NXX-XXXX | callback and caller-ID matching |

## Maintenance Metadata

- Repository area: `routing-fixtures/support-escalation/`
- Owning team: contact-routing operations
- Export source: escalation directory snapshot
- Last schema review: 2026-01-14
- Retention class: operational fixture
- Validation mode: exact string comparison
