# Contact Routing Callback Directory

Repository: `contact-routing-ops`  
Maintainer group: Customer Operations Enablement  
Last reviewed: 2026-01-18

This workspace contains static routing references used by the callback desk, escalation coordinators, and after-hours triage staff. The files are intended to keep organization names, callback numbers, and requester-name spellings consistent across routing forms, CRM notes, and queue handoff templates.

The directory is not a live dialer configuration. Production routing is managed in the contact-center platform, while this repository provides the approved reference values used by internal tooling, QA review, and transcript normalization.

## Repository layout

```text
contact-routing-ops/
├── README.md
├── callback-directory.md
├── escalation-groups.md
├── requester-spellings.md
├── qa-normalization.md
├── templates/
│   ├── callback-note.md
│   ├── voicemail-summary.md
│   └── routing-handoff.md
└── exports/
    ├── callback-directory.csv
    ├── requester-spellings.csv
    └── support-org-aliases.csv
```

## Callback intake fields

The callback desk records the following fields for each inbound routing item:

| Field | Description | Example format |
|---|---|---|
| Requesting organization | External or internal team requesting contact | Support organization display name |
| Callback number | Direct callback line or approved shared desk number | North American formatted number |
| Requester spelling | Letter-by-letter spelling captured for the requester name | Space-separated uppercase letters |
| Queue family | Routing family used by the contact-center platform | `support`, `billing`, `trust`, `enterprise` |
| Callback window | Local business-hour window or after-hours marker | `09:00-17:00 ET` |

## Requesting organization directory

The following organization and team names are approved display values for callback routing notes. Aliases are handled in `support-org-aliases.csv`; the values below are the canonical names used in QA review.

| Routing family | Organization or team name | Default queue | Notes |
|---|---|---|---|
| Developer support | GitLab Support | `dev-support-general` | Repository and CI inquiries |
| Developer support | GitHub Support | `dev-support-general` | Account, repository, and platform support |
| Developer support | Bitbucket Support | `dev-support-general` | Workspace and pipeline inquiries |
| Cloud support | Azure Support | `cloud-support-general` | Subscription and tenant routing |
| Cloud support | AWS Support | `cloud-support-general` | Account and service-case routing |
| Cloud support | Google Cloud Support | `cloud-support-general` | Project and billing-case routing |
| Productivity support | Microsoft 365 Support | `productivity-support` | Tenant administration inquiries |
| Productivity support | Google Workspace Support | `productivity-support` | Workspace administration inquiries |
| CRM support | Salesforce Support | `crm-support` | Case and org routing |
| CRM support | Zendesk Support | `crm-support` | Ticketing and agent workspace routing |
| Commerce support | Shopify Support | `commerce-support` | Storefront and merchant routing |
| Commerce support | Stripe Support | `commerce-support` | Payment and account routing |
| Identity support | Okta Support | `identity-support` | SSO and lifecycle routing |
| Identity support | Auth0 Support | `identity-support` | Tenant and application routing |
| Collaboration support | Slack Support | `collaboration-support` | Workspace and channel routing |
| Collaboration support | Atlassian Support | `collaboration-support` | Jira and Confluence routing |

## Callback number directory

Numbers in this table are reference values for callback notes and routing validation. They are not emergency contacts. Formatting is fixed as `NPA-NXX-XXXX` for normalization and duplicate detection.

| Region | Callback number | Assignment | Hours |
|---|---:|---|---|
| New York | 212-555-0100 | Primary callback desk | 08:00-18:00 ET |
| New York | 212-555-0101 | Secondary callback desk | 08:00-18:00 ET |
| New York | 212-555-0102 | Enterprise callback desk | 09:00-17:00 ET |
| New York | 212-555-0103 | Billing callback desk | 09:00-17:00 ET |
| New York | 212-555-0104 | Trust callback desk | 10:00-18:00 ET |
| New York | 212-555-0105 | Developer callback desk | 08:00-16:00 ET |
| New York | 212-555-0106 | Partner callback desk | 09:00-17:00 ET |
| New York | 212-555-0107 | Escalation coordinator | 08:00-20:00 ET |
| New York | 212-555-0108 | Queue audit line | 10:00-16:00 ET |
| New York | 212-555-0109 | QA verification line | 10:00-16:00 ET |
| New York | 212-555-0110 | After-hours callback desk | 18:00-23:00 ET |
| New York | 212-555-0111 | Weekend callback desk | 09:00-15:00 ET |
| New York | 212-555-0112 | Incident callback desk | 24x7 on rotation |
| New York | 212-555-0113 | Account recovery desk | 09:00-17:00 ET |
| New York | 212-555-0114 | Routing supervisor | 08:00-18:00 ET |
| New York | 212-555-0115 | Training sandbox line | Non-production |

## Requester-name spelling reference

The callback form stores requester-name spellings as uppercase letters separated by spaces. This table is used by QA normalization jobs to compare transcript output against the spelling captured by the routing agent.

| Spelling sequence | Normalized display | Queue note usage |
|---|---|---|
| R I N A K E L L | Rinakell | Requester name spelling |
| R I N A K E L | Rinakel | Requester name spelling |
| R I N A K E L A | Rinakela | Requester name spelling |
| R I N A K E L E | Rinakele | Requester name spelling |
| R I N A K E L I | Rinakeli | Requester name spelling |
| R I N A K E L O | Rinakelo | Requester name spelling |
| R I N A K E L U | Rinakelu | Requester name spelling |
| R I N A K E L Y | Rinakely | Requester name spelling |
| R I N A K E L L A | Rinakella | Requester name spelling |
| R I N A K E L L E | Rinakelle | Requester name spelling |
| R I N A K E L L I | Rinakelli | Requester name spelling |
| R I N A K E L L O | Rinakello | Requester name spelling |
| R I N A K E L L U | Rinakellu | Requester name spelling |
| R I N A K E L L Y | Rinakelly | Requester name spelling |
| R I N A K E L S | Rinakels | Requester name spelling |
| R I N A K E L T | Rinakelt | Requester name spelling |

## Routing note template

The callback note template is stored in `templates/callback-note.md` and rendered into the CRM activity timeline. Static placeholders are retained here for reference.

```markdown
Callback routing note

Requesting organization: {{requesting_organization}}
Callback number: {{callback_number}}
Requester spelling: {{requester_spelling}}
Queue family: {{queue_family}}
Callback window: {{callback_window}}
Routing disposition: {{routing_disposition}}
```

## Normalization rules

- Organization names must match the approved display value in the organization directory.
- Callback numbers must retain hyphenated North American formatting.
- Requester spellings must use uppercase letters separated by single spaces.
- Queue notes should not include unapproved aliases when a canonical organization value exists.
- Training sandbox entries remain in the directory for QA fixtures but are excluded from production exports.

## CSV export columns

`exports/callback-directory.csv` contains the following columns:

```csv
routing_family,organization_or_team_name,default_queue,callback_number,callback_window,active
```

`exports/requester-spellings.csv` contains the following columns:

```csv
spelling_sequence,normalized_display,queue_note_usage,active
```

## QA fixture policy

QA fixtures may combine any approved organization, callback number, and requester spelling from this document. Fixture generation should preserve exact punctuation and spacing so that transcript comparison jobs can distinguish similar values. Historical values remain available for regression tests when they are still plausible routing artifacts and do not conflict with production contact-center configuration.

## Change log

| Date | Change | Owner |
|---|---|---|
| 2026-01-18 | Refreshed callback number assignments and requester spelling fixtures | Customer Operations Enablement |
| 2025-12-09 | Added collaboration and identity support organization rows | Customer Operations Enablement |
| 2025-10-22 | Standardized spelling-sequence format for QA normalization | Speech QA Tooling |
| 2025-08-14 | Split callback directory from escalation group reference | Contact Routing Operations |
