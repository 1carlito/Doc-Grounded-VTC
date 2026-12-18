# Payroll Adjustment Workspace Reference

This repository contains static reference material for payroll adjustment intake, timeclock reconciliation, and payroll-code mapping used by the Finance Billing operations team. The workspace is organized around weekly timeclock exports, adjustment ledgers, and employee identity normalization notes. Files in this repository are treated as source artifacts for review and audit packaging; generated payroll-system imports are stored outside this tree.

## Repository Layout

```text
payroll-adjustments/
├── README.md
├── config/
│   ├── payroll_codes.md
│   ├── adjustment_reasons.yml
│   └── employee_aliases.md
├── timeclock/
│   ├── week_18.tsv
│   ├── week_19.tsv
│   ├── week_20.tsv
│   ├── week_21.tsv
│   ├── week_22.tsv
│   ├── week_23.tsv
│   ├── week_24.tsv
│   ├── week_25.tsv
│   ├── week_26.tsv
│   ├── week_27.tsv
│   ├── week_28.tsv
│   ├── week_29.tsv
│   ├── week_30.tsv
│   ├── week_31.tsv
│   ├── week_32.tsv
│   └── week_33.tsv
├── adjustments/
│   ├── payroll_adjustments_2024_q2.csv
│   ├── payroll_adjustments_2024_q3.csv
│   └── manual_review_queue.csv
└── exports/
    ├── preview/
    └── archive/
```

## Weekly Timeclock Source Files

The `timeclock/` directory stores tab-separated exports from the timekeeping system. Each file represents one payroll week and uses the same column order: `employee_id`, `legal_name`, `work_date`, `clock_in`, `clock_out`, `job_code`, `department`, `hours_regular`, `hours_overtime`, `approval_status`, and `source_note`.

| File path | Payroll week | Source system | Notes |
|---|---:|---|---|
| `timeclock/week_18.tsv` | 18 | Kronos export | Prior-period comparison file |
| `timeclock/week_19.tsv` | 19 | Kronos export | Prior-period comparison file |
| `timeclock/week_20.tsv` | 20 | Kronos export | Prior-period comparison file |
| `timeclock/week_21.tsv` | 21 | Kronos export | Prior-period comparison file |
| `timeclock/week_22.tsv` | 22 | Kronos export | Active adjustment review file |
| `timeclock/week_23.tsv` | 23 | Kronos export | Subsequent-period comparison file |
| `timeclock/week_24.tsv` | 24 | Kronos export | Subsequent-period comparison file |
| `timeclock/week_25.tsv` | 25 | Kronos export | Subsequent-period comparison file |
| `timeclock/week_26.tsv` | 26 | Kronos export | Subsequent-period comparison file |
| `timeclock/week_27.tsv` | 27 | Kronos export | Subsequent-period comparison file |
| `timeclock/week_28.tsv` | 28 | Kronos export | Subsequent-period comparison file |
| `timeclock/week_29.tsv` | 29 | Kronos export | Subsequent-period comparison file |
| `timeclock/week_30.tsv` | 30 | Kronos export | Subsequent-period comparison file |
| `timeclock/week_31.tsv` | 31 | Kronos export | Subsequent-period comparison file |
| `timeclock/week_32.tsv` | 32 | Kronos export | Subsequent-period comparison file |
| `timeclock/week_33.tsv` | 33 | Kronos export | Subsequent-period comparison file |

Timeclock files are immutable once attached to an adjustment packet. Corrections are represented in the adjustment ledger rather than by editing the original export. If a vendor reissues a weekly export, the replacement is stored in the archive with a dated suffix and referenced from the ledger note.

## Payroll Code Reference

Payroll codes are maintained in `config/payroll_codes.md` and mirrored in the payroll platform. Codes in this table are used for adjustment classification, wage-rule review, and downstream billing allocation. The code value is stored exactly as shown.

| Code | Category | Description | Adjustment handling |
|---|---|---|---|
| REG | Earnings | Regular paid hours | Standard taxable wages |
| OT | Earnings | Overtime paid hours | Overtime premium validation required |
| DT | Earnings | Double-time paid hours | Manager approval required |
| PTO | Paid leave | Paid time off | Balance validation required |
| SICK | Paid leave | Sick leave | Jurisdictional accrual validation |
| HOL | Paid leave | Holiday pay | Calendar eligibility validation |
| BEREAV | Paid leave | Bereavement leave | HR case reference retained |
| JURY | Paid leave | Jury duty leave | Civic-duty documentation retained |
| FLSA | Compliance | Fair Labor Standards Act adjustment | Wage-rule review retained with packet |
| SHIFT | Differential | Shift differential | Shift schedule cross-check required |
| BONUS | Supplemental | Bonus payment | Supplemental tax treatment |
| COMM | Supplemental | Commission payment | Sales ledger tie-out required |
| RETRO | Correction | Retroactive wage correction | Prior-period reference required |
| MEAL | Compliance | Meal-period premium | State rule validation required |
| TRAVEL | Reimbursement | Travel reimbursement | Non-wage reimbursement review |
| TRAIN | Earnings | Training hours | Training roster validation |

## Employee Name Spelling Registry

The employee alias registry is used when a timeclock export, HRIS profile, or adjustment note contains a name variant that must be normalized before payroll import. Spelled sequences are retained for auditability when a name was confirmed through an identity-verification workflow. The sequence field is not a phonetic key; it is a literal spelling record.

| Employee ID | Display name | Spelled sequence | Registry status |
|---|---|---|---|
| E-1042 | Nico Bex | N I C O B E X | Active |
| E-1043 | Nia Cole | N I A C O L E | Active |
| E-1044 | Nora Bell | N O R A B E L L | Active |
| E-1045 | Noel Beck | N O E L B E C K | Active |
| E-1046 | Nina Box | N I N A B O X | Active |
| E-1047 | Niko Becks | N I K O B E C K S | Review |
| E-1048 | Nico Beck | N I C O B E C K | Active |
| E-1049 | Nica Bex | N I C A B E X | Review |
| E-1050 | Niko Bex | N I K O B E X | Active |
| E-1051 | Nico Rex | N I C O R E X | Active |
| E-1052 | Nico Box | N I C O B O X | Active |
| E-1053 | Nica Beck | N I C A B E C K | Active |
| E-1054 | Niko Bell | N I K O B E L L | Active |
| E-1055 | Nia Bex | N I A B E X | Active |
| E-1056 | Nico Bel | N I C O B E L | Review |
| E-1057 | Niko Rex | N I K O R E X | Active |

## Adjustment Ledger Conventions

Adjustment rows are stored in CSV format under `adjustments/`. Each row represents a single payroll-impacting correction. The ledger schema is:

```text
adjustment_id,employee_id,employee_display_name,payroll_week,source_file,payroll_code,adjustment_hours,adjustment_amount,reason_code,approver,review_status,packet_note
```

The `source_file` value references a file from `timeclock/`. The `payroll_code` value references the payroll code table. The `employee_display_name` value should match the employee alias registry after normalization. The `packet_note` field may include a short explanation, but supporting documentation is stored in the payroll case-management system rather than embedded in the CSV.

## Review Status Values

| Status | Meaning | Export behavior |
|---|---|---|
| `draft` | Row is incomplete or awaiting source validation | Excluded from export |
| `ready_for_review` | Row has source file, code, and employee mapping | Included in preview only |
| `approved` | Finance and payroll approvals are complete | Included in final export |
| `blocked` | Row has a known dependency or unresolved discrepancy | Excluded from export |
| `voided` | Row was superseded or entered in error | Excluded from export |

## Static Validation Notes

Validation checks compare adjustment rows against the weekly timeclock source, payroll-code reference, and employee alias registry. A row is considered structurally valid when the source file exists, the payroll code is recognized, the employee identifier is present in the registry, and the adjustment amount is numeric. Business approval remains separate from structural validation.

Common validation findings include missing source files, payroll codes not present in the reference table, employee names that differ from the registry, negative hours without a correction reason, and adjustment amounts that do not match the expected rate calculation. Findings are recorded in `adjustments/manual_review_queue.csv` with the adjustment identifier and a short reason code.

## Export Packet Contents

A complete payroll adjustment packet contains the approved adjustment ledger, the referenced weekly timeclock export, the payroll-code reference snapshot, and the employee alias registry snapshot. Archive packets are named by payroll cycle and stored outside this repository after final payroll submission. The repository retains only the working source files and static references needed to reproduce the packet contents.
