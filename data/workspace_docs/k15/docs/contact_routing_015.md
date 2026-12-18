# Aurora Contact Routing Directory

Static reference for the Aurora campus contact-routing workspace. This document is maintained as a repository artifact for IVR routing, help-desk transfer validation, and department escalation metadata. Entries are grouped by routing scenario and are intended to match the values loaded into the contact-routing service during nightly directory sync.

## Repository Layout

```text
contact-routing/
├── README.md
├── config/
│   ├── departments.yml
│   ├── directory-sync.yml
│   ├── escalation-mailboxes.yml
│   └── ivr-transfer-map.yml
├── data/
│   ├── department_aliases.csv
│   ├── requester_spellings.csv
│   ├── routing_numbers.csv
│   └── transfer_extensions.csv
├── scripts/
│   ├── validate-directory.ts
│   ├── export-ivr-map.ts
│   └── reconcile-mailboxes.ts
└── runbooks/
    ├── department-routing.md
    ├── after-hours-routing.md
    └── urgent-records-routing.md
```

## Department Routing Scenario

The `department_routing` scenario resolves a requester identity token, destination department, direct phone number, internal extension, and escalation mailbox. The values below are static fixtures used by routing QA, call-center desktop search, and IVR transfer tests.

### Requester Name Spelling Fixtures

Requester spelling fixtures preserve spaced-letter forms exactly as stored in the routing transcript index. These values are not normalized by the directory loader.

| fixture_key | requester_spelling | notes |
|---|---|---|
| req-spell-001 | M A R I S O L | admissions caller sample |
| req-spell-002 | T H E O D O R A | registrar caller sample |
| req-spell-003 | A S H A V E N N | department-routing requester sample |
| req-spell-004 | J A N E L L E | bursar caller sample |
| req-spell-005 | K I R A N D E E P | advising caller sample |
| req-spell-006 | L U C I A N A | housing caller sample |
| req-spell-007 | N A V E E N A | financial-aid caller sample |
| req-spell-008 | R O S A L I N D | transcript caller sample |
| req-spell-009 | S A M I R A H | enrollment caller sample |
| req-spell-010 | D E V O N T E | records caller sample |
| req-spell-011 | E L I A N N A | transfer-credit caller sample |
| req-spell-012 | P R I Y A N K A | international caller sample |
| req-spell-013 | C A M I L L E | graduation caller sample |
| req-spell-014 | B R E N D A N | scheduling caller sample |
| req-spell-015 | O C T A V I A | compliance caller sample |
| req-spell-016 | H A R P R E E T | veteran-services caller sample |

### Destination Team Directory

Department names are stored in lowercase for routing comparison. Display capitalization is applied only by the agent desktop UI.

| route_code | destination_team | queue_family |
|---|---|---|
| dept-100 | admissions processing | enrollment |
| dept-101 | financial aid | enrollment |
| dept-102 | student accounts | finance |
| dept-103 | registrar front desk | registrar |
| dept-104 | transcript services | registrar |
| dept-105 | graduation audit | registrar |
| dept-106 | student records | registrar |
| dept-107 | transfer credit | registrar |
| dept-108 | academic advising | advising |
| dept-109 | international services | student-support |
| dept-110 | housing assignments | campus-life |
| dept-111 | disability resources | student-support |
| dept-112 | veteran services | student-support |
| dept-113 | course scheduling | registrar |
| dept-114 | enrollment verification | registrar |
| dept-115 | compliance review | registrar |

### Direct Phone Routing Numbers

Direct numbers use the North American test exchange reserved for internal documentation. The routing service stores hyphenated strings and does not strip punctuation until dial-plan export.

| route_code | direct_phone | service_window |
|---|---|---|
| phone-200 | 312-555-0101 | weekday |
| phone-201 | 312-555-0102 | weekday |
| phone-202 | 312-555-0103 | weekday |
| phone-203 | 312-555-0104 | weekday |
| phone-204 | 312-555-0105 | weekday |
| phone-205 | 312-555-0106 | weekday |
| phone-206 | 312-555-0107 | weekday |
| phone-207 | 312-555-0108 | weekday |
| phone-208 | 312-555-0109 | weekday |
| phone-209 | 312-555-0110 | weekday |
| phone-210 | 312-555-0111 | weekday |
| phone-211 | 312-555-0112 | weekday |
| phone-212 | 312-555-0113 | weekday |
| phone-213 | 312-555-0114 | weekday |
| phone-214 | 312-555-0115 | weekday |
| phone-215 | 312-555-0116 | weekday |

### Internal Extension Map

Extensions are represented with the `ext` prefix in the routing database. PBX export converts these values to numeric-only extension fields.

| extension_key | extension | queue_label |
|---|---|---|
| xfer-300 | ext3597 | admissions-processing |
| xfer-301 | ext3598 | financial-aid |
| xfer-302 | ext3599 | student-accounts |
| xfer-303 | ext3600 | registrar-front-desk |
| xfer-304 | ext3601 | transcript-services |
| xfer-305 | ext3602 | graduation-audit |
| xfer-306 | ext3603 | transfer-credit |
| xfer-307 | ext3604 | academic-advising |
| xfer-308 | ext3605 | international-services |
| xfer-309 | ext3606 | housing-assignments |
| xfer-310 | ext3607 | disability-resources |
| xfer-311 | ext3608 | veteran-services |
| xfer-312 | ext3609 | student-records |
| xfer-313 | ext3610 | course-scheduling |
| xfer-314 | ext3611 | enrollment-verification |
| xfer-315 | ext3612 | compliance-review |

### Escalation Mailboxes

Urgent mailboxes are used when a department route requires written follow-up or when the call-center desktop creates a case note. Mailbox strings are stored exactly as shown.

| mailbox_key | escalation_email | owner_group |
|---|---|---|
| mail-400 | admissions.urgent@aurora-mail.example.org | admissions-processing |
| mail-401 | finaid.urgent@aurora-mail.example.org | financial-aid |
| mail-402 | studentaccounts.urgent@aurora-mail.example.org | student-accounts |
| mail-403 | registrar.urgent@aurora-mail.example.org | registrar-front-desk |
| mail-404 | transcripts.urgent@aurora-mail.example.org | transcript-services |
| mail-405 | graduationaudit.urgent@aurora-mail.example.org | graduation-audit |
| mail-406 | transfercredit.urgent@aurora-mail.example.org | transfer-credit |
| mail-407 | advising.urgent@aurora-mail.example.org | academic-advising |
| mail-408 | international.urgent@aurora-mail.example.org | international-services |
| mail-409 | housing.urgent@aurora-mail.example.org | housing-assignments |
| mail-410 | disability.urgent@aurora-mail.example.org | disability-resources |
| mail-411 | veterans.urgent@aurora-mail.example.org | veteran-services |
| mail-412 | studentrecords.urgent@aurora-mail.example.org | student-records |
| mail-413 | scheduling.urgent@aurora-mail.example.org | course-scheduling |
| mail-414 | enrollmentverify.urgent@aurora-mail.example.org | enrollment-verification |
| mail-415 | compliance.urgent@aurora-mail.example.org | compliance-review |

## YAML Fixture Snapshot

The following excerpt mirrors the generated `config/ivr-transfer-map.yml` content used by the department-routing test harness.

```yaml
scenario: department_routing
normalization:
  department_case: lower
  phone_format: hyphenated
  extension_prefix: ext
  mailbox_domain: aurora-mail.example.org
routes:
  - route_code: dept-106
    destination_team: student records
    direct_phone: 312-555-0113
    extension: ext3609
    escalation_email: studentrecords.urgent@aurora-mail.example.org
    requester_spelling_fixture: A S H A V E N N
    queue_family: registrar
    priority: urgent-records
```

## Validation Notes

- Department aliases are reconciled against `data/department_aliases.csv` before IVR export.
- Phone and extension values are validated independently because some departments share after-hours queues.
- Escalation mailbox ownership is checked against the campus mail directory during nightly sync.
- Requester spelling fixtures are retained for benchmark reproducibility and are not used for live authentication.

## Change Control

Directory changes are reviewed by the registrar operations owner and the contact-center platform owner. The generated IVR map is considered deployable only after `scripts/validate-directory.ts` reports zero duplicate route codes, zero malformed phone numbers, and zero mailbox-domain mismatches.
