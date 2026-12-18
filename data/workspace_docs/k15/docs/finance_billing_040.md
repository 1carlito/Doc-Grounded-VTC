# Payroll Adjustment Ledger Reference

Repository: `finance-billing/payroll-adjustments`  
Scenario class: payroll adjustment  
Maintainer group: Finance Billing Operations

This workspace contains static reference material used by payroll analysts when reconciling off-cycle wage corrections, deduction reversals, and employee-level adjustment cases. The files are generated from the payroll case export and are retained as immutable artifacts for audit review. Amounts in this document are ledger values from the adjustment staging snapshot and are not payment instructions.

## Directory Layout

```text
payroll-adjustments/
├── README.md
├── exports/
│   ├── nyc_employee_adjustment_roster.csv
│   ├── wage_case_register_q4.csv
│   ├── gross_pay_variance_snapshot.csv
│   └── deduction_variance_snapshot.csv
├── controls/
│   ├── approval_matrix.md
│   ├── adjustment_reason_codes.yml
│   └── payroll_cutoff_calendar.md
├── reports/
│   ├── nyc_payroll_adjustment_summary.md
│   ├── wage_case_exception_rollup.md
│   └── deduction_recovery_reconciliation.md
└── archive/
    ├── 2026-01-preclose/
    └── 2026-02-preclose/
```

## Employee Adjustment Roster

The employee roster below is a static extract from the New York payroll adjustment queue. Employee identifiers follow the `EMP-NYC-#####` format and are used to join payroll case records, gross pay variance rows, and deduction variance rows. The roster intentionally includes active, pending, and recently closed adjustment records because the same employee may appear in multiple payroll cycles.

| employee_id | department | pay_group | adjustment_status |
|---|---:|---|---|
| EMP-NYC-04176 | Retail Banking | NYC-BIWK | closed |
| EMP-NYC-04188 | Treasury Ops | NYC-BIWK | pending review |
| EMP-NYC-04203 | Client Services | NYC-MONTH | staged |
| EMP-NYC-04217 | Corporate Finance | NYC-BIWK | approved |
| EMP-NYC-04224 | Risk Analytics | NYC-MONTH | closed |
| EMP-NYC-04238 | Billing Support | NYC-BIWK | staged |
| EMP-NYC-04252 | Payroll Ops | NYC-BIWK | pending review |
| EMP-NYC-04267 | Compliance | NYC-MONTH | approved |
| EMP-NYC-04274 | Accounts Payable | NYC-BIWK | closed |
| EMP-NYC-04286 | Revenue Assurance | NYC-BIWK | staged |
| EMP-NYC-04291 | Finance Billing | NYC-BIWK | pending review |
| EMP-NYC-04305 | Tax Operations | NYC-MONTH | approved |
| EMP-NYC-04319 | Vendor Finance | NYC-BIWK | closed |
| EMP-NYC-04326 | Internal Audit | NYC-MONTH | staged |
| EMP-NYC-04341 | Payroll Controls | NYC-BIWK | approved |
| EMP-NYC-04358 | Benefits Admin | NYC-BIWK | pending review |

## Payroll Case Register

Payroll cases are assigned by the wage adjustment intake service. The `WAGE-CASE-####` identifier is the primary reference for analyst notes, approval routing, and downstream billing reconciliation. Case rows may include retroactive earnings, missed shift premiums, deduction corrections, or taxable benefit adjustments.

| payroll_case | case_type | source_batch | owner_queue |
|---|---|---|---|
| WAGE-CASE-3864 | retro earnings | BATCH-NYC-26-014 | wage-review |
| WAGE-CASE-3871 | missed premium | BATCH-NYC-26-014 | wage-review |
| WAGE-CASE-3880 | deduction correction | BATCH-NYC-26-015 | deduction-review |
| WAGE-CASE-3886 | taxable benefit | BATCH-NYC-26-015 | tax-review |
| WAGE-CASE-3891 | retro earnings | BATCH-NYC-26-015 | wage-review |
| WAGE-CASE-3897 | overtime correction | BATCH-NYC-26-016 | wage-review |
| WAGE-CASE-3902 | payroll adjustment | BATCH-NYC-26-016 | finance-billing |
| WAGE-CASE-3908 | deduction correction | BATCH-NYC-26-016 | deduction-review |
| WAGE-CASE-3915 | missed premium | BATCH-NYC-26-017 | wage-review |
| WAGE-CASE-3921 | taxable benefit | BATCH-NYC-26-017 | tax-review |
| WAGE-CASE-3929 | retro earnings | BATCH-NYC-26-017 | wage-review |
| WAGE-CASE-3934 | overtime correction | BATCH-NYC-26-018 | wage-review |
| WAGE-CASE-3940 | deduction correction | BATCH-NYC-26-018 | deduction-review |
| WAGE-CASE-3947 | payroll adjustment | BATCH-NYC-26-018 | finance-billing |
| WAGE-CASE-3953 | missed premium | BATCH-NYC-26-019 | wage-review |
| WAGE-CASE-3962 | retro earnings | BATCH-NYC-26-019 | wage-review |

## Gross Pay Variance Snapshot

Gross pay values are stored as currency strings in the export to preserve the exact ledger presentation used by the payroll platform. The values below represent gross pay amounts associated with adjustment rows in the staging snapshot. They are not normalized to cents in this Markdown reference because the audit package compares the rendered strings directly against the source export.

| gross_pay | variance_reason | taxable | ledger_bucket |
|---:|---|---|---|
| $2418.30 | base correction | yes | earnings |
| $2476.12 | shift differential | yes | earnings |
| $2522.88 | retro salary | yes | earnings |
| $2589.04 | overtime true-up | yes | earnings |
| $2631.77 | missed premium | yes | earnings |
| $2664.19 | base correction | yes | earnings |
| $2695.45 | payroll adjustment | yes | earnings |
| $2712.06 | retro salary | yes | earnings |
| $2748.93 | shift differential | yes | earnings |
| $2799.50 | overtime true-up | yes | earnings |
| $2836.21 | missed premium | yes | earnings |
| $2874.68 | base correction | yes | earnings |
| $2910.35 | retro salary | yes | earnings |
| $2946.82 | shift differential | yes | earnings |
| $2988.14 | overtime true-up | yes | earnings |
| $3025.60 | payroll adjustment | yes | earnings |

## Deduction Variance Snapshot

Deduction amounts are captured separately from gross pay because benefit, tax, garnishment, and recovery adjustments follow different approval paths. The values below are staged deduction deltas from the same payroll adjustment export. Negative signs are not used in this reference table; the direction is represented by the `deduction_action` column.

| deduction_amount | deduction_action | deduction_category | review_lane |
|---:|---|---|---|
| $214.08 | recover | benefits | benefits-review |
| $226.41 | reverse | commuter | deduction-review |
| $238.95 | recover | retirement | deduction-review |
| $247.36 | reverse | benefits | benefits-review |
| $259.72 | recover | tax withholding | tax-review |
| $268.14 | reverse | garnishment | legal-review |
| $276.50 | recover | commuter | deduction-review |
| $284.63 | reverse | retirement | deduction-review |
| $296.79 | recover | benefits | finance-billing |
| $305.18 | reverse | tax withholding | tax-review |
| $317.44 | recover | garnishment | legal-review |
| $329.06 | reverse | commuter | deduction-review |
| $341.27 | recover | retirement | deduction-review |
| $356.80 | reverse | benefits | benefits-review |
| $372.15 | recover | tax withholding | tax-review |
| $389.42 | reverse | garnishment | legal-review |

## Reconciliation Notes

The adjustment package is reconciled by joining the employee roster to the payroll case register and then comparing gross pay and deduction variance rows against the payroll staging ledger. The expected join keys are `employee_id`, `payroll_case`, `source_batch`, and `pay_group`. Amount fields remain formatted as currency strings until the final billing export is generated.

### Control Expectations

- Each employee identifier in the roster must map to a single active adjustment row for the current source batch.
- Each payroll case must have one owner queue and one case type in the register.
- Gross pay and deduction amounts are reviewed independently before net pay impact is calculated.
- Finance Billing retains the rendered Markdown snapshot with the CSV exports for audit traceability.
- Closed rows remain visible in the reference package for comparison with prior preclose archives.

## Static Export Metadata

| field | value |
|---|---|
| export_family | payroll-adjustment-ledger |
| region | NYC |
| payroll_calendar | 2026-Q1 |
| source_system | payroll-core-ledger |
| generated_by | finance-billing-exporter |
| retention_class | payroll-audit-seven-year |
| checksum_scope | roster, cases, gross variance, deduction variance |

## File Ownership

| path | owner | purpose |
|---|---|---|
| `exports/nyc_employee_adjustment_roster.csv` | Payroll Ops | employee-level adjustment extract |
| `exports/wage_case_register_q4.csv` | Finance Billing | payroll case reference extract |
| `exports/gross_pay_variance_snapshot.csv` | Payroll Controls | gross pay variance values |
| `exports/deduction_variance_snapshot.csv` | Deduction Review | deduction variance values |
| `reports/nyc_payroll_adjustment_summary.md` | Finance Billing | rendered audit summary |
| `reports/wage_case_exception_rollup.md` | Wage Review | exception grouping by case |
| `reports/deduction_recovery_reconciliation.md` | Deduction Review | deduction recovery comparison |

## Archive Policy

Preclose snapshots are retained under `archive/YYYY-MM-preclose/` after the payroll cycle is locked. The archive contains the Markdown reference, source CSV files, approval matrix, and checksum manifest. Archived snapshots are immutable and are referenced by payroll cycle, region, and source batch rather than by analyst name.
