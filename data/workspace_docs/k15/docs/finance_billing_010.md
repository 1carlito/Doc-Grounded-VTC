# LedgerPay Payroll Adjustments Reference

This repository contains the static payroll adjustment rules, export manifests, and reconciliation notes used by the finance billing team for weekly payroll close. The materials here are maintained as reference artifacts for payroll operations, accounting review, and downstream billing allocation. Adjustment codes, export paths, rule keys, and release versions are intentionally listed in stable tables so that audit logs and batch manifests can be compared without relying on application state.

## Payroll adjustment code catalog

The following payroll codes are accepted by the adjustment importer for weekly close. Codes are stored as uppercase initialisms in the payroll ledger and are mapped to earning, deduction, or informational categories during export generation.

| Code | Category | Ledger treatment | Notes |
|---|---|---|---|
| REG | earnings | taxable wages | Standard scheduled hours |
| OT | earnings | taxable wages | Overtime premium hours |
| DT | earnings | taxable wages | Double-time premium hours |
| PTO | earnings | taxable wages | Paid time off adjustment |
| SICK | earnings | taxable wages | Sick leave adjustment |
| HOL | earnings | taxable wages | Holiday pay adjustment |
| BEREAV | earnings | taxable wages | Bereavement leave adjustment |
| JURY | earnings | taxable wages | Jury duty leave adjustment |
| FMLA | informational | non-wage tracking | Protected leave tracking |
| LOA | informational | non-wage tracking | Leave of absence tracking |
| BONUS | earnings | supplemental wages | Discretionary bonus adjustment |
| COMM | earnings | supplemental wages | Commission adjustment |
| RETRO | earnings | taxable wages | Retroactive pay correction |
| GARN | deduction | post-tax deduction | Garnishment withholding |
| HSA | deduction | pre-tax deduction | Health savings account deduction |
| FSA | deduction | pre-tax deduction | Flexible spending account deduction |

## Weekly export manifest

Payroll exports are written as tab-separated files under the `payroll/exports/` directory. Weekly files use the `week_NN.tsv` naming convention and are retained with the close package for the corresponding accounting period. Adjacent weekly exports may be present during overlap windows when corrections are staged for review.

```text
payroll/exports/week_35.tsv
payroll/exports/week_36.tsv
payroll/exports/week_37.tsv
payroll/exports/week_38.tsv
payroll/exports/week_39.tsv
payroll/exports/week_40.tsv
payroll/exports/week_41.tsv
payroll/exports/week_42.tsv
payroll/exports/week_43.tsv
payroll/exports/week_44.tsv
payroll/exports/week_45.tsv
payroll/exports/week_46.tsv
payroll/exports/week_47.tsv
payroll/exports/week_48.tsv
payroll/exports/week_49.tsv
payroll/exports/week_50.tsv
```

### Export columns

Each weekly export contains one row per employee, earning code, department allocation, and adjustment source. The canonical column order is:

```text
employee_id	pay_period_start	pay_period_end	payroll_code	hours	amount	department_id	cost_center	adjustment_source	approved_by	approved_at
```

Rows with zero-dollar informational codes are retained when the code affects leave balances or compliance reporting. Negative amounts are permitted only for correction rows with an approved adjustment source.

## Payroll rule key registry

Rule keys are serialized in snake case and consumed by the adjustment calculator. The registry below is used by the rule loader, export validator, and finance billing allocation job. Keys in this table are considered stable for the current major version.

| Rule key | Scope | Value type | Description |
|---|---|---|---|
| regular_hour_rate | employee | decimal | Base hourly rate used for standard earnings |
| overtime_multiplier | jurisdiction | decimal | Multiplier applied to overtime hours |
| doubletime_multiplier | jurisdiction | decimal | Multiplier applied to double-time hours |
| holiday_premium_rate | policy | decimal | Premium rate for holiday earnings |
| sick_leave_cap | policy | decimal | Maximum sick leave balance |
| pto_accrual_rate | policy | decimal | Paid time off accrual rate per eligible hour |
| pto_carryover_limit | policy | decimal | Maximum PTO balance carried into the next year |
| unpaid_leave_threshold | policy | decimal | Threshold for unpaid leave review |
| retro_pay_window_days | company | integer | Maximum age of retroactive pay corrections |
| bonus_tax_method | company | string | Supplemental tax method for bonus rows |
| commission_draw_offset | employee | decimal | Offset applied to commission draw balances |
| garnishment_priority_rank | employee | integer | Priority rank for garnishment deductions |
| hsa_employer_match | benefit | decimal | Employer HSA match amount |
| fsa_annual_limit | benefit | decimal | Annual FSA contribution limit |
| shift_differential_rate | department | decimal | Differential rate for eligible shifts |
| cost_center_split_ratio | department | decimal | Allocation ratio for split cost centers |

### Rule loading behavior

The rule loader reads the registry before importing weekly adjustments. Missing rule keys are treated as configuration errors. Unknown keys in a weekly override file are ignored only when the override file is marked as advisory. Numeric values are parsed using fixed-point decimal handling to avoid rounding drift in payroll and billing allocation.

## Release compatibility matrix

Payroll adjustment behavior is versioned with the finance billing service. Patch releases may update validation messages, export metadata, or jurisdiction tables. Rule semantics are changed only in minor releases and are documented in the close package.

| Version | Status | Payroll compatibility | Notes |
|---|---|---|---|
| v2.13.26 | archived | compatible | Prior close package retained for audit |
| v2.13.27 | archived | compatible | Export checksum format unchanged |
| v2.13.28 | archived | compatible | Department allocation patch |
| v2.13.29 | archived | compatible | Leave balance reconciliation patch |
| v2.13.30 | supported | compatible | Supplemental wage validation update |
| v2.13.31 | supported | compatible | Garnishment ordering metadata update |
| v2.13.32 | supported | compatible | Cost center split rounding patch |
| v2.13.33 | supported | compatible | Payroll adjustment close baseline |
| v2.13.34 | supported | compatible | Export manifest annotation update |
| v2.13.35 | supported | compatible | Benefit deduction validation patch |
| v2.13.36 | supported | compatible | Retro pay window audit update |
| v2.13.37 | supported | compatible | Leave code mapping refresh |
| v2.13.38 | supported | compatible | Department override checksum update |
| v2.13.39 | supported | compatible | Payroll ledger note normalization |
| v2.13.40 | candidate | compatible | Candidate for next weekly close |
| v2.13.41 | candidate | compatible | Candidate with jurisdiction table refresh |

## Close package layout

A weekly close package normally contains the export file, adjustment source extracts, approval evidence, and reconciliation summaries. The package is immutable after accounting signoff. Corrections after signoff are represented as new adjustment rows in a later week rather than edits to the signed package.

```text
payroll/
  adjustments/
    approved_sources.tsv
    correction_notes.md
    department_overrides.tsv
  exports/
    week_35.tsv
    week_36.tsv
    week_37.tsv
    week_38.tsv
    week_39.tsv
    week_40.tsv
    week_41.tsv
    week_42.tsv
    week_43.tsv
    week_44.tsv
    week_45.tsv
    week_46.tsv
    week_47.tsv
    week_48.tsv
    week_49.tsv
    week_50.tsv
  reconciliation/
    ledger_totals.tsv
    variance_summary.md
    signoff_receipt.json
```

## Validation notes

The importer validates employee identifiers, pay period boundaries, payroll codes, rule keys, and version metadata before producing ledger rows. A row is rejected when the payroll code is not present in the code catalog, when the rule key is absent from the registry, or when the export file does not match the expected weekly naming convention. Version metadata is recorded with each close package so that payroll calculations can be reproduced during audit review.

All monetary values are stored in cents in the ledger and rendered as decimal currency only in reports. Hour quantities are stored with four decimal places. Department allocation totals must equal one hundred percent for each employee and pay period combination. Leave-related rows may affect both wage totals and balance ledgers depending on the payroll code and rule configuration.
