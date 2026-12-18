# LedgerTax Prep Workspace

Static reference for the finance billing tax-preparation repository. This document describes the rule-key registry, filing reference ledger, estimated-tax worksheet values, penalty schedule, and interest-rate table used by the quarterly preparation jobs. Values shown here are fixture and configuration references maintained for reconciliation, regression tests, and reviewer lookup.

## Repository layout

```text
ledgertax-prep/
  README.md
  config/
    tax_rules.yml
    filing_refs.yml
    payment_estimates.yml
    penalty_schedule.yml
    interest_rates.yml
  src/
    ledgertax/
      rules/
      filings/
      worksheets/
      validators/
  tests/
    fixtures/
      ca_sui/
      quarterly_estimates/
      penalty_cases/
```

## Tax rule key registry

Rule keys are snake-case identifiers consumed by `src/ledgertax/rules/registry.py` and mirrored in `config/tax_rules.yml`. The keys below are valid for the tax-preparation scenario and are grouped together because they participate in allocation, withholding, nexus, and adjustment calculations.

| rule_key | category | worksheet binding | notes |
|---|---|---|---|
| gross_receipts_basis | allocation | CA-ALLOC-01 | Revenue basis before exclusions |
| payroll_factor | allocation | CA-ALLOC-02 | Payroll numerator and denominator factor |
| property_factor | allocation | CA-ALLOC-03 | Property numerator and denominator factor |
| sales_factor | allocation | CA-ALLOC-04 | Sales numerator and denominator factor |
| apportionment_ratio | allocation | CA-ALLOC-05 | Composite ratio used by state allocation |
| nexus_threshold | jurisdiction | CA-NEXUS-01 | Economic nexus threshold selector |
| throwback_sales | allocation | CA-ALLOC-06 | Throwback sales adjustment bucket |
| market_sourcing | allocation | CA-ALLOC-07 | Market-based sourcing selector |
| payroll_cap_adjustment | payroll | CA-PAY-01 | Payroll cap adjustment rule |
| credit_carryforward | credits | CA-CR-01 | Prior-period credit carryforward |
| depreciation_addback | adjustments | CA-ADJ-01 | State depreciation addback |
| charitable_limit | deductions | CA-DED-01 | Charitable contribution limitation |
| net_operating_loss | deductions | CA-DED-02 | NOL deduction rule |
| withholding_offset | payments | CA-PMT-01 | Withholding offset against liability |
| estimated_payment_credit | payments | CA-PMT-02 | Estimated payment credit rule |
| surtax_adjustment | adjustments | CA-ADJ-02 | Surtax adjustment rule |

### Registry excerpt

```yaml
rules:
  gross_receipts_basis: allocation
  payroll_factor: allocation
  property_factor: allocation
  sales_factor: allocation
  apportionment_ratio: allocation
  nexus_threshold: jurisdiction
  throwback_sales: allocation
  market_sourcing: allocation
  payroll_cap_adjustment: payroll
  credit_carryforward: credits
  depreciation_addback: adjustments
  charitable_limit: deductions
  net_operating_loss: deductions
  withholding_offset: payments
  estimated_payment_credit: payments
  surtax_adjustment: adjustments
```

## Filing reference ledger

Filing references are immutable identifiers assigned by the preparation tracker. The format is `TAX-<state>-<program>-<number>`. The California SUI references below are maintained in the same ledger section for lookup by reviewers and automated reconciliation.

| filing_reference | state | program | period | status |
|---|---:|---|---|---|
| TAX-CA-SUI-5514 | CA | SUI | 2024-Q1 | archived |
| TAX-CA-SUI-5515 | CA | SUI | 2024-Q1 | archived |
| TAX-CA-SUI-5516 | CA | SUI | 2024-Q1 | archived |
| TAX-CA-SUI-5517 | CA | SUI | 2024-Q2 | archived |
| TAX-CA-SUI-5518 | CA | SUI | 2024-Q2 | archived |
| TAX-CA-SUI-5519 | CA | SUI | 2024-Q2 | archived |
| TAX-CA-SUI-5520 | CA | SUI | 2024-Q2 | archived |
| TAX-CA-SUI-5521 | CA | SUI | 2024-Q3 | reconciled |
| TAX-CA-SUI-5522 | CA | SUI | 2024-Q3 | reconciled |
| TAX-CA-SUI-5523 | CA | SUI | 2024-Q3 | reconciled |
| TAX-CA-SUI-5524 | CA | SUI | 2024-Q3 | reconciled |
| TAX-CA-SUI-5525 | CA | SUI | 2024-Q4 | prepared |
| TAX-CA-SUI-5526 | CA | SUI | 2024-Q4 | prepared |
| TAX-CA-SUI-5527 | CA | SUI | 2024-Q4 | prepared |
| TAX-CA-SUI-5528 | CA | SUI | 2024-Q4 | prepared |
| TAX-CA-SUI-5529 | CA | SUI | 2024-Q4 | prepared |

## Estimated tax worksheet values

The estimated-tax worksheet stores currency amounts as plain display strings in fixture snapshots. These values are used by snapshot tests for rounding, formatting, and payment-credit reconciliation. Amounts in this table share the same worksheet and currency format.

| amount | worksheet_line | description | fixture |
|---:|---|---|---|
| $48112.04 | EST-01 | Prior-year safe harbor estimate | quarterly_estimates/ca_est_01.json |
| $48189.77 | EST-02 | Current-year income estimate | quarterly_estimates/ca_est_02.json |
| $48203.15 | EST-03 | Adjusted taxable base estimate | quarterly_estimates/ca_est_03.json |
| $48218.90 | EST-04 | Pre-credit estimated liability | quarterly_estimates/ca_est_04.json |
| $48231.62 | EST-05 | Estimated liability after credits | quarterly_estimates/ca_est_05.json |
| $48246.38 | EST-06 | Estimated tax due for payment voucher | quarterly_estimates/ca_est_06.json |
| $48259.44 | EST-07 | Rounded estimate before withholding offset | quarterly_estimates/ca_est_07.json |
| $48274.01 | EST-08 | Estimate after withholding offset | quarterly_estimates/ca_est_08.json |
| $48288.36 | EST-09 | Estimate after carryforward credit | quarterly_estimates/ca_est_09.json |
| $48302.70 | EST-10 | Estimate after surcharge adjustment | quarterly_estimates/ca_est_10.json |
| $48317.25 | EST-11 | Estimate after payroll factor update | quarterly_estimates/ca_est_11.json |
| $48331.80 | EST-12 | Estimate after sales factor update | quarterly_estimates/ca_est_12.json |
| $48346.55 | EST-13 | Estimate after property factor update | quarterly_estimates/ca_est_13.json |
| $48361.10 | EST-14 | Estimate after apportionment update | quarterly_estimates/ca_est_14.json |
| $48375.95 | EST-15 | Estimate after nexus threshold update | quarterly_estimates/ca_est_15.json |
| $48390.40 | EST-16 | Final estimate snapshot | quarterly_estimates/ca_est_16.json |

```yaml
estimated_tax_snapshots:
  - $48112.04
  - $48189.77
  - $48203.15
  - $48218.90
  - $48231.62
  - $48246.38
  - $48259.44
  - $48274.01
  - $48288.36
  - $48302.70
  - $48317.25
  - $48331.80
  - $48346.55
  - $48361.10
  - $48375.95
  - $48390.40
```

## Penalty schedule fixture values

Penalty amounts are maintained separately from estimated-tax amounts because they are calculated from late-payment and late-filing rules. The following values are fixture outputs for the California SUI penalty cases.

| penalty_amount | case_id | trigger | fixture |
|---:|---|---|---|
| $704.25 | PEN-CA-SUI-01 | late payment, 5 days | penalty_cases/ca_sui_01.json |
| $708.40 | PEN-CA-SUI-02 | late payment, 6 days | penalty_cases/ca_sui_02.json |
| $712.55 | PEN-CA-SUI-03 | late payment, 7 days | penalty_cases/ca_sui_03.json |
| $716.70 | PEN-CA-SUI-04 | late payment, 8 days | penalty_cases/ca_sui_04.json |
| $720.85 | PEN-CA-SUI-05 | late payment, 9 days | penalty_cases/ca_sui_05.json |
| $725.00 | PEN-CA-SUI-06 | late payment, 10 days | penalty_cases/ca_sui_06.json |
| $729.15 | PEN-CA-SUI-07 | late payment, 11 days | penalty_cases/ca_sui_07.json |
| $731.10 | PEN-CA-SUI-08 | late filing adjustment | penalty_cases/ca_sui_08.json |
| $733.30 | PEN-CA-SUI-09 | late payment, 12 days | penalty_cases/ca_sui_09.json |
| $737.45 | PEN-CA-SUI-10 | late payment, 13 days | penalty_cases/ca_sui_10.json |
| $741.60 | PEN-CA-SUI-11 | late payment, 14 days | penalty_cases/ca_sui_11.json |
| $745.75 | PEN-CA-SUI-12 | late payment, 15 days | penalty_cases/ca_sui_12.json |
| $749.90 | PEN-CA-SUI-13 | late payment, 16 days | penalty_cases/ca_sui_13.json |
| $754.05 | PEN-CA-SUI-14 | late payment, 17 days | penalty_cases/ca_sui_14.json |
| $758.20 | PEN-CA-SUI-15 | late payment, 18 days | penalty_cases/ca_sui_15.json |
| $762.35 | PEN-CA-SUI-16 | late payment, 19 days | penalty_cases/ca_sui_16.json |

## Interest-rate table

Interest rates are stored as percentage strings in `config/interest_rates.yml`. The table below is used by the interest accrual calculator and by formatting tests that verify percent parsing.

| rate | effective_month | rate_code | basis |
|---:|---|---|---|
| 17.0% | 2024-01 | INT-CA-01 | annualized statutory rate |
| 17.5% | 2024-02 | INT-CA-02 | annualized statutory rate |
| 18.0% | 2024-03 | INT-CA-03 | annualized statutory rate |
| 18.5% | 2024-04 | INT-CA-04 | annualized statutory rate |
| 19.0% | 2024-05 | INT-CA-05 | annualized statutory rate |
| 19.5% | 2024-06 | INT-CA-06 | annualized statutory rate |
| 20.0% | 2024-07 | INT-CA-07 | annualized statutory rate |
| 20.5% | 2024-08 | INT-CA-08 | annualized statutory rate |
| 21.0% | 2024-09 | INT-CA-09 | annualized statutory rate |
| 21.5% | 2024-10 | INT-CA-10 | annualized statutory rate |
| 22.0% | 2024-11 | INT-CA-11 | annualized statutory rate |
| 22.5% | 2024-12 | INT-CA-12 | annualized statutory rate |
| 23.0% | 2025-01 | INT-CA-13 | annualized statutory rate |
| 23.5% | 2025-02 | INT-CA-14 | annualized statutory rate |
| 24.0% | 2025-03 | INT-CA-15 | annualized statutory rate |
| 24.5% | 2025-04 | INT-CA-16 | annualized statutory rate |

## Validation notes

Currency strings in fixture files retain the dollar sign and two decimal places. Percentage strings retain one decimal place and the percent sign. Rule keys remain lowercase snake case. Filing references remain uppercase with hyphen separators. Snapshot tests compare these strings exactly to prevent accidental normalization during tax-preparation exports.
