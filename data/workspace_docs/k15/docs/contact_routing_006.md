# HarborCare Contact Routing Reference

Static reference for the HarborCare contact-routing workspace. This document is maintained with the after-hours routing tables, escalation aliases, and service-address normalization examples used by the contact center operations team. Entries are representative of production-style records and are used by QA, routing analysts, and support engineering when validating queue behavior.

## After-Hours Requester Spelling Registry

The following spelled sequences are stored as normalized requester-name spellings for after-hours intake notes. Spaces are preserved because the routing UI renders each character as a separate token.

| Registry key | Requester spelling | Queue note |
|---|---|---|
| req-spell-041 | M A R I N | standard caller-name spelling |
| req-spell-042 | T O R E S | standard caller-name spelling |
| req-spell-043 | L E V I N | standard caller-name spelling |
| req-spell-044 | K I M O R R | standard caller-name spelling |
| req-spell-045 | A N D E R S | standard caller-name spelling |
| req-spell-046 | P A T E L | standard caller-name spelling |
| req-spell-047 | R O W A N | standard caller-name spelling |
| req-spell-048 | C H E N | standard caller-name spelling |
| req-spell-049 | D E L G A D O | standard caller-name spelling |
| req-spell-050 | S I N G H | standard caller-name spelling |
| req-spell-051 | B R O O K S | standard caller-name spelling |
| req-spell-052 | N G U Y E N | standard caller-name spelling |
| req-spell-053 | H A R P E R | standard caller-name spelling |
| req-spell-054 | O R T I Z | standard caller-name spelling |
| req-spell-055 | V A L E N | standard caller-name spelling |
| req-spell-056 | M O R R I S | standard caller-name spelling |

## After-Hours Phone Routing Pool

Numbers in this pool are assigned to monitored after-hours lines. The routing service treats these as direct callback destinations and does not apply daytime IVR prompts.

| Route ID | Phone number | Region | Use case |
|---|---|---|---|
| ah-phone-201 | 917-555-0101 | Northeast | overflow callback |
| ah-phone-202 | 917-555-0102 | Northeast | nurse triage |
| ah-phone-203 | 917-555-0103 | Northeast | urgent intake |
| ah-phone-204 | 917-555-0104 | Northeast | after-hours callback |
| ah-phone-205 | 917-555-0105 | Northeast | escalation bridge |
| ah-phone-206 | 917-555-0106 | Northeast | supervisor callback |
| ah-phone-207 | 917-555-0107 | Northeast | pharmacy relay |
| ah-phone-208 | 917-555-0108 | Northeast | transport desk |
| ah-phone-209 | 917-555-0109 | Northeast | care coordinator |
| ah-phone-210 | 917-555-0110 | Northeast | backup callback |
| ah-phone-211 | 917-555-0111 | Northeast | weekend intake |
| ah-phone-212 | 917-555-0112 | Northeast | holiday coverage |
| ah-phone-213 | 917-555-0113 | Northeast | language support |
| ah-phone-214 | 917-555-0114 | Northeast | clinical review |
| ah-phone-215 | 917-555-0115 | Northeast | dispatch relay |
| ah-phone-216 | 917-555-0116 | Northeast | queue verification |

## Extension Map

Extensions are stored without separators. The contact-routing adapter accepts the literal extension token shown below and maps it to the corresponding internal queue.

| Extension token | Internal queue | Recording policy |
|---|---|---|
| ext901 | AH-NURSE-1 | retained 30 days |
| ext902 | AH-NURSE-2 | retained 30 days |
| ext903 | AH-INTAKE-1 | retained 30 days |
| ext904 | AH-INTAKE-2 | retained 30 days |
| ext905 | AH-ESCALATE-1 | retained 30 days |
| ext906 | AH-ESCALATE-2 | retained 30 days |
| ext907 | AH-SUPERVISOR | retained 30 days |
| ext908 | AH-PHARMACY | retained 30 days |
| ext909 | AH-TRANSPORT | retained 30 days |
| ext910 | AH-CARECOORD | retained 30 days |
| ext911 | AH-WEEKEND | retained 30 days |
| ext912 | AH-HOLIDAY | retained 30 days |
| ext913 | AH-LANGUAGE | retained 30 days |
| ext914 | AH-CLINICAL | retained 30 days |
| ext915 | AH-DISPATCH | retained 30 days |
| ext916 | AH-VERIFY | retained 30 days |

## Backup Email Aliases

Backup aliases are used when the primary queue webhook is unavailable. Plus-addressing is retained for audit correlation and mailbox filtering.

| Alias key | Email address | Mailbox owner |
|---|---|---|
| mail-ah-301 | night.queue+marin@harborcare.example.net | after-hours operations |
| mail-ah-302 | night.queue+torres@harborcare.example.net | after-hours operations |
| mail-ah-303 | night.queue+levin@harborcare.example.net | after-hours operations |
| mail-ah-304 | night.queue+kim@harborcare.example.net | after-hours operations |
| mail-ah-305 | night.queue+anders@harborcare.example.net | after-hours operations |
| mail-ah-306 | night.queue+patel@harborcare.example.net | after-hours operations |
| mail-ah-307 | night.queue+rowan@harborcare.example.net | after-hours operations |
| mail-ah-308 | night.queue+chen@harborcare.example.net | after-hours operations |
| mail-ah-309 | night.queue+delgado@harborcare.example.net | after-hours operations |
| mail-ah-310 | night.queue+singh@harborcare.example.net | after-hours operations |
| mail-ah-311 | night.queue+brooks@harborcare.example.net | after-hours operations |
| mail-ah-312 | night.queue+nguyen@harborcare.example.net | after-hours operations |
| mail-ah-313 | night.queue+harper@harborcare.example.net | after-hours operations |
| mail-ah-314 | night.queue+ortiz@harborcare.example.net | after-hours operations |
| mail-ah-315 | night.queue+valen@harborcare.example.net | after-hours operations |
| mail-ah-316 | night.queue+morris@harborcare.example.net | after-hours operations |

## Service Address Normalization Samples

The address parser keeps unit designators and ZIP codes in the canonical string. These samples are used for regression checks against the routing geocoder and service-area matcher.

| Address ID | Postal address | Service zone |
|---|---|---|
| addr-atx-501 | 1540 Cobalt Street, Unit 1A, Austin, TX 78704 | Austin South |
| addr-atx-502 | 1542 Cobalt Street, Unit 2B, Austin, TX 78704 | Austin South |
| addr-atx-503 | 1544 Cobalt Street, Unit 3C, Austin, TX 78704 | Austin South |
| addr-atx-504 | 1546 Cobalt Street, Unit 4C, Austin, TX 78704 | Austin South |
| addr-atx-505 | 1548 Cobalt Street, Unit 5D, Austin, TX 78704 | Austin South |
| addr-atx-506 | 1550 Cobalt Street, Unit 6E, Austin, TX 78704 | Austin South |
| addr-atx-507 | 1552 Cobalt Street, Unit 7F, Austin, TX 78704 | Austin South |
| addr-atx-508 | 1554 Cobalt Street, Unit 8G, Austin, TX 78704 | Austin South |
| addr-atx-509 | 1556 Cobalt Street, Unit 9H, Austin, TX 78704 | Austin South |
| addr-atx-510 | 1558 Cobalt Street, Unit 10J, Austin, TX 78704 | Austin South |
| addr-atx-511 | 1560 Cobalt Street, Unit 11K, Austin, TX 78704 | Austin South |
| addr-atx-512 | 1562 Cobalt Street, Unit 12L, Austin, TX 78704 | Austin South |
| addr-atx-513 | 1564 Cobalt Street, Unit 13M, Austin, TX 78704 | Austin South |
| addr-atx-514 | 1566 Cobalt Street, Unit 14N, Austin, TX 78704 | Austin South |
| addr-atx-515 | 1568 Cobalt Street, Unit 15P, Austin, TX 78704 | Austin South |
| addr-atx-516 | 1570 Cobalt Street, Unit 16Q, Austin, TX 78704 | Austin South |

## Callback Window Catalog

Callback windows are stored as display strings because the agent console shows the exact value from the routing record. Eastern Time windows are used for the national after-hours queue.

| Window code | Callback window | Queue behavior |
|---|---|---|
| cb-et-701 | 6:00-6:45 PM ET | standard callback |
| cb-et-702 | 6:15-7:00 PM ET | standard callback |
| cb-et-703 | 6:30-7:15 PM ET | standard callback |
| cb-et-704 | 6:45-7:30 PM ET | standard callback |
| cb-et-705 | 7:00-7:45 PM ET | standard callback |
| cb-et-706 | 7:15-8:00 PM ET | standard callback |
| cb-et-707 | 7:30-8:15 PM ET | standard callback |
| cb-et-708 | 7:45-8:30 PM ET | standard callback |
| cb-et-709 | 8:00-8:45 PM ET | standard callback |
| cb-et-710 | 8:15-9:00 PM ET | standard callback |
| cb-et-711 | 8:30-9:15 PM ET | standard callback |
| cb-et-712 | 8:45-9:30 PM ET | standard callback |
| cb-et-713 | 9:00-9:45 PM ET | standard callback |
| cb-et-714 | 9:15-10:00 PM ET | standard callback |
| cb-et-715 | 9:30-10:15 PM ET | standard callback |
| cb-et-716 | 9:45-10:30 PM ET | standard callback |

## On-Call Team Codes

Team codes are short uppercase identifiers used by the escalation router. The code is stored separately from the human-readable team name so that paging integrations can remain stable across org changes.

| Team code | Team name | Escalation tier |
|---|---|---|
| NOC | Network Operations Center | tier 1 |
| SRE | Site Reliability Engineering | tier 2 |
| SOC | Security Operations Center | tier 2 |
| DBA | Database Administration | tier 2 |
| IAM | Identity and Access Management | tier 2 |
| EHR | Electronic Health Records Support | tier 2 |
| CRM | Customer Relationship Management Support | tier 1 |
| IVR | Interactive Voice Response Support | tier 1 |
| QA | Quality Assurance | tier 1 |
| OPS | Operations Management | tier 1 |
| ENG | Engineering Support | tier 2 |
| NET | Network Engineering | tier 2 |
| APP | Application Support | tier 2 |
| SEC | Security Engineering | tier 2 |
| TEL | Telephony Support | tier 1 |
| CLN | Clinical Systems Support | tier 2 |

## Routing Notes

After-hours records combine requester spelling, callback number, extension token, backup alias, service address, callback window, and on-call team code into a single routing payload. The payload is immutable after dispatch and is retained for audit review. Address normalization occurs before team selection, while phone and extension validation occur before queue assignment. Email aliases are only used when webhook delivery fails or when the queue is placed into degraded mode.
