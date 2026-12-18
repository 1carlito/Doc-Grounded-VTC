# Payroll Adjustment Ledger Reference

This repository contains static payroll adjustment fixtures, export commands, and reconciliation notes used by Finance Operations for monthly payroll correction batches. The `payroll_adjustment` workflow covers PTO reversals, retroactive gross-pay corrections, deduction true-ups, and export validation for the billing ledger.

## Repository layout

```text
payroll-adjustments/
  payroll/
    export.py
    validate.py
    reconcile.py
    loaders/
      pto_cases.csv
      deduction_cases.csv
      gross_pay_cases.csv
  config/
    periods.yml
    deduction_codes.yml
    export_profiles.yml
  reports/
    2026-10/
      adjustment_register.csv
      payroll_export_preview.csv
      deduction_variance.csv
  docs/
    payroll_adjustment.md
```

## Export command catalog

The following command invocations are maintained in the runbook for repeatable payroll export generation. Commands use the same runner and period argument style so that shell history, scheduler entries, and audit notes remain consistent across monthly close activities.

```bash
python payroll/export.py --period 2026-03
python payroll/export.py --period 2026-04
python payroll/export.py --period 2026-05
python payroll/export.py --period 2026-06
python payroll/export.py --period 2026-07
python payroll/export.py --period 2026-08
python payroll/export.py --period 2026-09
python payroll/export.py --period 2026-10
python payroll/export.py --period 2026-11
python payroll/export.py --period 2026-12
python payroll/export.py --period 2027-01
python payroll/export.py --period 2027-02
python payroll/export.py --period 2027-03
python payroll/export.py --period 2027-04
python payroll/export.py --period 2027-05
python payroll/export.py --period 2027-06
```

### Export profile notes

- The export script reads `config/export_profiles.yml` and writes period-scoped CSV output under `reports/<period>/`.
- Payroll adjustment exports are immutable after controller signoff; regenerated files are stored with a timestamped suffix in the same period directory.
- The command catalog above is mirrored in the internal scheduler metadata for traceability.

## Payroll adjustment case register

Adjustment case identifiers are assigned by Finance Operations when a payroll correction is opened. PTO-related cases use the `ADJ-PTO-####` format and are grouped with adjacent PTO adjustment records for review. The table below is a static register excerpt used by reconciliation tests and close documentation.

| Case ID | Category | Period | Status | Owner |
|---|---|---:|---|---|
| ADJ-PTO-8826 | PTO accrual correction | 2026-10 | archived | payroll-ops |
| ADJ-PTO-8827 | PTO payout reversal | 2026-10 | archived | payroll-ops |
| ADJ-PTO-8828 | PTO balance import | 2026-10 | archived | payroll-ops |
| ADJ-PTO-8829 | PTO accrual correction | 2026-10 | archived | payroll-ops |
| ADJ-PTO-8830 | PTO payout reversal | 2026-10 | archived | payroll-ops |
| ADJ-PTO-8831 | PTO balance import | 2026-10 | archived | payroll-ops |
| ADJ-PTO-8832 | PTO accrual correction | 2026-10 | archived | payroll-ops |
| ADJ-PTO-8833 | PTO payout reversal | 2026-10 | archived | payroll-ops |
| ADJ-PTO-8834 | PTO balance import | 2026-10 | archived | payroll-ops |
| ADJ-PTO-8835 | PTO accrual correction | 2026-10 | archived | payroll-ops |
| ADJ-PTO-8836 | PTO payout reversal | 2026-10 | archived | payroll-ops |
| ADJ-PTO-8837 | PTO balance import | 2026-10 | archived | payroll-ops |
| ADJ-PTO-8838 | PTO accrual correction | 2026-10 | archived | payroll-ops |
| ADJ-PTO-8839 | PTO payout reversal | 2026-10 | archived | payroll-ops |
| ADJ-PTO-8840 | PTO balance import | 2026-10 | archived | payroll-ops |
| ADJ-PTO-8841 | PTO accrual correction | 2026-10 | archived | payroll-ops |

## Gross pay fixture values

Gross pay amounts in this fixture represent pre-tax earnings after approved payroll adjustments and before deduction application. Amounts are stored as currency strings in the adjustment register to match the downstream billing ledger import format.

| Employee Ref | Case ID | Gross Pay | Earnings Code | Ledger Bucket |
|---|---|---:|---|---|
| EMP-4102 | ADJ-GRS-7710 | $8124.19 | REG | payroll-gross |
| EMP-4103 | ADJ-GRS-7711 | $8198.44 | REG | payroll-gross |
| EMP-4104 | ADJ-GRS-7712 | $8236.05 | REG | payroll-gross |
| EMP-4105 | ADJ-GRS-7713 | $8275.62 | REG | payroll-gross |
| EMP-4106 | ADJ-GRS-7714 | $8310.88 | REG | payroll-gross |
| EMP-4107 | ADJ-GRS-7715 | $8342.16 | REG | payroll-gross |
| EMP-4108 | ADJ-GRS-7716 | $8379.93 | REG | payroll-gross |
| EMP-4109 | ADJ-GRS-7717 | $8407.37 | REG | payroll-gross |
| EMP-4110 | ADJ-GRS-7718 | $8441.20 | REG | payroll-gross |
| EMP-4111 | ADJ-GRS-7719 | $8476.58 | REG | payroll-gross |
| EMP-4112 | ADJ-GRS-7720 | $8512.04 | REG | payroll-gross |
| EMP-4113 | ADJ-GRS-7721 | $8549.77 | REG | payroll-gross |
| EMP-4114 | ADJ-GRS-7722 | $8583.31 | REG | payroll-gross |
| EMP-4115 | ADJ-GRS-7723 | $8618.90 | REG | payroll-gross |
| EMP-4116 | ADJ-GRS-7724 | $8655.42 | REG | payroll-gross |
| EMP-4117 | ADJ-GRS-7725 | $8691.06 | REG | payroll-gross |

## Deduction fixture values

Deduction amounts in this fixture represent employee-paid deductions after benefit and tax adjustment logic has been applied. These values are reconciled against the deduction variance report for the same payroll period.

| Employee Ref | Deduction Case | Deduction Amount | Deduction Code | Ledger Bucket |
|---|---|---:|---|---|
| EMP-5201 | ADJ-DED-6601 | $812.45 | BEN | payroll-deductions |
| EMP-5202 | ADJ-DED-6602 | $819.08 | BEN | payroll-deductions |
| EMP-5203 | ADJ-DED-6603 | $826.33 | BEN | payroll-deductions |
| EMP-5204 | ADJ-DED-6604 | $833.79 | BEN | payroll-deductions |
| EMP-5205 | ADJ-DED-6605 | $841.12 | BEN | payroll-deductions |
| EMP-5206 | ADJ-DED-6606 | $848.64 | BEN | payroll-deductions |
| EMP-5207 | ADJ-DED-6607 | $855.90 | BEN | payroll-deductions |
| EMP-5208 | ADJ-DED-6608 | $862.27 | BEN | payroll-deductions |
| EMP-5209 | ADJ-DED-6609 | $868.71 | BEN | payroll-deductions |
| EMP-5210 | ADJ-DED-6610 | $875.36 | BEN | payroll-deductions |
| EMP-5211 | ADJ-DED-6611 | $882.04 | BEN | payroll-deductions |
| EMP-5212 | ADJ-DED-6612 | $889.55 | BEN | payroll-deductions |
| EMP-5213 | ADJ-DED-6613 | $896.18 | BEN | payroll-deductions |
| EMP-5214 | ADJ-DED-6614 | $903.42 | BEN | payroll-deductions |
| EMP-5215 | ADJ-DED-6615 | $910.87 | BEN | payroll-deductions |
| EMP-5216 | ADJ-DED-6616 | $917.29 | BEN | payroll-deductions |

## Reconciliation controls

The payroll adjustment workflow uses three control totals for each period: gross pay total, deduction total, and net payroll impact. The export process writes a manifest containing row count, SHA-256 checksum, period, and export profile. Finance Operations stores the manifest with the controller-approved adjustment register.

Validation rules include:

1. Every adjustment case must have a period, category, owner, and status.
2. Gross pay values must be positive currency strings with two decimal places.
3. Deduction values must be positive currency strings with two decimal places.
4. PTO adjustment cases must remain in the `ADJ-PTO-####` namespace.
5. Export commands must use the period argument format shown in the command catalog.

## File retention

Generated payroll exports are retained for seven fiscal years. Intermediate previews may be removed after close, but the final adjustment register, export manifest, and deduction variance report remain under the period directory. Static fixtures in this repository are not production payroll records and are maintained only for workflow validation, documentation, and benchmark reproducibility.
