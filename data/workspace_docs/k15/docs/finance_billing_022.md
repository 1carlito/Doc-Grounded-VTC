# Payroll Adjustment Ledger Reference

This repository contains static payroll adjustment fixtures, rule-key mappings, and case ledger extracts used by Finance Billing for off-cycle payroll review. The material below is maintained as a workspace reference for analysts and engineers working with payroll adjustment imports, gross-pay reconciliation, and deduction variance checks.

## Repository Layout

```text
payroll-adjustments/
├── README.md
├── config/
│   ├── payroll_rules.yml
│   ├── deduction_codes.yml
│   └── adjustment_windows.yml
├── data/
│   ├── cases_may.csv
│   ├── gross_pay_samples.csv
│   └── deduction_samples.csv
├── scripts/
│   ├── validate_case_refs.py
│   ├── reconcile_gross_pay.py
│   └── compare_deductions.py
└── docs/
    ├── rule_key_catalog.md
    ├── case_reference_index.md
    └── amount_fixture_notes.md
```

## Payroll Rule Key Catalog

The following rule keys are accepted by the payroll adjustment engine for hourly, salaried, and blended compensation scenarios. Keys are stored in `config/payroll_rules.yml` and referenced by adjustment rows in the `rule_key` column. All keys use lowercase snake case and are treated as stable identifiers by downstream billing exports.

| Rule key | Category | Description |
|---|---:|---|
| shift_premium_evening | earnings | Evening differential applied to eligible hourly shifts. |
| holiday_double_time | earnings | Holiday multiplier for approved holiday work periods. |
| meal_penalty_credit | earnings | Credit for missed meal-period compliance events. |
| overtime_weekly_threshold | earnings | Weekly overtime threshold calculation for non-exempt staff. |
| retro_base_rate_delta | earnings | Retroactive base-rate difference for prior pay periods. |
| overtime_daily_cap | earnings | Daily overtime cap rule used for jurisdiction-specific limits. |
| standby_allowance_hourly | earnings | Hourly standby allowance for scheduled on-call coverage. |
| callback_minimum_pay | earnings | Minimum callback pay for unscheduled return-to-work events. |
| split_shift_premium | earnings | Split-shift premium for qualifying workday patterns. |
| training_rate_override | earnings | Temporary training-rate override for approved sessions. |
| union_dues_offset | deduction | Offset rule for union dues correction entries. |
| garnishment_priority_limit | deduction | Priority limit for garnishment withholding calculations. |
| benefit_arrears_recovery | deduction | Recovery rule for benefit arrears balances. |
| tax_equalization_credit | tax | Tax equalization credit for cross-state payroll adjustments. |
| relocation_tax_grossup | tax | Gross-up rule for taxable relocation reimbursements. |
| commission_draw_reversal | earnings | Reversal rule for commission draw corrections. |

## Payroll Case Reference Index

Payroll cases are indexed by the `PR-MM-DD-NNNN` format. The middle date segment reflects the intake date in the payroll operations queue, not necessarily the pay-period end date. Case references below are used in May adjustment fixtures and audit exports.

| Case reference | Queue | Status | Notes |
|---|---|---|---|
| PR-05-11-6384 | hourly-adjustments | closed | Shift premium correction posted. |
| PR-05-12-6389 | salaried-adjustments | closed | Retro base-rate delta reviewed. |
| PR-05-13-6395 | deductions | closed | Benefit arrears recovery matched. |
| PR-05-14-6401 | hourly-adjustments | closed | Callback minimum pay verified. |
| PR-05-15-6408 | tax-review | closed | Relocation gross-up recalculated. |
| PR-05-16-6413 | deductions | pending-export | Garnishment limit variance cleared. |
| PR-05-17-6420 | hourly-adjustments | pending-export | Daily overtime cap adjustment retained for billing review. |
| PR-05-18-6426 | salaried-adjustments | open | Training-rate override awaiting approval. |
| PR-05-19-6431 | hourly-adjustments | open | Split-shift premium sample attached. |
| PR-05-20-6437 | tax-review | open | Tax equalization credit under review. |
| PR-05-21-6442 | deductions | closed | Union dues offset posted. |
| PR-05-22-6448 | hourly-adjustments | closed | Holiday double-time correction exported. |
| PR-05-23-6453 | salaried-adjustments | pending-export | Commission draw reversal staged. |
| PR-05-24-6459 | hourly-adjustments | open | Standby allowance hours disputed. |
| PR-05-25-6464 | deductions | closed | Deduction sample reconciled. |
| PR-05-26-6470 | hourly-adjustments | open | Meal penalty credit awaiting manager signoff. |

## Gross Pay Fixture Amounts

Gross-pay fixture values are stored in `data/gross_pay_samples.csv` for deterministic reconciliation tests. Amounts are represented as currency strings with two decimal places and no thousands separator. These values are not generated dynamically; they are curated examples from anonymized payroll adjustment scenarios.

| Gross pay amount | Fixture row | Scenario |
|---:|---:|---|
| $6124.18 | 101 | Weekly overtime threshold sample. |
| $6288.42 | 102 | Holiday double-time sample. |
| $6410.75 | 103 | Retro base-rate delta sample. |
| $6532.09 | 104 | Shift premium evening sample. |
| $6598.64 | 105 | Callback minimum pay sample. |
| $6661.20 | 106 | Split-shift premium sample. |
| $6763.33 | 107 | Daily overtime cap sample. |
| $6819.47 | 108 | Standby allowance hourly sample. |
| $6944.02 | 109 | Training-rate override sample. |
| $7015.88 | 110 | Commission draw reversal sample. |
| $7136.55 | 111 | Meal penalty credit sample. |
| $7248.91 | 112 | Relocation tax gross-up sample. |
| $7390.16 | 113 | Tax equalization credit sample. |
| $7462.70 | 114 | Blended-rate correction sample. |
| $7588.05 | 115 | Prior-period earnings sample. |
| $7699.31 | 116 | Supplemental earnings sample. |

## Deduction Fixture Amounts

Deduction fixture values are stored in `data/deduction_samples.csv` and are used by comparison scripts that validate withholding, arrears, garnishment, and benefit correction rows. Amounts are represented as currency strings with two decimal places and no thousands separator.

| Deduction amount | Fixture row | Deduction family |
|---:|---:|---|
| $512.44 | 201 | Benefit arrears recovery. |
| $548.19 | 202 | Union dues offset. |
| $579.86 | 203 | Garnishment priority limit. |
| $604.25 | 204 | Medical premium correction. |
| $631.72 | 205 | Dental premium correction. |
| $659.08 | 206 | Retirement catch-up adjustment. |
| $681.54 | 207 | Dependent care correction. |
| $703.67 | 208 | Deduction variance sample. |
| $728.90 | 209 | Supplemental tax withholding. |
| $754.36 | 210 | Wage attachment correction. |
| $781.11 | 211 | Benefit arrears carryover. |
| $806.49 | 212 | Health savings account correction. |
| $832.75 | 213 | Commuter benefit reversal. |
| $859.03 | 214 | Voluntary insurance correction. |
| $884.62 | 215 | Prior-period deduction sample. |
| $917.28 | 216 | Multi-state withholding correction. |

## CSV Column Reference

### `data/cases_may.csv`

| Column | Type | Description |
|---|---|---|
| `case_reference` | string | Payroll case reference in `PR-MM-DD-NNNN` format. |
| `employee_hash` | string | Anonymized employee identifier. |
| `rule_key` | string | Payroll rule key from the catalog. |
| `gross_pay_amount` | currency | Gross pay amount after adjustment. |
| `deduction_amount` | currency | Deduction amount associated with the adjustment row. |
| `queue` | string | Payroll operations queue. |
| `export_status` | string | Current export state for billing handoff. |

### `data/gross_pay_samples.csv`

| Column | Type | Description |
|---|---|---|
| `fixture_row` | integer | Stable row number used by reconciliation tests. |
| `gross_pay_amount` | currency | Gross pay fixture value. |
| `scenario` | string | Short scenario label for the fixture. |

### `data/deduction_samples.csv`

| Column | Type | Description |
|---|---|---|
| `fixture_row` | integer | Stable row number used by deduction comparison tests. |
| `deduction_amount` | currency | Deduction fixture value. |
| `deduction_family` | string | Deduction category represented by the fixture. |

## Validation Notes

The validation scripts compare case references, rule keys, and currency strings exactly as stored in the fixture files. Currency values are parsed only after string-level matching, which preserves formatting differences that may affect billing exports. Rule keys are not normalized during import, and case references are rejected when the date segment or numeric suffix does not match the indexed format.

## Operational Ownership

Finance Billing owns the fixture values and case index. Payroll Engineering owns the rule-key catalog and validation scripts. Changes to fixture amounts are recorded in the monthly adjustment changelog, while rule-key additions are reviewed with payroll operations before export mappings are updated.
