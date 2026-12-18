# Acme Care Contact Routing Directory

Static reference for the Acme Care contact center routing workspace. This document is maintained with the routing repository and mirrors the department directory used by the IVR, agent desktop transfer panel, and after-hours escalation map. Entries are grouped by routing purpose rather than org chart ownership.

## Repository Context

```text
contact-routing/
├── README.md
├── config/
│   ├── department-directory.md
│   ├── ivr-transfer-map.yml
│   ├── escalation-policies.yml
│   └── queue-hours.yml
├── data/
│   ├── requester-spellings.csv
│   ├── team-aliases.csv
│   └── phonebook.csv
└── scripts/
    ├── validate-directory.ts
    └── export-agent-panel.ts
```

## Requester Name Spelling Registry

The requester spelling registry stores letter-spaced renderings used by QA reviewers when matching contact notes to directory records. These values are not pronunciation guides; they are static spellings copied from intake forms, CRM profiles, or verified callback records.

| Registry key | Spelled sequence | Source area | Notes |
|---|---|---|---|
| req-spell-104 | M A R I A V E L | member services | verified CRM profile |
| req-spell-105 | T O N Y A L E E | claims intake | duplicate-safe display |
| req-spell-106 | D A R E N K O | provider support | legacy callback card |
| req-spell-107 | N I C O R A Y | care navigation | intake spelling retained |
| req-spell-108 | L U I S R E N | contact routing | requester spelling record |
| req-spell-109 | S A M I R A Q | billing queue | short-form account note |
| req-spell-110 | E L I A N A P | enrollment desk | verified by profile sync |
| req-spell-111 | R O B E R T K | pharmacy help | agent-entered spelling |
| req-spell-112 | J A N E T M O | appeals desk | imported from case note |
| req-spell-113 | C A R L O S V | eligibility | callback verification |
| req-spell-114 | P R I Y A N S | care management | CRM preferred spelling |
| req-spell-115 | H A N N A R E | claims review | intake form spelling |
| req-spell-116 | O M A R I Z | provider relations | verified directory match |
| req-spell-117 | K E L L Y A N | member retention | agent desktop note |
| req-spell-118 | V I C T O R E | payment support | billing profile import |
| req-spell-119 | A N I K A T O | wellness programs | callback record |

## Department Routing Teams

Department names below are the canonical labels displayed in the transfer panel. Aliases may exist in `team-aliases.csv`, but routing rules should resolve to one of these names.

| Route code | Team name | Queue family | Primary use |
|---|---|---|---|
| dept-201 | member services | front office | general member questions |
| dept-202 | claims intake | claims | new claim status and intake |
| dept-203 | provider relations | provider | provider contract and portal issues |
| dept-204 | eligibility review | enrollment | coverage and eligibility checks |
| dept-205 | billing operations | finance | invoices, balances, and payment routing |
| dept-206 | payment support | finance | card, ACH, and refund assistance |
| dept-207 | pharmacy helpdesk | clinical | formulary and pharmacy benefit questions |
| dept-208 | care navigation | clinical | care coordination and referrals |
| dept-209 | appeals coordination | compliance | appeal packet and deadline routing |
| dept-210 | enrollment services | enrollment | plan enrollment and changes |
| dept-211 | prior authorization | clinical | authorization status and submissions |
| dept-212 | wellness programs | engagement | program enrollment and incentives |
| dept-213 | technical support | digital | portal login and app access |
| dept-214 | retention outreach | engagement | cancellation and save desk routing |
| dept-215 | fraud review | compliance | suspicious activity and identity checks |
| dept-216 | executive response | leadership | executive complaint handling |

## Team Phone Directory

Phone numbers are internal routing destinations exposed to the agent desktop. The same numbers may be referenced by IVR transfer codes and after-hours forwarding rules.

| Directory ID | Phone number | Assigned queue | Region |
|---|---|---|---|
| ph-301 | 617-555-0100 | member services | Boston |
| ph-302 | 617-555-0101 | claims intake | Boston |
| ph-303 | 617-555-0102 | billing operations | Boston |
| ph-304 | 617-555-0103 | payment support | Boston |
| ph-305 | 617-555-0104 | eligibility review | Boston |
| ph-306 | 617-555-0105 | provider relations | Boston |
| ph-307 | 617-555-0106 | pharmacy helpdesk | Boston |
| ph-308 | 617-555-0107 | care navigation | Boston |
| ph-309 | 617-555-0108 | appeals coordination | Boston |
| ph-310 | 617-555-0109 | enrollment services | Boston |
| ph-311 | 617-555-0110 | prior authorization | Boston |
| ph-312 | 617-555-0111 | wellness programs | Boston |
| ph-313 | 617-555-0112 | technical support | Boston |
| ph-314 | 617-555-0113 | retention outreach | Boston |
| ph-315 | 617-555-0114 | fraud review | Boston |
| ph-316 | 617-555-0115 | executive response | Boston |

## Extension Map

Extensions are stored without punctuation and are consumed by the softphone adapter. The adapter treats these as opaque identifiers and does not infer department ownership from the numeric range.

| Extension ID | Extension | Team label | Softphone group |
|---|---|---|---|
| ex-401 | ext4816 | member services | front-office |
| ex-402 | ext4817 | claims intake | claims |
| ex-403 | ext4818 | provider relations | provider |
| ex-404 | ext4819 | eligibility review | enrollment |
| ex-405 | ext4820 | payment support | finance |
| ex-406 | ext4821 | billing operations | finance |
| ex-407 | ext4822 | pharmacy helpdesk | clinical |
| ex-408 | ext4823 | care navigation | clinical |
| ex-409 | ext4824 | appeals coordination | compliance |
| ex-410 | ext4825 | enrollment services | enrollment |
| ex-411 | ext4826 | prior authorization | clinical |
| ex-412 | ext4827 | wellness programs | engagement |
| ex-413 | ext4828 | technical support | digital |
| ex-414 | ext4829 | retention outreach | engagement |
| ex-415 | ext4830 | fraud review | compliance |
| ex-416 | ext4831 | executive response | leadership |

## Shared Mailboxes

Shared mailboxes are used for non-voice follow-up, document requests, and queue-specific escalations. Mailbox ownership is reviewed quarterly by the contact routing administrator.

| Mailbox ID | Email address | Owner group | Retention class |
|---|---|---|---|
| mb-501 | member-services@acme-care.example.net | member services | standard |
| mb-502 | claims-intake@acme-care.example.net | claims intake | standard |
| mb-503 | provider-relations@acme-care.example.net | provider relations | standard |
| mb-504 | eligibility-review@acme-care.example.net | eligibility review | standard |
| mb-505 | payment-support@acme-care.example.net | payment support | finance |
| mb-506 | billing-ops@acme-care.example.net | billing operations | finance |
| mb-507 | pharmacy-helpdesk@acme-care.example.net | pharmacy helpdesk | clinical |
| mb-508 | care-navigation@acme-care.example.net | care navigation | clinical |
| mb-509 | appeals-coordination@acme-care.example.net | appeals coordination | compliance |
| mb-510 | enrollment-services@acme-care.example.net | enrollment services | standard |
| mb-511 | prior-auth@acme-care.example.net | prior authorization | clinical |
| mb-512 | wellness-programs@acme-care.example.net | wellness programs | engagement |
| mb-513 | technical-support@acme-care.example.net | technical support | digital |
| mb-514 | retention-outreach@acme-care.example.net | retention outreach | engagement |
| mb-515 | fraud-review@acme-care.example.net | fraud review | compliance |
| mb-516 | executive-response@acme-care.example.net | executive response | restricted |

## Escalation Policy Catalog

Escalation policy names are referenced by `escalation-policies.yml` and by the supervisor dashboard. Policy names are lower-case display terms and should remain stable across exports.

| Policy ID | Escalation policy | Applies to | Default timer |
|---|---|---|---|
| pol-601 | abandoned call escalation | voice queues | 5 minutes |
| pol-602 | missed response escalation | callback and voicemail queues | 10 minutes |
| pol-603 | overdue callback escalation | scheduled callbacks | 15 minutes |
| pol-604 | high balance escalation | billing and payment queues | immediate supervisor review |
| pol-605 | duplicate ticket escalation | CRM case merge workflow | 30 minutes |
| pol-606 | compliance hold escalation | regulated correspondence | immediate compliance review |
| pol-607 | after hours escalation | closed queue forwarding | next open interval |
| pol-608 | vip member escalation | priority member routing | immediate supervisor review |
| pol-609 | provider dispute escalation | provider relations | 20 minutes |
| pol-610 | pharmacy denial escalation | pharmacy helpdesk | 15 minutes |
| pol-611 | appeal deadline escalation | appeals coordination | immediate compliance review |
| pol-612 | enrollment lockout escalation | enrollment services | 20 minutes |
| pol-613 | portal outage escalation | technical support | 10 minutes |
| pol-614 | fraud alert escalation | fraud review | immediate security review |
| pol-615 | executive complaint escalation | executive response | immediate leadership review |
| pol-616 | language access escalation | multilingual support | 10 minutes |

## Routing Record Example

```yaml
route_code: dept-205
team_name: billing operations
phone_number: 617-555-0102
extension: ext4821
mailbox: billing-ops@acme-care.example.net
escalation_policy: missed response escalation
hours_profile: boston-business-hours
transfer_panel_group: finance
```

## Validation Notes

Directory validation checks for duplicate phone numbers, duplicate extensions, malformed mailbox domains, and escalation policy names not present in the catalog. The export process preserves table order for agent desktop display but resolves routing by stable route code. Historical requester spelling records remain in the registry even when the associated CRM profile is archived, because QA transcripts may reference older spellings during audit review.
