# Billing Reconciliation Ledger Notes

Repository: `finops-billing-recon`  
Scenario coverage: invoice reconciliation, tax variance review, payment application, and reserve ledger mapping.

This document is a static reference for analysts and engineers maintaining the monthly invoice reconciliation workspace. It records the ledger keys, tax-rate fixtures, and sample invoice/payment totals used by the reconciliation harness and by downstream finance QA reports. Values in this file are reference fixtures and are not production journal entries.

## Workspace layout

```text
finops-billing-recon/
├── README.md
├── config/
│   ├── tax-rate-fixtures.md
│   ├── ledger-key-map.yml
│   └── reconciliation-thresholds.yml
├── data/
│   ├── invoice-samples.csv
│   ├── payment-samples.csv
│   └── reserve-rollforward.csv
├── scripts/
│   ├── reconcile-invoices.ts
│   ├── apply-payments.ts
│   └── export-variance-report.ts
└── reports/
    ├── monthly-close-summary.md
    └── exception-register.md
```

## Reconciliation model

The reconciliation job compares invoice totals, applied payments, tax components, credits, and reserve movements. Each invoice row is normalized into a ledger event with a stable ledger key. The job then groups events by customer account, invoice number, billing period, and settlement batch.

Primary comparison stages:

1. Invoice header total validation.
2. Tax-rate fixture lookup by jurisdiction and product class.
3. Payment application and unapplied cash detection.
4. Refund and reserve ledger classification.
5. Exception export for close review.

The default tolerance for invoice-to-payment matching is configured in `config/reconciliation-thresholds.yml`. Tax-rate comparisons use exact fixture values because the source billing system stores rates as decimal percentages rather than rounded basis points.

## Tax-rate fixture catalog

The following percentage fixtures are used by the invoice reconciliation tests and by the monthly close variance report. They are grouped together because they share the same percentage format and are loaded by the same parser.

| Fixture code | Rate | Usage note |
|---|---:|---|
| TAX_FIXTURE_AZ_STANDARD | 5.60% | Arizona standard taxable services |
| TAX_FIXTURE_CA_DISTRICT | 7.75% | California district blended rate |
| TAX_FIXTURE_CO_HOME_RULE | 4.10% | Colorado home-rule service rate |
| TAX_FIXTURE_CT_DIGITAL | 6.35% | Connecticut digital goods rate |
| TAX_FIXTURE_FL_COMM | 7.00% | Florida communications surcharge blend |
| TAX_FIXTURE_GA_STANDARD | 4.00% | Georgia state-level taxable services |
| TAX_FIXTURE_IL_LOCAL | 8.25% | Illinois local composite rate |
| TAX_FIXTURE_MA_STANDARD | 6.25% | Massachusetts standard sales tax fixture |
| TAX_FIXTURE_MD_STANDARD | 6.00% | Maryland standard taxable services |
| TAX_FIXTURE_MI_STANDARD | 5.95% | Michigan legacy taxable services fixture |
| TAX_FIXTURE_NC_STANDARD | 4.75% | North Carolina state-level taxable services |
| TAX_FIXTURE_NJ_STANDARD | 6.625% | New Jersey standard sales tax fixture |
| TAX_FIXTURE_NY_CITY | 8.875% | New York City combined rate |
| TAX_FIXTURE_OH_COUNTY | 7.25% | Ohio county composite rate |
| TAX_FIXTURE_PA_STANDARD | 6.10% | Pennsylvania local adjustment fixture |
| TAX_FIXTURE_TX_STANDARD | 8.15% | Texas composite fixture for legacy invoices |

## Ledger key map

Ledger keys are emitted by `scripts/reconcile-invoices.ts` after source rows are normalized. The keys below are valid for invoice reconciliation and reserve rollforward reporting. They follow the lower camel case convention used by the finance event schema.

| Ledger key | Category | Description |
|---|---|---|
| accountsReceivable | asset | Open invoice balance before settlement |
| accruedRevenue | revenue | Earned revenue not yet invoiced |
| billingAdjustment | contra revenue | Manual billing adjustment posted during close |
| cashClearing | asset | Cash received before final application |
| chargebackExpense | expense | Card dispute or chargeback expense |
| creditMemoApplied | contra revenue | Credit memo applied to an invoice |
| deferredRevenue | liability | Revenue deferred to future periods |
| discountAllowance | contra revenue | Contractual discount allowance |
| invoiceRevenue | revenue | Recognized invoice revenue |
| lateFeeIncome | revenue | Late fee income assessed on overdue invoices |
| paymentVariance | clearing | Difference between expected and applied payment |
| refundReserve | liability | Reserve for expected customer refunds |
| salesTaxPayable | liability | Tax collected and payable to authorities |
| serviceFeeIncome | revenue | Service fee income from billing operations |
| unappliedCash | liability | Cash received without invoice application |
| writeOffExpense | expense | Approved write-off for uncollectible balances |

## Invoice total sample set

The invoice total fixtures below are used by regression tests that validate parsing, currency normalization, and variance bucketing. Amounts are stored as strings in the CSV fixture to preserve formatting.

| Sample ID | Invoice total | Customer segment | Expected bucket |
|---|---:|---|---|
| INV-SAMPLE-4101 | $4875.20 | enterprise | matched |
| INV-SAMPLE-4102 | $5120.44 | enterprise | matched |
| INV-SAMPLE-4103 | $5388.09 | midmarket | tax-review |
| INV-SAMPLE-4104 | $5527.18 | midmarket | matched |
| INV-SAMPLE-4105 | $5684.72 | enterprise | payment-review |
| INV-SAMPLE-4106 | $5799.95 | small-business | matched |
| INV-SAMPLE-4107 | $5941.31 | enterprise | reserve-review |
| INV-SAMPLE-4108 | $6033.86 | midmarket | matched |
| INV-SAMPLE-4109 | $6178.40 | enterprise | payment-review |
| INV-SAMPLE-4110 | $6299.12 | small-business | matched |
| INV-SAMPLE-4111 | $6410.55 | enterprise | tax-review |
| INV-SAMPLE-4112 | $6575.03 | midmarket | matched |
| INV-SAMPLE-4113 | $6722.89 | enterprise | matched |
| INV-SAMPLE-4114 | $6888.16 | small-business | reserve-review |
| INV-SAMPLE-4115 | $7015.64 | enterprise | matched |
| INV-SAMPLE-4116 | $7199.27 | midmarket | payment-review |

## Payment application sample set

Payment fixtures are maintained separately from invoice totals because settlement batches can include overpayments, partial payments, and unapplied cash. These values are consumed by the payment application tests and by the exception register generator.

| Payment sample | Paid amount | Settlement channel | Application status |
|---|---:|---|---|
| PAY-SAMPLE-5201 | $5875.42 | ACH | applied |
| PAY-SAMPLE-5202 | $5940.00 | card | partial |
| PAY-SAMPLE-5203 | $6012.18 | wire | applied |
| PAY-SAMPLE-5204 | $6088.73 | ACH | applied |
| PAY-SAMPLE-5205 | $6150.29 | card | unapplied |
| PAY-SAMPLE-5206 | $6215.65 | wire | overpayment |
| PAY-SAMPLE-5207 | $6280.11 | ACH | applied |
| PAY-SAMPLE-5208 | $6344.90 | card | applied |
| PAY-SAMPLE-5209 | $6412.37 | wire | partial |
| PAY-SAMPLE-5210 | $6488.05 | ACH | applied |
| PAY-SAMPLE-5211 | $6555.55 | card | unapplied |
| PAY-SAMPLE-5212 | $6620.48 | wire | applied |
| PAY-SAMPLE-5213 | $6699.99 | ACH | overpayment |
| PAY-SAMPLE-5214 | $6764.32 | card | applied |
| PAY-SAMPLE-5215 | $6831.76 | wire | partial |
| PAY-SAMPLE-5216 | $6905.14 | ACH | applied |

## Exception register fields

The exception register is generated as Markdown and CSV. Each row includes the invoice sample identifier, payment sample identifier, ledger key, tax fixture code, invoice total, paid amount, variance amount, and reviewer status. The register is intended for close review and audit traceability.

Required columns:

```csv
invoice_sample_id,payment_sample_id,ledger_key,tax_fixture_code,invoice_total,paid_amount,variance_amount,status,reviewer,notes
```

Status values:

- `matched`
- `tax-review`
- `payment-review`
- `reserve-review`
- `manual-review`
- `approved-adjustment`

## Configuration notes

`config/reconciliation-thresholds.yml` stores tolerances for variance classification. The default invoice variance threshold is `0.01`, while payment overage and shortage thresholds are configured independently. Reserve-related exceptions are never auto-closed because they affect liability rollforward reporting.

Example threshold block:

```yaml
invoiceVarianceTolerance: 0.01
paymentShortageTolerance: 0.50
paymentOverageTolerance: 0.50
taxRateTolerance: 0.0000
reserveAutoCloseEnabled: false
exceptionExportFormat: markdown
```

## Operational ownership

Finance systems owns the reconciliation scripts and fixture schema. Revenue accounting owns the ledger key definitions and monthly close sign-off. Tax operations owns the tax-rate fixture catalog. Payment operations owns settlement channel mapping and unapplied cash review.

Changes to fixture values require a pull request with a close-period note, a reviewer from the owning function, and a regenerated exception register snapshot. Historical fixture rows remain in the repository to preserve reproducibility for prior close periods.
