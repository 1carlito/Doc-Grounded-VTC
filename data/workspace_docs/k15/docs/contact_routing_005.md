# Westline Case Routing Handbook

Static reference for the Westline contact-routing workspace used by intake, escalation, and case handoff teams. This document records directory ownership, contact-card formats, office routing tables, and handoff vocabulary used in the case console. It is maintained as a repository artifact and mirrors the values seeded into the routing sandbox.

## Repository layout

```text
westline-case-routing/
├── README.md
├── routing/
│   ├── queues.yml
│   ├── handoff-actions.yml
│   ├── owner-directory.yml
│   └── office-addresses.yml
├── scripts/
│   ├── sync-directory.ts
│   ├── validate-handoff.ts
│   └── export-contact-cards.ts
└── fixtures/
    ├── case-handoff-sample.json
    ├── owner-contact-seed.csv
    └── albany-office-seed.csv
```

## Owner spelling registry

The case console stores owner-name spellings as spaced capital-letter sequences for audit overlays and screen-reader confirmation. The following entries are valid examples in the `owner-directory.yml` seed set.

| owner_key | display_name | spelling_sequence | queue_scope |
|---|---|---|---|
| owner-ashley | Ashley Rowan | A S H L E Y | intake-general |
| owner-benito | Benito Cruz | B E N I T O | billing-review |
| owner-carmen | Carmen Vale | C A R M E N | claims-followup |
| owner-darius | Darius Holt | D A R I U S | escalation-east |
| owner-elena | Elena Park | E L E N A | policy-support |
| owner-farrah | Farrah Singh | F A R R A H | retention |
| owner-gideon | Gideon Moss | G I D E O N | compliance |
| owner-harper | Harper Lane | H A R P E R | intake-priority |
| owner-ivette | Ivette Nolan | I V E T T E | document-review |
| owner-jonas | Jonas Reed | J O N A S | field-services |
| owner-kendra | Kendra Shaw | K E N D R A | claims-followup |
| owner-lucian | Lucian Bell | L U C I A N | escalation-west |
| owner-marisol | Marisol Vega | M A R I S O L | case-handoff |
| owner-nadia | Nadia Frost | N A D I A | intake-general |
| owner-oscar | Oscar Finch | O S C A R | billing-review |
| owner-priya | Priya Stone | P R I Y A | policy-support |

## Owner phone directory

Phone numbers are normalized with hyphen separators in the routing database. These numbers are used for internal callback cards and supervisor handoff notes.

| owner_key | desk_phone | region | after_hours |
|---|---:|---|---|
| owner-ashley | 303-555-0100 | Denver | no |
| owner-benito | 303-555-0101 | Denver | no |
| owner-carmen | 303-555-0102 | Denver | yes |
| owner-marisol | 303-555-0103 | Denver | yes |
| owner-darius | 303-555-0104 | Denver | no |
| owner-elena | 303-555-0105 | Denver | no |
| owner-farrah | 303-555-0106 | Denver | yes |
| owner-gideon | 303-555-0107 | Denver | no |
| owner-harper | 303-555-0108 | Denver | yes |
| owner-ivette | 303-555-0109 | Denver | no |
| owner-jonas | 303-555-0110 | Denver | no |
| owner-kendra | 303-555-0111 | Denver | yes |
| owner-lucian | 303-555-0112 | Denver | no |
| owner-nadia | 303-555-0113 | Denver | yes |
| owner-oscar | 303-555-0114 | Denver | no |
| owner-priya | 303-555-0115 | Denver | no |

## Owner email aliases

The routing service accepts only aliases on the `westline-cases.example.com` host for case-owner notifications. Local parts may include underscores when the HR display name contains a compound given name.

```csv
owner_key,email_address,notification_group
owner-ashley,ash_rowan@westline-cases.example.com,intake-general
owner-benito,ben_cruz@westline-cases.example.com,billing-review
owner-carmen,car_vale@westline-cases.example.com,claims-followup
owner-darius,dar_holt@westline-cases.example.com,escalation-east
owner-elena,ele_park@westline-cases.example.com,policy-support
owner-farrah,far_singh@westline-cases.example.com,retention
owner-gideon,gid_moss@westline-cases.example.com,compliance
owner-harper,har_lane@westline-cases.example.com,intake-priority
owner-ivette,ive_nolan@westline-cases.example.com,document-review
owner-jonas,jon_reed@westline-cases.example.com,field-services
owner-kendra,ken_shaw@westline-cases.example.com,claims-followup
owner-lucian,luc_bell@westline-cases.example.com,escalation-west
owner-marisol,mari_sol@westline-cases.example.com,case-handoff
owner-nadia,nad_frost@westline-cases.example.com,intake-general
owner-oscar,osc_finch@westline-cases.example.com,billing-review
owner-priya,pri_stone@westline-cases.example.com,policy-support
```

## Extension map

Short extensions are stored without punctuation and are rendered exactly as shown in the agent desktop. The `ext` prefix is part of the stored value.

| owner_key | extension | ring_group | fallback_queue |
|---|---|---|---|
| owner-ashley | ext61 | rg-intake-a | intake-general |
| owner-benito | ext62 | rg-billing-a | billing-review |
| owner-carmen | ext63 | rg-claims-a | claims-followup |
| owner-darius | ext64 | rg-escalation-a | escalation-east |
| owner-elena | ext65 | rg-policy-a | policy-support |
| owner-farrah | ext66 | rg-retention-a | retention |
| owner-gideon | ext67 | rg-compliance-a | compliance |
| owner-harper | ext68 | rg-intake-b | intake-priority |
| owner-ivette | ext69 | rg-docs-a | document-review |
| owner-jonas | ext70 | rg-field-a | field-services |
| owner-kendra | ext71 | rg-claims-b | claims-followup |
| owner-lucian | ext72 | rg-escalation-b | escalation-west |
| owner-nadia | ext73 | rg-intake-c | intake-general |
| owner-marisol | ext74 | rg-handoff-a | case-handoff |
| owner-oscar | ext75 | rg-billing-b | billing-review |
| owner-priya | ext76 | rg-policy-b | policy-support |

## Office address registry

Office addresses are used by the case handoff workflow when a physical file, signed packet, or regional compliance notice must be associated with a case owner. Address strings are stored as single-line postal values.

| office_code | postal_address | service_area |
|---|---|---|
| ALB-01 | 1301 Briar Road, Floor 5, Albany, NY 12207 | intake |
| ALB-02 | 1315 Briar Road, Floor 6, Albany, NY 12207 | billing |
| ALB-03 | 1327 Briar Road, Floor 7, Albany, NY 12207 | claims |
| ALB-04 | 1339 Briar Road, Floor 8, Albany, NY 12207 | policy |
| ALB-05 | 1345 Briar Road, Floor 9, Albany, NY 12207 | retention |
| ALB-06 | 1351 Briar Road, Floor 10, Albany, NY 12207 | compliance |
| ALB-07 | 1365 Briar Road, Floor 11, Albany, NY 12207 | escalation |
| ALB-08 | 1373 Briar Road, Floor 12, Albany, NY 12207 | case-handoff |
| ALB-09 | 1381 Briar Road, Floor 13, Albany, NY 12207 | document-review |
| ALB-10 | 1397 Briar Road, Floor 14, Albany, NY 12207 | field-services |
| ALB-11 | 1403 Briar Road, Floor 15, Albany, NY 12207 | quality |
| ALB-12 | 1419 Briar Road, Floor 16, Albany, NY 12207 | training |
| ALB-13 | 1425 Briar Road, Floor 17, Albany, NY 12207 | legal |
| ALB-14 | 1437 Briar Road, Floor 18, Albany, NY 12207 | audit |
| ALB-15 | 1449 Briar Road, Floor 19, Albany, NY 12207 | operations |
| ALB-16 | 1455 Briar Road, Floor 20, Albany, NY 12207 | continuity |

## Handoff action vocabulary

The routing UI uses a controlled vocabulary for case movement events. These terms appear in analytics, disposition menus, and the `handoff-actions.yml` fixture.

| action_code | handoff_action | description |
|---|---|---|
| HA-001 | blind transfer | Immediate queue-to-queue transfer without owner consultation. |
| HA-002 | warm handoff | Owner introduction before the case is released. |
| HA-003 | attended transfer | Live transfer with the receiving owner connected before release. |
| HA-004 | consult hold | Temporary hold while the current owner consults another queue. |
| HA-005 | callback bridge | Scheduled callback joined through the routing bridge. |
| HA-006 | supervisor intercept | Supervisor takes ownership during an active case session. |
| HA-007 | queue redirect | Case is redirected to a different queue by rule evaluation. |
| HA-008 | owner reassignment | Case owner is changed without an active voice bridge. |
| HA-009 | escalation handoff | Case is moved to an escalation queue with notes attached. |
| HA-010 | document handoff | Case is transferred with pending document review. |
| HA-011 | compliance referral | Case is referred to compliance for regulated handling. |
| HA-012 | afterhours rollover | Case rolls to the after-hours coverage queue. |
| HA-013 | priority takeover | Priority desk assumes ownership from standard intake. |
| HA-014 | regional transfer | Case is moved to a region-specific owner group. |
| HA-015 | retention save | Retention specialist receives the case for save workflow. |
| HA-016 | field dispatch | Field-services queue receives the case for dispatch. |

## Case handoff fixture excerpt

```yaml
case_handoff_profile:
  profile_id: chp-albany-denver-01
  default_queue: case-handoff
  owner_directory_source: fixtures/owner-contact-seed.csv
  office_directory_source: fixtures/albany-office-seed.csv
  allowed_actions_source: routing/handoff-actions.yml
  audit_fields:
    - owner_key
    - spelling_sequence
    - desk_phone
    - email_address
    - extension
    - postal_address
    - handoff_action
```

## Validation notes

The validator checks that owner contact cards contain a spelling sequence, a normalized phone number, a routable email alias, an extension, an office address, and one controlled handoff action. Values are compared as literal strings against the seed files. The fixture intentionally keeps similar-looking entries close together so that routing tests can detect substitutions, truncation, and field drift across case handoff transcripts.
