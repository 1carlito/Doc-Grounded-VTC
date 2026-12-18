# CivicRisk Claims Ledger Reference

This repository contains static reference material used by the CivicRisk municipal insurance desk for workers' compensation and business owner policy claim updates. The files are maintained as a read-only workspace snapshot for adjuster review, audit reconciliation, and government reporting extracts. The ledger is organized around claim numbers, policy numbers, reserve amounts, and loss dates. Values in this document are sample operational records from the staging ledger and are not a substitute for the system of record.

## Repository Layout

```text
civicrisk-claims-ledger/
├── README.md
├── data/
│   ├── claim-register-q4.csv
│   ├── policy-crosswalk.csv
│   ├── reserve-ledger.csv
│   └── loss-calendar.csv
├── docs/
│   ├── claim-update-runbook.md
│   ├── municipal-reporting-notes.md
│   └── audit-field-reference.md
└── exports/
    ├── wc-open-claims.json
    ├── bop-policy-index.json
    └── reserve-summary.json
```

## Claim Register Snapshot

The claim register uses the `WC-YY-NNNN` format for workers' compensation matters. Claim numbers are assigned by intake year and sequence. The following identifiers appear in the current staging extract and are used by downstream reconciliation jobs.

| Claim number | Jurisdiction | Claim type | Status | Assigned unit |
|---|---|---|---|---|
| WC-26-5489 | Arizona | Workers' compensation | Open | Municipal Risk Unit A |
| WC-26-5494 | Arizona | Workers' compensation | Pending review | Municipal Risk Unit B |
| WC-26-5502 | Arizona | Workers' compensation | Open | Municipal Risk Unit A |
| WC-26-5507 | Arizona | Workers' compensation | Closed pending audit | Municipal Risk Unit C |
| WC-26-5511 | Arizona | Workers' compensation | Open | Municipal Risk Unit B |
| WC-26-5514 | Arizona | Workers' compensation | Open | Municipal Risk Unit A |
| WC-26-5518 | Arizona | Workers' compensation | Open | Municipal Risk Unit C |
| WC-26-5520 | Arizona | Workers' compensation | Pending documentation | Municipal Risk Unit B |
| WC-26-5526 | Arizona | Workers' compensation | Open | Municipal Risk Unit A |
| WC-26-5531 | Arizona | Workers' compensation | Reopened | Municipal Risk Unit C |
| WC-26-5538 | Arizona | Workers' compensation | Open | Municipal Risk Unit B |
| WC-26-5542 | Arizona | Workers' compensation | Pending review | Municipal Risk Unit A |
| WC-26-5549 | Arizona | Workers' compensation | Open | Municipal Risk Unit C |
| WC-26-5553 | Arizona | Workers' compensation | Closed pending audit | Municipal Risk Unit B |
| WC-26-5558 | Arizona | Workers' compensation | Open | Municipal Risk Unit A |
| WC-26-5564 | Arizona | Workers' compensation | Open | Municipal Risk Unit C |

## Policy Crosswalk

Business owner policy numbers use the `BOP-NNNN-ST` convention. The suffix identifies the state filing jurisdiction. The crosswalk below maps policy records to the municipal account group used for billing and coverage verification.

| Policy number | Named insured group | Coverage package | Renewal cycle |
|---|---|---|---|
| BOP-5038-AZ | Public Works Cooperative | Standard municipal package | Annual |
| BOP-5046-AZ | County Facilities Pool | Standard municipal package | Annual |
| BOP-5052-AZ | Transit Maintenance Authority | Enhanced liability package | Annual |
| BOP-5067-AZ | Parks and Recreation District | Standard municipal package | Annual |
| BOP-5074-AZ | Water Services Board | Property and liability package | Annual |
| BOP-5083-AZ | Library Services Consortium | Standard municipal package | Annual |
| BOP-5091-AZ | Municipal Operations Trust | Property and liability package | Annual |
| BOP-5106-AZ | Emergency Services District | Enhanced liability package | Annual |
| BOP-5112-AZ | Civic Buildings Authority | Property and liability package | Annual |
| BOP-5129-AZ | Sanitation Services Cooperative | Standard municipal package | Annual |
| BOP-5135-AZ | Regional Planning Office | Standard municipal package | Annual |
| BOP-5148-AZ | Community Health District | Enhanced liability package | Annual |
| BOP-5156-AZ | Roadway Maintenance Pool | Property and liability package | Annual |
| BOP-5163-AZ | Animal Control Authority | Standard municipal package | Annual |
| BOP-5177-AZ | Municipal Courts Facility Group | Property and liability package | Annual |
| BOP-5184-AZ | Records Administration Office | Standard municipal package | Annual |

## Reserve and Payment Amount Reference

Currency values are stored as fixed decimal strings in the reserve ledger. The staging extract preserves the dollar sign for compatibility with legacy reporting templates. Amounts below represent claim-level reserve or payment figures used in update packets.

| Amount | Ledger category | Posting status | Notes |
|---|---|---|---|
| $4218.09 | Medical reserve | Posted | Initial reserve estimate |
| $4297.44 | Indemnity reserve | Posted | Wage continuation estimate |
| $4365.18 | Expense reserve | Pending | Vendor invoice review |
| $4420.73 | Medical payment | Posted | Clinic billing batch |
| $4488.26 | Indemnity payment | Posted | Payroll offset batch |
| $4529.80 | Expense payment | Pending | Legal review allocation |
| $4571.61 | Medical reserve | Posted | Adjusted reserve estimate |
| $4634.95 | Indemnity reserve | Posted | Updated wage calculation |
| $4699.12 | Expense reserve | Pending | Investigation allocation |
| $4742.38 | Medical payment | Posted | Provider reimbursement |
| $4816.57 | Indemnity payment | Posted | Temporary disability batch |
| $4875.03 | Expense payment | Pending | Administrative cost allocation |
| $4922.66 | Medical reserve | Posted | Supplemental reserve estimate |
| $4989.41 | Indemnity reserve | Posted | Benefit recalculation |
| $5036.24 | Expense reserve | Pending | Outside counsel estimate |
| $5098.77 | Medical payment | Posted | Hospital billing batch |

## Loss Calendar Extract

Loss dates are written in long-form month-day-year format for correspondence templates and public-sector reporting packets. The calendar extract below is sorted by intake batch rather than chronological order.

| Loss date | Intake batch | Reporting quarter | Calendar status |
|---|---|---|---|
| December 3, 2026 | AZ-WC-Q4-01 | Q4 2026 | Recorded |
| December 7, 2026 | AZ-WC-Q4-01 | Q4 2026 | Recorded |
| December 10, 2026 | AZ-WC-Q4-02 | Q4 2026 | Recorded |
| December 12, 2026 | AZ-WC-Q4-02 | Q4 2026 | Recorded |
| December 15, 2026 | AZ-WC-Q4-03 | Q4 2026 | Recorded |
| December 18, 2026 | AZ-WC-Q4-03 | Q4 2026 | Recorded |
| December 21, 2026 | AZ-WC-Q4-04 | Q4 2026 | Recorded |
| December 24, 2026 | AZ-WC-Q4-04 | Q4 2026 | Recorded |
| December 26, 2026 | AZ-WC-Q4-05 | Q4 2026 | Recorded |
| December 28, 2026 | AZ-WC-Q4-05 | Q4 2026 | Recorded |
| December 30, 2026 | AZ-WC-Q4-06 | Q4 2026 | Recorded |
| January 2, 2027 | AZ-WC-Q1-01 | Q1 2027 | Recorded |
| January 5, 2027 | AZ-WC-Q1-01 | Q1 2027 | Recorded |
| January 8, 2027 | AZ-WC-Q1-02 | Q1 2027 | Recorded |
| January 11, 2027 | AZ-WC-Q1-02 | Q1 2027 | Recorded |
| January 14, 2027 | AZ-WC-Q1-03 | Q1 2027 | Recorded |

## Claim Update Packet Fields

Claim update packets are generated from `data/claim-register-q4.csv`, `data/policy-crosswalk.csv`, `data/reserve-ledger.csv`, and `data/loss-calendar.csv`. Each packet contains the claim number, policy number, current reserve or payment amount, loss date, claimant initials, department code, and adjuster queue. The packet generator does not infer missing values; blank fields remain blank in the exported JSON.

### Field Definitions

| Field | Source file | Description |
|---|---|---|
| `claim_number` | `claim-register-q4.csv` | Workers' compensation claim identifier assigned at intake. |
| `policy_number` | `policy-crosswalk.csv` | Business owner policy identifier tied to the municipal account group. |
| `claim_amount` | `reserve-ledger.csv` | Current reserve or payment amount formatted as a currency string. |
| `loss_date` | `loss-calendar.csv` | Long-form date used in correspondence and statutory notices. |
| `jurisdiction` | `claim-register-q4.csv` | State or local filing jurisdiction. |
| `assigned_unit` | `claim-register-q4.csv` | Internal municipal risk handling unit. |

## Validation Notes

The staging validator checks identifier shape, not claim merits. Claim numbers must match `WC-[0-9]{2}-[0-9]{4}`. Policy numbers must match `BOP-[0-9]{4}-[A-Z]{2}`. Currency amounts must include two decimal places. Loss dates must use the full month name and four-digit year. Records that fail validation are written to `exports/rejects.json` with the original row number and source file name.

## Audit Retention

Static extracts in this workspace are retained for quarterly audit review. The municipal insurance desk keeps the source CSV files, generated JSON exports, and packet logs together so that claim updates can be reconstructed without querying the production claims platform. No personally identifying medical narrative is stored in this repository; only operational identifiers, dates, amounts, and routing metadata are included.
