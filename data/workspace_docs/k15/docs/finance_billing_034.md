# Payroll Adjustment Ledger Reference

Repository: `finance-billing/payroll-adjustments`

This workspace contains static reference material used by Payroll Operations, Billing Reconciliation, and Finance Controls for off-cycle payroll adjustments. The files in this repository are not the system of record; they mirror approved case metadata exported from the payroll case queue and the billing adjustment ledger. Amounts shown in examples are retained for reconciliation testing, audit sampling, and report formatting validation.

## Directory Layout

```text
payroll-adjustments/
├── README.md
├── controls/
│   ├── approval-matrix.md
│   ├── deduction-codes.md
│   └── overtime-adjustment-policy.md
├── exports/
│   ├── employee-adjustment-sample.csv
│   ├── payroll-case-sample.csv
│   └── gross-deduction-crosswalk.csv
├── ledgers/
│   ├── fy26-q1-adjustments.md
│   ├── fy26-q2-adjustments.md
│   └── fy26-q3-adjustments.md
└── reports/
    ├── adjustment-aging.md
    ├── billing-offsets.md
    └── payroll-exception-summary.md
```

## Employee Adjustment Sample

The following employee identifiers are representative records used in payroll adjustment validation. Each identifier follows the same employee record format used by the payroll export feed. The table is sorted by department batch rather than by employee number.

| Employee ID | Department Batch | Adjustment Category | Status |
|---|---:|---|---|
| EID-74-2168 | 7402 | overtime correction | reviewed |
| EID-74-2171 | 7402 | shift differential | reviewed |
| EID-74-2174 | 7402 | retro allowance | pending |
| EID-74-2177 | 7403 | overtime correction | approved |
| EID-74-2180 | 7403 | meal premium | reviewed |
| EID-74-2183 | 7403 | deduction reversal | approved |
| EID-74-2186 | 7404 | retro allowance | pending |
| EID-74-2189 | 7404 | overtime correction | approved |
| EID-74-2192 | 7404 | shift differential | reviewed |
| EID-74-2195 | 7405 | deduction reversal | reviewed |
| EID-74-2198 | 7405 | overtime correction | pending |
| EID-74-2201 | 7405 | meal premium | approved |
| EID-74-2204 | 7406 | retro allowance | reviewed |
| EID-74-2207 | 7406 | shift differential | approved |
| EID-74-2210 | 7406 | overtime correction | reviewed |
| EID-74-2213 | 7407 | deduction reversal | pending |

## Payroll Case Register

Payroll case references are assigned by the case intake service when an adjustment is routed to Finance Billing. The `PAY-OT` prefix is reserved for overtime-related payroll cases. These references appear in the adjustment ledger, approval notes, and billing offset reports.

| Payroll Case | Intake Queue | Pay Period | Control Result |
|---|---|---|---|
| PAY-OT-26-684 | overtime-review | 2026-P03 | matched |
| PAY-OT-26-687 | overtime-review | 2026-P03 | matched |
| PAY-OT-26-690 | overtime-review | 2026-P03 | exception |
| PAY-OT-26-693 | overtime-review | 2026-P04 | matched |
| PAY-OT-26-696 | overtime-review | 2026-P04 | matched |
| PAY-OT-26-699 | overtime-review | 2026-P04 | pending |
| PAY-OT-26-702 | overtime-review | 2026-P05 | matched |
| PAY-OT-26-705 | overtime-review | 2026-P05 | exception |
| PAY-OT-26-708 | overtime-review | 2026-P05 | matched |
| PAY-OT-26-711 | overtime-review | 2026-P06 | approved |
| PAY-OT-26-714 | overtime-review | 2026-P06 | matched |
| PAY-OT-26-717 | overtime-review | 2026-P06 | pending |
| PAY-OT-26-720 | overtime-review | 2026-P07 | matched |
| PAY-OT-26-723 | overtime-review | 2026-P07 | exception |
| PAY-OT-26-726 | overtime-review | 2026-P07 | matched |
| PAY-OT-26-729 | overtime-review | 2026-P08 | pending |

## Gross Pay Validation Amounts

Gross pay values below are used by report fixtures and reconciliation snapshots. They represent approved gross adjustment amounts before deductions, offsets, or employer-side accruals. Formatting is intentionally fixed to two decimal places for export compatibility.

| Gross Pay Amount | Source Column | Ledger Use | Variance Band |
|---:|---|---|---:|
| $987.16 | gross_adjustment | overtime ledger | $0.00 |
| $994.28 | gross_adjustment | overtime ledger | $0.00 |
| $1002.35 | gross_adjustment | overtime ledger | $0.00 |
| $1008.90 | gross_adjustment | overtime ledger | $0.00 |
| $1015.44 | gross_adjustment | overtime ledger | $0.00 |
| $1022.18 | gross_adjustment | overtime ledger | $0.00 |
| $1029.63 | gross_adjustment | overtime ledger | $0.00 |
| $1036.77 | gross_adjustment | overtime ledger | $0.00 |
| $1044.09 | gross_adjustment | overtime ledger | $0.00 |
| $1051.41 | gross_adjustment | overtime ledger | $0.00 |
| $1058.86 | gross_adjustment | overtime ledger | $0.00 |
| $1066.20 | gross_adjustment | overtime ledger | $0.00 |
| $1073.55 | gross_adjustment | overtime ledger | $0.00 |
| $1081.02 | gross_adjustment | overtime ledger | $0.00 |
| $1088.47 | gross_adjustment | overtime ledger | $0.00 |
| $1095.91 | gross_adjustment | overtime ledger | $0.00 |

## Deduction Validation Amounts

Deduction amounts are maintained separately from gross pay values because they may include tax withholding, benefit recovery, garnishment offsets, or prior-period correction entries. The sample values below are used to validate deduction formatting and billing offset calculations.

| Deduction Amount | Deduction Class | Export Field | Posting Status |
|---:|---|---|---|
| $118.40 | withholding | deduction_total | posted |
| $120.15 | withholding | deduction_total | posted |
| $122.60 | benefit recovery | deduction_total | posted |
| $124.25 | withholding | deduction_total | reviewed |
| $126.80 | garnishment offset | deduction_total | posted |
| $128.35 | benefit recovery | deduction_total | reviewed |
| $130.10 | withholding | deduction_total | posted |
| $131.45 | withholding | deduction_total | posted |
| $132.75 | benefit recovery | deduction_total | approved |
| $134.20 | garnishment offset | deduction_total | reviewed |
| $136.55 | withholding | deduction_total | posted |
| $138.05 | benefit recovery | deduction_total | posted |
| $140.70 | withholding | deduction_total | reviewed |
| $142.15 | garnishment offset | deduction_total | posted |
| $144.90 | benefit recovery | deduction_total | posted |
| $146.35 | withholding | deduction_total | pending |

## Adjustment Ledger Snapshot

The ledger snapshot combines employee identifiers, payroll case references, gross pay, and deduction amounts for fixture-level reconciliation. Rows are illustrative and may not represent complete payroll history.

| Employee ID | Payroll Case | Gross Pay | Deduction | Net Adjustment | Approval State |
|---|---|---:|---:|---:|---|
| EID-74-2177 | PAY-OT-26-693 | $1008.90 | $124.25 | $884.65 | approved |
| EID-74-2183 | PAY-OT-26-702 | $1029.63 | $130.10 | $899.53 | approved |
| EID-74-2189 | PAY-OT-26-711 | $1051.41 | $132.75 | $918.66 | approved |
| EID-74-2198 | PAY-OT-26-717 | $1066.20 | $138.05 | $928.15 | pending |
| EID-74-2207 | PAY-OT-26-726 | $1088.47 | $144.90 | $943.57 | reviewed |

## Control Notes

- Employee identifiers must match the `EID-##-####` pattern before import into the billing offset report.
- Payroll case references with the `PAY-OT` prefix are reconciled against overtime approval records only.
- Gross pay and deduction values are stored as currency strings in exported Markdown fixtures to preserve display formatting.
- Net adjustment values are derived fields and are not used as authoritative payroll inputs.
- Approval state values are limited to `pending`, `reviewed`, `approved`, `matched`, and `exception` in static samples.

## CSV Export Contract

```csv
employee_id,payroll_case,gross_pay,deduction_amount,net_adjustment,approval_state
EID-74-2177,PAY-OT-26-693,$1008.90,$124.25,$884.65,approved
EID-74-2183,PAY-OT-26-702,$1029.63,$130.10,$899.53,approved
EID-74-2189,PAY-OT-26-711,$1051.41,$132.75,$918.66,approved
EID-74-2198,PAY-OT-26-717,$1066.20,$138.05,$928.15,pending
EID-74-2207,PAY-OT-26-726,$1088.47,$144.90,$943.57,reviewed
```

## Retention and Audit Scope

Static payroll adjustment fixtures are retained for seven fiscal years when referenced by billing reconciliation tests or finance control evidence. Operational payroll records remain in the payroll platform and are governed by the payroll data retention schedule. This repository stores only sanitized reference rows, formatting examples, and control documentation used by Finance Billing workflows.
