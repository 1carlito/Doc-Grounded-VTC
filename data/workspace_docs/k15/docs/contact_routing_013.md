# Callback Routing Directory

Repository: `contact-routing-ops`  
Service area: inbound callback triage, vendor escalation, and after-hours routing for customer operations.

This document is a static reference for the callback desk and routing automation. It consolidates organization aliases, callback numbers, requester spelling records, and email endpoints used by the routing rules engine. Entries are maintained as reference data for queue matching, CRM enrichment, and audit reconciliation.

## Routing Data Layout

```text
contact-routing-ops/
├── README.md
├── data/
│   ├── callback-organizations.csv
│   ├── callback-numbers.csv
│   ├── requester-spellings.csv
│   └── callback-emails.csv
├── rules/
│   ├── callback-priority.yml
│   ├── vendor-escalation.yml
│   └── after-hours.yml
└── reports/
    ├── daily-routing-summary.md
    └── unresolved-callbacks.md
```

## Organization Alias Registry

The organization alias registry is used by the routing classifier when a callback request references a vendor, partner, internal support group, or customer-facing operations team. Names are stored in display form and normalized downstream by the alias compiler.

| Alias ID | Organization or Team Name | Queue Family | Default Priority | Notes |
|---|---|---:|---:|---|
| ORG-2101 | Glacier Billing | finance-support | P3 | Billing vendor callback queue |
| ORG-2102 | Snowcap Integrations | partner-support | P2 | Integration partner routing |
| ORG-2103 | Riverbend Care | customer-ops | P2 | Regional care desk |
| ORG-2104 | Snowflake Support | data-platform | P1 | Data warehouse vendor support |
| ORG-2105 | Northstar Escalations | enterprise-ops | P1 | Enterprise escalation desk |
| ORG-2106 | Frostline Helpdesk | infrastructure | P3 | Infrastructure helpdesk |
| ORG-2107 | Alpine Account Services | account-support | P2 | Account services callback group |
| ORG-2108 | Cascade Claims | claims-ops | P2 | Claims operations queue |
| ORG-2109 | Meridian Response Team | incident-response | P1 | Incident response callbacks |
| ORG-2110 | Bluebird Customer Care | customer-ops | P3 | General customer care |
| ORG-2111 | Summit Partner Desk | partner-support | P2 | Partner desk callbacks |
| ORG-2112 | Harbor Technical Support | technical-support | P2 | Technical support vendor |
| ORG-2113 | Redwood Service Center | service-center | P3 | Service center routing |
| ORG-2114 | Nimbus Platform Ops | platform-ops | P1 | Platform operations team |
| ORG-2115 | Silverline Dispatch | dispatch | P2 | Dispatch coordination |
| ORG-2116 | Evergreen Member Support | member-support | P3 | Member support callbacks |

### Organization Matching Notes

- Alias matching is case-insensitive after Unicode normalization.
- Queue family assignment is deterministic and does not depend on caller ID.
- Vendor names with seasonal or geographic prefixes remain separate records when they map to different escalation contracts.
- The alias compiler emits `organization_aliases.json` for the callback router.

## Callback Number Registry

Callback numbers are stored in North American hyphenated format for display and audit exports. The telephony adapter converts these values to E.164 during outbound dialing. Numbers in this table are non-production examples reserved for routing tests and documentation.

| Number ID | Callback Number | Region | Route Group | Verification State |
|---|---|---|---|---|
| TEL-4401 | 503-555-0184 | Portland | west-callback | verified |
| TEL-4402 | 503-555-0147 | Portland | west-callback | verified |
| TEL-4403 | 503-555-0198 | Portland | west-callback | pending |
| TEL-4404 | 503-555-0111 | Portland | west-callback | verified |
| TEL-4405 | 503-555-0162 | Portland | west-callback | verified |
| TEL-4406 | 503-555-0129 | Portland | west-callback | verified |
| TEL-4407 | 503-555-0175 | Portland | west-callback | pending |
| TEL-4408 | 503-555-0106 | Portland | west-callback | verified |
| TEL-4409 | 503-555-0133 | Portland | west-callback | verified |
| TEL-4410 | 503-555-0158 | Portland | west-callback | verified |
| TEL-4411 | 503-555-0191 | Portland | west-callback | pending |
| TEL-4412 | 503-555-0124 | Portland | west-callback | verified |
| TEL-4413 | 503-555-0189 | Portland | west-callback | verified |
| TEL-4414 | 503-555-0102 | Portland | west-callback | verified |
| TEL-4415 | 503-555-0167 | Portland | west-callback | verified |
| TEL-4416 | 503-555-0141 | Portland | west-callback | pending |

### Number Handling Rules

- Hyphenated display values are preserved in audit logs.
- Duplicate callback numbers across route groups require a manual ownership note in `callback-numbers.csv`.
- Pending verification numbers are excluded from automated outbound campaigns but remain visible to manual routing staff.
- The route group determines the outbound trunk pool and retry cadence.

## Requester Name Spelling Registry

The requester spelling registry stores letter-by-letter name captures used when the caller provides a spelling for a contact name. These records support transcription review, CRM lookup, and duplicate detection. Values are stored as uppercase letters separated by spaces.

| Spelling ID | Requester Name Spelling | CRM Hint | Confidence Band | Source |
|---|---|---|---|---|
| SPL-7301 | M A R I N K E L L E R | Marin Keller | high | callback intake |
| SPL-7302 | T O B I A S R E N N | Tobias Renn | medium | callback intake |
| SPL-7303 | E L I S A V O R N | Elisa Vorn | high | vendor note |
| SPL-7304 | G A L E N A R D E N | Galen Arden | high | callback intake |
| SPL-7305 | N O R A H V A L E | Norah Vale | medium | callback intake |
| SPL-7306 | C A L E B R O W A N | Caleb Rowan | high | CRM import |
| SPL-7307 | I R I S M A R L O W | Iris Marlow | high | callback intake |
| SPL-7308 | D A R I A S L O A N E | Daria Sloane | medium | vendor note |
| SPL-7309 | O W E N H A R T L E Y | Owen Hartley | high | callback intake |
| SPL-7310 | L E N A P R Y C E | Lena Pryce | medium | callback intake |
| SPL-7311 | V I C T O R H A L E | Victor Hale | high | CRM import |
| SPL-7312 | A M E L I A R O S S | Amelia Ross | high | callback intake |
| SPL-7313 | S I M O N B R A I R | Simon Brair | low | vendor note |
| SPL-7314 | K I R A N D E L L | Kiran Dell | medium | callback intake |
| SPL-7315 | J U N O M E R C E R | Juno Mercer | high | callback intake |
| SPL-7316 | P E T R A L A N E | Petra Lane | medium | CRM import |

### Spelling Normalization

- Spaces between letters are significant in the stored display value.
- The normalization job also creates a compact key without spaces for fuzzy matching.
- Spelling records are not treated as legal names unless confirmed by CRM ownership data.
- Low-confidence spellings remain searchable but do not automatically merge contact records.

## Callback Email Registry

Callback email addresses are used for written follow-up, vendor ticket correlation, and fallback routing when a phone callback cannot be completed. Addresses in this reference use reserved example domains.

| Email ID | Callback Email | Domain Group | Mailbox Type | Status |
|---|---|---|---|---|
| EML-8801 | maya-lin@riverbend.example.com | riverbend.example.com | individual | active |
| EML-8802 | owen-hart@riverbend.example.com | riverbend.example.com | individual | active |
| EML-8803 | support-desk@riverbend.example.com | riverbend.example.com | shared | active |
| EML-8804 | ilan-mori@riverbend.example.com | riverbend.example.com | individual | active |
| EML-8805 | nora-vale@riverbend.example.com | riverbend.example.com | individual | active |
| EML-8806 | callback-queue@riverbend.example.com | riverbend.example.com | shared | active |
| EML-8807 | galen-arden@riverbend.example.com | riverbend.example.com | individual | inactive |
| EML-8808 | lena-pryce@riverbend.example.com | riverbend.example.com | individual | active |
| EML-8809 | vendor-relay@riverbend.example.com | riverbend.example.com | shared | active |
| EML-8810 | iris-marlow@riverbend.example.com | riverbend.example.com | individual | active |
| EML-8811 | caleb-rowan@riverbend.example.com | riverbend.example.com | individual | active |
| EML-8812 | escalation-mail@riverbend.example.com | riverbend.example.com | shared | active |
| EML-8813 | petra-lane@riverbend.example.com | riverbend.example.com | individual | active |
| EML-8814 | simon-brair@riverbend.example.com | riverbend.example.com | individual | inactive |
| EML-8815 | daria-sloane@riverbend.example.com | riverbend.example.com | individual | active |
| EML-8816 | tobias-renn@riverbend.example.com | riverbend.example.com | individual | active |

### Email Routing Rules

- Shared mailboxes are eligible for queue-level notifications.
- Individual mailboxes are eligible for contact-level follow-up only when the CRM contact is active.
- Inactive addresses remain in the registry for historical ticket matching.
- Domain group controls SPF alignment checks in the outbound notification service.

## Callback Instruction Record Shape

The routing service consumes compiled records with the following fields:

```yaml
callback_instruction:
  organization_alias: string
  callback_number: string
  requester_spelling: string
  callback_email: string
  route_group: string
  priority: string
  verification_state: string
```

## Operational Constraints

- The callback router does not infer a requester name from an email local part.
- Organization aliases and requester spellings are maintained independently.
- Phone verification state is evaluated before outbound dialing eligibility.
- Email status is evaluated before written follow-up eligibility.
- Audit exports preserve the original display strings from the registries above.

## Maintenance Cadence

| Artifact | Owner | Cadence | Output |
|---|---|---|---|
| `data/callback-organizations.csv` | routing-data | weekly | organization alias bundle |
| `data/callback-numbers.csv` | telephony-ops | weekly | dialable number bundle |
| `data/requester-spellings.csv` | quality-review | daily | spelling lookup bundle |
| `data/callback-emails.csv` | messaging-ops | weekly | email endpoint bundle |
| `rules/callback-priority.yml` | routing-data | monthly | priority ruleset |
| `rules/vendor-escalation.yml` | vendor-ops | monthly | escalation ruleset |

## Audit Export Columns

```csv
instruction_id,organization_alias,callback_number,requester_spelling,callback_email,route_group,priority,verification_state,email_status,created_at
```

The audit export is append-only and is retained for routing reconciliation, vendor dispute review, and callback completion reporting.
