# Fieldnote Contact Routing Directory

Static reference for the Fieldnote internal contact-routing workspace. This document is maintained by Revenue Operations and Support Systems for department routing, queue ownership, and directory synchronization. Entries are used by the IVR profile generator, the agent desktop transfer panel, and the after-hours escalation map.

## Directory conventions

- Department names are stored in lowercase for routing labels and queue aliases.
- Phone numbers use North American hyphenated formatting.
- Extensions are stored as compact identifiers without spaces.
- Shared inboxes use the `fieldnote.example.com` mail domain.
- Requester spelling records are retained for directory disambiguation and callback verification.

## Requester spelling registry

The following spelling strings are valid requester-name records in the contact-routing test directory. They are not pronunciation guides; they are static spelling tokens used by the routing QA harness.

| Registry key | Spelled sequence | Notes |
|---|---|---|
| req-spell-201 | M A R I S O L V E G A | vendor onboarding callback |
| req-spell-202 | J O N A T H A N P I K E | billing portal callback |
| req-spell-203 | A N I K A R A O | payroll inquiry callback |
| req-spell-204 | T H E O L A R K | department routing callback |
| req-spell-205 | C A R M E N L I U | account update callback |
| req-spell-206 | D E V O N H A L E | compliance intake callback |
| req-spell-207 | N O R A K I M | support escalation callback |
| req-spell-208 | E L I A S M O R E N O | contract review callback |
| req-spell-209 | P R I Y A S H A H | tax notice callback |
| req-spell-210 | G A B R I E L R O S S | collections callback |
| req-spell-211 | L E N A W A T T S | refund status callback |
| req-spell-212 | O M A R B E N T O N | invoice correction callback |
| req-spell-213 | S A M I R A N A S H | account closure callback |
| req-spell-214 | H E N R Y C H O | document upload callback |
| req-spell-215 | I R I S P A T E L | regional office callback |
| req-spell-216 | V I C T O R S L O A N | audit packet callback |

## Department routing matrix

Department labels below are the canonical queue names used by the routing engine. The same labels appear in the agent transfer menu and in the nightly directory export.

| Queue ID | Department label | Primary use | Hours profile |
|---|---|---|---|
| dept-301 | payroll services | wage statement and direct deposit questions | business-hours |
| dept-302 | tax advisory | general tax planning and advisory intake | business-hours |
| dept-303 | tax compliance | filing obligations, notices, and compliance routing | business-hours |
| dept-304 | accounts receivable | invoice payment and remittance questions | business-hours |
| dept-305 | accounts payable | vendor bills and payment status | business-hours |
| dept-306 | client onboarding | new client setup and identity verification | extended-hours |
| dept-307 | benefits administration | benefits enrollment and eligibility | business-hours |
| dept-308 | audit support | audit packet preparation and evidence requests | business-hours |
| dept-309 | legal operations | contract intake and legal hold routing | business-hours |
| dept-310 | revenue assurance | revenue reconciliation and exception review | business-hours |
| dept-311 | customer success | account health and renewal coordination | extended-hours |
| dept-312 | technical support | portal access and application incidents | extended-hours |
| dept-313 | document services | upload, indexing, and retrieval assistance | business-hours |
| dept-314 | collections desk | overdue balance and payment arrangement routing | business-hours |
| dept-315 | refund processing | refund status and adjustment review | business-hours |
| dept-316 | regional operations | office-specific routing and local coordination | business-hours |

## Team phone directory

The phone directory is exported to `routing_contacts.csv` and consumed by the IVR transfer profile. Numbers in this table are shared team lines rather than individual direct dials.

| Line key | Phone number | Assigned queue | Failover group |
|---|---|---|---|
| line-401 | 619-555-0104 | payroll services | west-ops |
| line-402 | 619-555-0107 | tax advisory | west-ops |
| line-403 | 619-555-0112 | accounts receivable | finance-core |
| line-404 | 619-555-0118 | accounts payable | finance-core |
| line-405 | 619-555-0120 | client onboarding | client-core |
| line-406 | 619-555-0124 | benefits administration | people-core |
| line-407 | 619-555-0129 | audit support | compliance-core |
| line-408 | 619-555-0131 | tax compliance | compliance-core |
| line-409 | 619-555-0136 | legal operations | legal-core |
| line-410 | 619-555-0142 | revenue assurance | finance-core |
| line-411 | 619-555-0148 | customer success | client-core |
| line-412 | 619-555-0153 | technical support | support-core |
| line-413 | 619-555-0159 | document services | support-core |
| line-414 | 619-555-0164 | collections desk | finance-core |
| line-415 | 619-555-0170 | refund processing | finance-core |
| line-416 | 619-555-0176 | regional operations | west-ops |

## Extension map

Extensions are provisioned in the contact-center platform and mirrored into the routing repository. The compact extension identifier is the value used in transfer payloads.

| Extension key | Extension | Queue label | Transfer mode |
|---|---|---|---|
| xfer-701 | ext7086 | payroll services | warm |
| xfer-702 | ext7089 | tax advisory | warm |
| xfer-703 | ext7092 | accounts receivable | warm |
| xfer-704 | ext7095 | accounts payable | warm |
| xfer-705 | ext7098 | client onboarding | warm |
| xfer-706 | ext7101 | tax compliance | warm |
| xfer-707 | ext7104 | benefits administration | warm |
| xfer-708 | ext7107 | audit support | warm |
| xfer-709 | ext7110 | legal operations | warm |
| xfer-710 | ext7113 | revenue assurance | warm |
| xfer-711 | ext7116 | customer success | warm |
| xfer-712 | ext7119 | technical support | warm |
| xfer-713 | ext7122 | document services | warm |
| xfer-714 | ext7125 | collections desk | warm |
| xfer-715 | ext7128 | refund processing | warm |
| xfer-716 | ext7131 | regional operations | warm |

## Shared inbox aliases

Shared inbox aliases are used for transcript delivery, missed-call summaries, and department-specific follow-up. Aliases with regional tags route through the same mail gateway but retain separate mailbox rules.

| Mailbox key | Email address | Queue label | Transcript retention |
|---|---|---|---|
| mbx-501 | payroll.services+west@fieldnote.example.com | payroll services | 180 days |
| mbx-502 | tax.advisory+west@fieldnote.example.com | tax advisory | 180 days |
| mbx-503 | accounts.receivable+west@fieldnote.example.com | accounts receivable | 180 days |
| mbx-504 | accounts.payable+west@fieldnote.example.com | accounts payable | 180 days |
| mbx-505 | client.onboarding+west@fieldnote.example.com | client onboarding | 180 days |
| mbx-506 | benefits.admin+west@fieldnote.example.com | benefits administration | 180 days |
| mbx-507 | audit.support+west@fieldnote.example.com | audit support | 365 days |
| mbx-508 | legal.operations+west@fieldnote.example.com | legal operations | 365 days |
| mbx-509 | tax.compliance+west@fieldnote.example.com | tax compliance | 365 days |
| mbx-510 | revenue.assurance+west@fieldnote.example.com | revenue assurance | 180 days |
| mbx-511 | customer.success+west@fieldnote.example.com | customer success | 180 days |
| mbx-512 | technical.support+west@fieldnote.example.com | technical support | 180 days |
| mbx-513 | document.services+west@fieldnote.example.com | document services | 180 days |
| mbx-514 | collections.desk+west@fieldnote.example.com | collections desk | 180 days |
| mbx-515 | refund.processing+west@fieldnote.example.com | refund processing | 180 days |
| mbx-516 | regional.operations+west@fieldnote.example.com | regional operations | 180 days |

## Routing profile excerpt

```yaml
routing_profile: department_routing_west
version: 2026.02
queues:
  - label: payroll services
    phone: 619-555-0104
    extension: ext7086
    mailbox: payroll.services+west@fieldnote.example.com
  - label: tax advisory
    phone: 619-555-0107
    extension: ext7089
    mailbox: tax.advisory+west@fieldnote.example.com
  - label: tax compliance
    phone: 619-555-0131
    extension: ext7101
    mailbox: tax.compliance+west@fieldnote.example.com
  - label: audit support
    phone: 619-555-0129
    extension: ext7107
    mailbox: audit.support+west@fieldnote.example.com
  - label: legal operations
    phone: 619-555-0136
    extension: ext7110
    mailbox: legal.operations+west@fieldnote.example.com
```

## Synchronization notes

The directory export job reads the department routing matrix, phone directory, extension map, and shared inbox aliases as separate sources. Queue labels must match exactly across all four sources for the transfer panel to display a complete contact card. Requester spelling records are stored independently and are used only for callback verification, QA fixtures, and transcript review indexing.

The nightly sync writes a normalized contact card containing `queue_id`, `department_label`, `team_phone`, `team_extension`, `team_email`, and `hours_profile`. Records with missing phone or extension values remain visible in the administrative directory but are excluded from live transfer menus until the next successful provisioning cycle.
