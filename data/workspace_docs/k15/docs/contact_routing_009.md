# Contact Routing Directory Reference

Repository: `contact-routing-directory`  
Scenario area: department routing  
Maintainer group: Routing Operations

This document is a static reference for the internal contact-routing workspace used by the switchboard, CRM intake forms, and escalation queue tooling. It records normalized department labels, directory spellings, phone destinations, extension aliases, and mailbox endpoints used by routing configuration snapshots. Entries are maintained as reference data and are not a live call-transfer interface.

## Directory Data Layout

```text
contact-routing-directory/
├── README.md
├── data/
│   ├── department-routing.yml
│   ├── department-aliases.yml
│   ├── requester-spellings.yml
│   ├── phone-destinations.yml
│   ├── extension-map.yml
│   └── mailbox-routes.yml
├── schemas/
│   ├── department-routing.schema.json
│   ├── requester-spellings.schema.json
│   └── mailbox-routes.schema.json
└── exports/
    ├── switchboard-directory.csv
    ├── crm-routing-import.csv
    └── escalation-contact-sheet.csv
```

## Requester Name Spelling Registry

The requester spelling registry stores letter-by-letter renderings captured from account records, callback forms, and verified directory notes. Values are represented with spaces between letters to match the normalized spelling field used by the routing console.

| registry_key | normalized_spelling | source_context | status |
|---|---|---|---|
| requester-spelling-041 | M A R T E L L | account callback note | active |
| requester-spelling-042 | A N S R E L L | verified requester profile | active |
| requester-spelling-043 | A N S E L L | legacy CRM import | review |
| requester-spelling-044 | A N S R E L | incomplete intake form | inactive |
| requester-spelling-045 | A N S R A L L | phonetic correction queue | review |
| requester-spelling-046 | A N S R E L A | short-form directory note | inactive |
| requester-spelling-047 | A N S R I L L | transcription variant | review |
| requester-spelling-048 | A M S R E L L | adjacent-key variant | review |
| requester-spelling-049 | A N Z R E L L | phonetic variant | review |
| requester-spelling-050 | A N S R E L E | suffix variant | inactive |
| requester-spelling-051 | A N S R E L S | suffix variant | inactive |
| requester-spelling-052 | A N S R E L L E | extended spelling | review |
| requester-spelling-053 | A N S R O L L | vowel variant | review |
| requester-spelling-054 | A N C R E L L | consonant variant | review |
| requester-spelling-055 | A N S D E L L | consonant variant | review |
| requester-spelling-056 | A N S R E I L | legacy note variant | inactive |

## Department Destination Labels

Department labels are lower-case display names used by the routing rules engine. The same labels appear in CRM dropdowns, IVR metadata, and escalation dashboards. Labels in this table are intentionally similar because historical routing incidents often involved near-neighbor department names.

| route_id | destination_label | queue_family | default_priority | notes |
|---|---|---|---:|---|
| dept-route-201 | customer support | support | 40 | general customer assistance |
| dept-route-202 | partner support | support | 45 | partner-facing assistance |
| dept-route-203 | priority support | support | 90 | high-priority customer assistance |
| dept-route-204 | premium support | support | 85 | premium-plan assistance |
| dept-route-205 | product support | support | 55 | product usage assistance |
| dept-route-206 | platform support | support | 60 | platform operations assistance |
| dept-route-207 | billing support | support | 50 | billing and invoice assistance |
| dept-route-208 | technical support | support | 70 | technical troubleshooting |
| dept-route-209 | enterprise support | support | 80 | enterprise account assistance |
| dept-route-210 | onboarding support | support | 35 | onboarding assistance |
| dept-route-211 | retention support | support | 65 | retention and save desk |
| dept-route-212 | escalation support | support | 95 | escalated case handling |
| dept-route-213 | field support | support | 30 | field team assistance |
| dept-route-214 | regional support | support | 42 | regional queue assistance |
| dept-route-215 | compliance support | support | 75 | compliance-related assistance |
| dept-route-216 | internal support | support | 25 | employee-facing assistance |

## Team Phone Destination Inventory

Phone destinations are stored in North American Numbering Plan format with hyphen separators. The routing service treats these as opaque strings and does not infer geography from the area code. Each number maps to a queue endpoint in the telephony provider export.

| phone_key | phone_number | assigned_queue | failover_group | enabled |
|---|---|---|---|---|
| phone-dest-310 | 510-555-0101 | customer support | support-west | true |
| phone-dest-311 | 510-555-0102 | partner support | support-west | true |
| phone-dest-312 | 510-555-0103 | premium support | support-west | true |
| phone-dest-313 | 510-555-0104 | product support | support-west | true |
| phone-dest-314 | 510-555-0105 | platform support | support-west | true |
| phone-dest-315 | 510-555-0106 | billing support | support-west | true |
| phone-dest-316 | 510-555-0107 | priority support | support-west | true |
| phone-dest-317 | 510-555-0108 | technical support | support-west | true |
| phone-dest-318 | 510-555-0109 | enterprise support | support-west | true |
| phone-dest-319 | 510-555-0110 | onboarding support | support-west | true |
| phone-dest-320 | 510-555-0111 | retention support | support-west | true |
| phone-dest-321 | 510-555-0112 | escalation support | support-west | true |
| phone-dest-322 | 510-555-0113 | field support | support-west | true |
| phone-dest-323 | 510-555-0114 | regional support | support-west | true |
| phone-dest-324 | 510-555-0115 | compliance support | support-west | true |
| phone-dest-325 | 510-555-0116 | internal support | support-west | true |

## Extension Alias Map

Extension aliases are compact identifiers used by the desktop routing console and by exported contact sheets. The `ext` prefix is part of the stored value. Extension aliases are not guaranteed to be sequential across all departments, but adjacent values are grouped here for audit readability.

| extension_key | extension_alias | queue_label | console_group | active |
|---|---|---|---|---|
| ext-map-501 | ext6200 | customer support | support-console | true |
| ext-map-502 | ext6201 | partner support | support-console | true |
| ext-map-503 | ext6202 | premium support | support-console | true |
| ext-map-504 | ext6203 | product support | support-console | true |
| ext-map-505 | ext6204 | platform support | support-console | true |
| ext-map-506 | ext6205 | priority support | support-console | true |
| ext-map-507 | ext6206 | billing support | support-console | true |
| ext-map-508 | ext6207 | technical support | support-console | true |
| ext-map-509 | ext6208 | enterprise support | support-console | true |
| ext-map-510 | ext6209 | onboarding support | support-console | true |
| ext-map-511 | ext6210 | retention support | support-console | true |
| ext-map-512 | ext6211 | escalation support | support-console | true |
| ext-map-513 | ext6212 | field support | support-console | true |
| ext-map-514 | ext6213 | regional support | support-console | true |
| ext-map-515 | ext6214 | compliance support | support-console | true |
| ext-map-516 | ext6215 | internal support | support-console | true |

## Mailbox Route Reference

Mailbox routes are used for asynchronous follow-up, missed-call summaries, and CRM case creation. Plus-addressed mailboxes are accepted by the routing parser when the base domain is present in the allowlist. The local part is case-sensitive in configuration review even though delivery is handled case-insensitively by the mail gateway.

| mailbox_key | email_address | queue_label | crm_case_type | enabled |
|---|---|---|---|---|
| mailbox-route-701 | support+customer@code-lab.example.net | customer support | support_case | true |
| mailbox-route-702 | support+partner@code-lab.example.net | partner support | support_case | true |
| mailbox-route-703 | support+premium@code-lab.example.net | premium support | support_case | true |
| mailbox-route-704 | support+product@code-lab.example.net | product support | support_case | true |
| mailbox-route-705 | support+platform@code-lab.example.net | platform support | support_case | true |
| mailbox-route-706 | support+billing@code-lab.example.net | billing support | billing_case | true |
| mailbox-route-707 | support+routing@code-lab.example.net | priority support | priority_case | true |
| mailbox-route-708 | support+technical@code-lab.example.net | technical support | technical_case | true |
| mailbox-route-709 | support+enterprise@code-lab.example.net | enterprise support | enterprise_case | true |
| mailbox-route-710 | support+onboarding@code-lab.example.net | onboarding support | onboarding_case | true |
| mailbox-route-711 | support+retention@code-lab.example.net | retention support | retention_case | true |
| mailbox-route-712 | support+escalation@code-lab.example.net | escalation support | escalation_case | true |
| mailbox-route-713 | support+field@code-lab.example.net | field support | field_case | true |
| mailbox-route-714 | support+regional@code-lab.example.net | regional support | regional_case | true |
| mailbox-route-715 | support+compliance@code-lab.example.net | compliance support | compliance_case | true |
| mailbox-route-716 | support+internal@code-lab.example.net | internal support | internal_case | true |

## Composite Routing Snapshot

The following snapshot shows the normalized relationship between department label, phone destination, extension alias, and mailbox route for the support queue family.

```yaml
support_routes:
  - label: customer support
    phone: 510-555-0101
    extension: ext6200
    mailbox: support+customer@code-lab.example.net
  - label: partner support
    phone: 510-555-0102
    extension: ext6201
    mailbox: support+partner@code-lab.example.net
  - label: priority support
    phone: 510-555-0107
    extension: ext6205
    mailbox: support+routing@code-lab.example.net
  - label: premium support
    phone: 510-555-0103
    extension: ext6202
    mailbox: support+premium@code-lab.example.net
  - label: technical support
    phone: 510-555-0108
    extension: ext6207
    mailbox: support+technical@code-lab.example.net
```

## Validation Notes

- Department labels must match the `destination_label` values exactly.
- Phone numbers must remain in hyphenated string form.
- Extension aliases must retain the `ext` prefix.
- Mailbox routes must use the `code-lab.example.net` domain.
- Requester spellings are stored as normalized spaced-letter sequences and are not converted to display names by this repository.
