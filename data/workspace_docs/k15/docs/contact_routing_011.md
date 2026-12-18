# Kinley Contact Routing Handoff Directory

Static reference for case ownership, warm-transfer routing, and office location metadata used by the Kinley support operations workspace. This document is maintained as a repository artifact for routing configuration reviews, CRM enrichment checks, and after-hours escalation mapping. Entries are grouped by the same field type used in the contact-routing import templates.

## Repository Context

```text
contact-routing/
├── README.md
├── config/
│   ├── handoff-directory.md
│   ├── routing-queues.yml
│   ├── escalation-windows.yml
│   └── crm-field-map.yml
├── data/
│   ├── owners.csv
│   ├── owner-phones.csv
│   ├── owner-emails.csv
│   ├── owner-extensions.csv
│   └── office-addresses.csv
└── scripts/
    ├── validate-directory.ts
    ├── sync-crm-owners.ts
    └── export-handoff-pack.ts
```

## Case Handoff Owner Name Spellings

The following owner-name spellings are stored as spaced character sequences for transcription QA, IVR confirmation prompts, and CRM duplicate-resolution notes. The values are intentionally preserved in the same format as the routing import.

| Queue | Owner spelling | Coverage note |
|---|---|---|
| billing-retention | L I N A P A R K | West region retention cases |
| claims-review | T A R A N G U Y E N | Claims review overflow |
| enterprise-care | M I L O S H A W | Enterprise care handoffs |
| onboarding | A V A C H E N | New account onboarding |
| renewals | O M A R E I D | Renewal case ownership |
| technical-care | N O A H K I M | Technical care escalation |
| partner-support | E L I R O S S | Partner support queue |
| compliance | S A R A H L E E | Compliance review cases |
| field-service | J U N E H A R T | Field service dispatch |
| priority-care | R I T A M O R A N | Priority care handoffs |
| account-save | D A N A F O X | Account save queue |
| warranty | P A U L I V E R S | Warranty review cases |
| migration | K I R A S T O N E | Migration assistance |
| fraud-review | B E N O T I S | Fraud review ownership |
| concierge | M A Y A B R O O K S | Concierge routing |
| service-recovery | C A L E B W E S T | Service recovery cases |

## Owner Phone Numbers

Phone numbers below are the direct callback numbers used in the handoff packet. They are not customer-facing IVR numbers and should remain aligned with `data/owner-phones.csv`.

| Region | Direct phone | Routing use |
|---|---:|---|
| Northwest | 628-555-0101 | General owner callback |
| Northwest | 628-555-0102 | Billing owner callback |
| Northwest | 628-555-0103 | Claims owner callback |
| Northwest | 628-555-0104 | Enterprise owner callback |
| Northwest | 628-555-0105 | Onboarding owner callback |
| Northwest | 628-555-0106 | Technical owner callback |
| Northwest | 628-555-0107 | Partner owner callback |
| Northwest | 628-555-0108 | Compliance owner callback |
| Northwest | 628-555-0109 | Renewal owner callback |
| Northwest | 628-555-0110 | Field service owner callback |
| Northwest | 628-555-0111 | Priority care owner callback |
| Northwest | 628-555-0112 | Account save owner callback |
| Northwest | 628-555-0113 | Warranty owner callback |
| Northwest | 628-555-0114 | Migration owner callback |
| Northwest | 628-555-0115 | Fraud review owner callback |
| Northwest | 628-555-0116 | Concierge owner callback |

## Owner Email Addresses

Email aliases are used by the CRM handoff composer and by the routing audit export. Plus-addressing is retained because downstream filters use the tag after the plus sign to classify handoff traffic.

| Alias group | Email address | Notes |
|---|---|---|
| handoff | lina.park+handoff@kinley.example.org | Retention handoff alias |
| handoff | tara.nguyen+handoff@kinley.example.org | Claims handoff alias |
| handoff | milo.shaw+handoff@kinley.example.org | Enterprise handoff alias |
| handoff | ava.chen+handoff@kinley.example.org | Onboarding handoff alias |
| handoff | noah.kim+handoff@kinley.example.org | Technical handoff alias |
| handoff | eli.ross+handoff@kinley.example.org | Partner handoff alias |
| handoff | sarah.lee+handoff@kinley.example.org | Compliance handoff alias |
| handoff | oma.reid+handoff@kinley.example.org | Renewal handoff alias |
| handoff | june.hart+handoff@kinley.example.org | Field service handoff alias |
| handoff | rita.moran+handoff@kinley.example.org | Priority care handoff alias |
| handoff | dana.fox+handoff@kinley.example.org | Account save handoff alias |
| handoff | paul.ivers+handoff@kinley.example.org | Warranty handoff alias |
| handoff | kira.stone+handoff@kinley.example.org | Migration handoff alias |
| handoff | ben.otis+handoff@kinley.example.org | Fraud review handoff alias |
| handoff | maya.brooks+handoff@kinley.example.org | Concierge handoff alias |
| handoff | caleb.west+handoff@kinley.example.org | Service recovery handoff alias |

## Phone Extensions

Extensions are stored without separators to match the telephony adapter payload. The same values appear in the agent desktop profile and the warm-transfer directory.

| Desk group | Extension | Description |
|---|---|---|
| owner-desk | ext101 | Retention desk |
| owner-desk | ext102 | Billing desk |
| owner-desk | ext103 | Claims desk |
| owner-desk | ext104 | Enterprise desk |
| owner-desk | ext105 | Onboarding desk |
| owner-desk | ext106 | Technical desk |
| owner-desk | ext107 | Partner desk |
| owner-desk | ext108 | Compliance desk |
| owner-desk | ext109 | Field service desk |
| owner-desk | ext110 | Priority care desk |
| owner-desk | ext111 | Account save desk |
| owner-desk | ext112 | Warranty desk |
| owner-desk | ext113 | Migration desk |
| owner-desk | ext114 | Fraud review desk |
| owner-desk | ext115 | Concierge desk |
| owner-desk | ext118 | Renewal desk |

## Office Address Directory

Office addresses are used for case handoff letters, regional compliance notices, and CRM owner-location enrichment. Suite numbers are part of the canonical address string and should remain in the same line as the street address.

| Office code | Postal address | Function |
|---|---|---|
| SEA-201 | 1204 Alder Street, Suite 210, Seattle, WA 98101 | Billing operations |
| SEA-214 | 1418 Pinecrest Avenue, Suite 214, Seattle, WA 98101 | Claims review |
| SEA-226 | 1550 Harbor Lane, Suite 226, Seattle, WA 98101 | Enterprise care |
| SEA-240 | 1622 Rainier Court, Suite 240, Seattle, WA 98101 | Onboarding |
| SEA-252 | 1746 Madison Way, Suite 252, Seattle, WA 98101 | Technical care |
| SEA-268 | 1810 Cedarbrook Road, Suite 268, Seattle, WA 98101 | Partner support |
| SEA-305 | 1892 Elmwick Drive, Suite 305, Seattle, WA 98101 | Renewal ownership |
| SEA-318 | 1936 Summit Avenue, Suite 318, Seattle, WA 98101 | Compliance |
| SEA-330 | 2048 Bellview Place, Suite 330, Seattle, WA 98101 | Field service |
| SEA-342 | 2160 Mercer Street, Suite 342, Seattle, WA 98101 | Priority care |
| SEA-356 | 2284 Olive Way, Suite 356, Seattle, WA 98101 | Account save |
| SEA-370 | 2398 Union Street, Suite 370, Seattle, WA 98101 | Warranty |
| SEA-384 | 2472 Denny Avenue, Suite 384, Seattle, WA 98101 | Migration |
| SEA-398 | 2586 Lenora Street, Suite 398, Seattle, WA 98101 | Fraud review |
| SEA-412 | 2690 Boren Avenue, Suite 412, Seattle, WA 98101 | Concierge |
| SEA-426 | 2804 Fairview Road, Suite 426, Seattle, WA 98101 | Service recovery |

## Import Field Mapping

```yaml
handoff_owner:
  spelling_field: owner_spelled_sequence
  phone_field: owner_direct_phone
  email_field: owner_handoff_email
  extension_field: owner_phone_extension
  office_field: owner_postal_address

validation:
  phone_pattern: "^[0-9]{3}-555-[0-9]{4}$"
  extension_pattern: "^ext[0-9]{3}$"
  email_domain: "kinley.example.org"
  address_region: "Seattle, WA 98101"
```

## Operational Notes

- The handoff directory is treated as static reference data during routing simulations.
- CRM exports preserve owner spelling, phone, email, extension, and office address as independent fields.
- Address normalization does not remove suite numbers from Seattle office records.
- Email aliases with `+handoff` are routed through the case ownership mailbox policy.
- Extension values are synchronized to the telephony adapter as opaque strings rather than numeric IDs.

## Change Log

| Date | Change |
|---|---|
| 2026-01-08 | Added service recovery owner row to static directory. |
| 2026-01-15 | Reconciled Seattle suite numbers with facilities export. |
| 2026-02-02 | Updated handoff alias notes for CRM composer. |
| 2026-02-19 | Confirmed extension formatting for telephony adapter import. |
