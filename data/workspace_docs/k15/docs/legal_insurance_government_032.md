# CivicSure Claim Update Reference

This workspace contains static reference material used by the CivicSure public-sector insurance operations team for claim update intake, policy verification, reserve review, and loss-date reconciliation. The records below are representative of the claim ledger snapshot exported from the government risk pool administration system for the 2026 business interruption and cyber liability programs.

## Repository Layout

```text
civicsure-claims/
├── README.md
├── data/
│   ├── claim-ledger-q1-2026.csv
│   ├── policy-crosswalk-cyber.csv
│   ├── reserve-review-sample.csv
│   └── loss-date-calendar.md
├── docs/
│   ├── claim-update-runbook.md
│   ├── adjuster-notes-template.md
│   └── government-risk-pool-glossary.md
└── exports/
    ├── daily-claim-status.json
    └── monthly-policy-summary.json
```

## Claim Number Ledger

Claim numbers in this program use the `BI-YYYY-NNNN` format for business interruption matters. The following ledger excerpt is used for matching claim update messages to existing records. Status values reflect the last nightly export and are not a substitute for the system of record.

| Claim number | Program | Jurisdiction | Current status | Assigned unit |
|---|---|---|---|---|
| BI-2026-1176 | Business interruption | County services | Open | Public entity claims |
| BI-2026-1177 | Business interruption | Municipal utilities | Pending review | Public entity claims |
| BI-2026-1178 | Business interruption | Transit authority | Open | Complex loss |
| BI-2026-1179 | Business interruption | School district | Documentation pending | Education pool |
| BI-2026-1180 | Business interruption | County services | Open | Public entity claims |
| BI-2026-1181 | Business interruption | Municipal utilities | Reserve review | Complex loss |
| BI-2026-1182 | Business interruption | State agency | Open | Government programs |
| BI-2026-1183 | Business interruption | Water district | Pending review | Public entity claims |
| BI-2026-1184 | Business interruption | Housing authority | Open | Government programs |
| BI-2026-1185 | Business interruption | County services | Documentation pending | Public entity claims |
| BI-2026-1186 | Business interruption | Transit authority | Open | Complex loss |
| BI-2026-1187 | Business interruption | Municipal utilities | Reserve review | Complex loss |
| BI-2026-1188 | Business interruption | School district | Open | Education pool |
| BI-2026-1189 | Business interruption | State agency | Pending review | Government programs |
| BI-2026-1190 | Business interruption | County services | Open | Public entity claims |
| BI-2026-1191 | Business interruption | Water district | Documentation pending | Public entity claims |

## Policy Crosswalk

Cyber liability policy numbers use the `CYB-NNNN-X` pattern. The suffix identifies the underwriting series and endorsement bundle. The crosswalk below is maintained for claim update routing when a claim references a policy number rather than a claim number.

| Policy number | Named insured category | Coverage line | Effective term | Servicing office |
|---|---|---|---|---|
| CYB-4388-A | County government | Cyber liability | 2025-2026 | North region |
| CYB-4389-B | Municipal authority | Cyber liability | 2025-2026 | Central region |
| CYB-4390-C | School district | Cyber liability | 2025-2026 | Education desk |
| CYB-4391-D | Transit agency | Cyber liability | 2025-2026 | Metro desk |
| CYB-4392-E | Water district | Cyber liability | 2025-2026 | North region |
| CYB-4393-F | Housing authority | Cyber liability | 2025-2026 | Central region |
| CYB-4394-G | State commission | Cyber liability | 2025-2026 | State desk |
| CYB-4395-H | County government | Cyber liability | 2025-2026 | North region |
| CYB-4396-J | Municipal authority | Cyber liability | 2025-2026 | Central region |
| CYB-4397-K | School district | Cyber liability | 2025-2026 | Education desk |
| CYB-4398-L | Transit agency | Cyber liability | 2025-2026 | Metro desk |
| CYB-4399-M | Water district | Cyber liability | 2025-2026 | North region |
| CYB-4400-N | Housing authority | Cyber liability | 2025-2026 | Central region |
| CYB-4401-P | State commission | Cyber liability | 2025-2026 | State desk |
| CYB-4402-Q | County government | Cyber liability | 2025-2026 | North region |
| CYB-4403-R | Municipal authority | Cyber liability | 2025-2026 | Central region |

## Reserve and Claim Amount Reference

Amounts are stored as currency strings in the intake export because downstream reconciliation compares the literal value from the update note with the reserve worksheet. The following sample values appear in the reserve review fixture for claim update testing.

| Amount | Reserve category | Review band | Notes code |
|---|---|---|---|
| $41899.10 | Business income | Standard | BI-STD |
| $41902.75 | Extra expense | Standard | EE-STD |
| $41905.00 | Business income | Supervisor | BI-SUP |
| $41908.33 | Civil authority | Standard | CA-STD |
| $41910.25 | Extra expense | Supervisor | EE-SUP |
| $41912.80 | Business income | Standard | BI-STD |
| $41914.42 | Business income | Supervisor | BI-SUP |
| $41916.05 | Civil authority | Standard | CA-STD |
| $41918.90 | Extra expense | Standard | EE-STD |
| $41921.11 | Business income | Supervisor | BI-SUP |
| $41924.64 | Civil authority | Supervisor | CA-SUP |
| $41927.30 | Extra expense | Standard | EE-STD |
| $41930.00 | Business income | Standard | BI-STD |
| $41933.58 | Civil authority | Supervisor | CA-SUP |
| $41936.72 | Extra expense | Supervisor | EE-SUP |
| $41939.99 | Business income | Standard | BI-STD |

## Loss Date Calendar

Loss dates are normalized to long-form month names in the claim update index. The calendar below covers the December 2025 incident window used by the public-sector cyber and business interruption programs.

| Loss date | Incident window | Calendar status | Intake bucket |
|---|---|---|---|
| December 1, 2025 | Week 49 | Business day | Early December |
| December 2, 2025 | Week 49 | Business day | Early December |
| December 3, 2025 | Week 49 | Business day | Early December |
| December 4, 2025 | Week 49 | Business day | Early December |
| December 5, 2025 | Week 49 | Business day | Early December |
| December 6, 2025 | Week 49 | Weekend | Early December |
| December 7, 2025 | Week 49 | Weekend | Early December |
| December 8, 2025 | Week 50 | Business day | Mid December |
| December 9, 2025 | Week 50 | Business day | Mid December |
| December 10, 2025 | Week 50 | Business day | Mid December |
| December 11, 2025 | Week 50 | Business day | Mid December |
| December 12, 2025 | Week 50 | Business day | Mid December |
| December 13, 2025 | Week 50 | Weekend | Mid December |
| December 14, 2025 | Week 50 | Weekend | Mid December |
| December 15, 2025 | Week 51 | Business day | Mid December |
| December 16, 2025 | Week 51 | Business day | Mid December |

## Claim Update Field Map

| Field | Source | Storage format | Validation note |
|---|---|---|---|
| claim_number | Claim ledger | String | Must match an existing `BI-YYYY-NNNN` record for business interruption updates. |
| policy_number | Policy crosswalk | String | Must match an active cyber liability policy when the update references coverage. |
| claim_amount | Reserve worksheet | Currency string | Stored with dollar sign and two decimal places. |
| loss_date | Loss date calendar | Long-form date | Month name, day, comma, and four-digit year. |
| update_status | Intake note | String | Mapped to open, pending review, documentation pending, reserve review, or closed. |
| assigned_unit | Claim ledger | String | Used for routing and workload reporting. |

## Static Validation Notes

- Claim update fixtures are intentionally narrow and use adjacent identifiers to test transcription and matching accuracy.
- Policy records in this workspace are sample crosswalk entries and do not contain personally identifiable information.
- Currency values are literal strings in the fixture to preserve formatting during import and export comparisons.
- Loss dates are represented in long-form English to match the claim administration interface.
- The nightly export process treats claim number, policy number, claim amount, and loss date as independent fields even when they appear in the same update note.

## Example JSON Shape

```json
{
  "claim_number": "BI-2026-1188",
  "policy_number": "CYB-4397-K",
  "claim_amount": "$41921.11",
  "loss_date": "December 10, 2025",
  "update_status": "Open",
  "assigned_unit": "Education pool"
}
```

## Operational Ownership

The CivicSure public entity claims team owns the claim ledger and reserve worksheet. The underwriting operations team owns the policy crosswalk. Calendar normalization is maintained by the data quality group for the government risk pool administration platform.
