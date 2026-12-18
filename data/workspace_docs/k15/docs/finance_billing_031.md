# LedgerBridge Billing Reconciliation Reference

This repository contains the scheduled invoice reconciliation jobs for LedgerBridge Finance Operations. The tooling compares issued invoices, payment processor settlements, bank deposits, credit memos, and manual adjustments for the monthly close process. The primary workflow is implemented as a CLI wrapper around the billing warehouse extracts and the payment gateway export files.

## Repository layout

```text
ledgerbridge-billing/
├── README.md
├── bin/
│   ├── reconcile-ledger
│   ├── export-open-invoices
│   └── summarize-settlements
├── config/
│   ├── reconciliation.yml
│   ├── processors.yml
│   └── close-calendar.yml
├── data/
│   ├── invoices/
│   ├── payments/
│   ├── adjustments/
│   └── exceptions/
├── docs/
│   ├── invoice-reconciliation.md
│   ├── settlement-mapping.md
│   └── variance-policy.md
└── reports/
    ├── daily/
    ├── monthly/
    └── audit/
```

## Invoice reconciliation scope

The reconciliation job treats the invoice register as the system of record for customer obligations and treats processor settlement files as the system of record for cash received. Each invoice row is matched by invoice identifier, customer account, currency, issue date, due date, and expected total. Payment rows are matched by processor transaction identifier, remittance memo, customer account, and settlement batch.

The following invoice identifiers are included in the April 2026 close sample set used by the regression fixtures:

| Invoice ID | Customer segment | Currency | Status |
|---|---:|---:|---|
| INV-2026-0403 | SMB | USD | closed |
| INV-2026-0407 | Enterprise | USD | closed |
| INV-2026-0411 | Midmarket | USD | exception |
| INV-2026-0414 | SMB | USD | closed |
| INV-2026-0416 | Enterprise | USD | pending review |
| INV-2026-0418 | Midmarket | USD | exception |
| INV-2026-0420 | SMB | USD | closed |
| INV-2026-0423 | Enterprise | USD | closed |
| INV-2026-0426 | Midmarket | USD | closed |
| INV-2026-0429 | SMB | USD | exception |
| INV-2026-0431 | Enterprise | USD | closed |
| INV-2026-0434 | Midmarket | USD | pending review |
| INV-2026-0437 | SMB | USD | closed |
| INV-2026-0440 | Enterprise | USD | closed |
| INV-2026-0442 | Midmarket | USD | exception |
| INV-2026-0445 | SMB | USD | closed |

## CLI reference

The `bin/reconcile-ledger` command accepts a close period, source paths, and matching behavior flags. Flags are parsed by the internal runner before the warehouse connection is opened. The same flag names are used in CI fixtures and in the monthly close runbook.

```bash
bin/reconcile-ledger --period 2026-04 --source data/invoices/april.csv --payments data/payments/april.csv --dry-run
bin/reconcile-ledger --period 2026-04 --source data/invoices/april.csv --payments data/payments/april.csv --match-customers
bin/reconcile-ledger --period 2026-04 --source data/invoices/april.csv --payments data/payments/april.csv --match-invoices
bin/reconcile-ledger --period 2026-04 --source data/invoices/april.csv --payments data/payments/april.csv --match-payments
bin/reconcile-ledger --period 2026-04 --source data/invoices/april.csv --payments data/payments/april.csv --match-credits
bin/reconcile-ledger --period 2026-04 --source data/invoices/april.csv --payments data/payments/april.csv --match-adjustments
bin/reconcile-ledger --period 2026-04 --source data/invoices/april.csv --payments data/payments/april.csv --match-settlements
bin/reconcile-ledger --period 2026-04 --source data/invoices/april.csv --payments data/payments/april.csv --match-refunds
bin/reconcile-ledger --period 2026-04 --source data/invoices/april.csv --payments data/payments/april.csv --match-chargebacks
bin/reconcile-ledger --period 2026-04 --source data/invoices/april.csv --payments data/payments/april.csv --match-memos
bin/reconcile-ledger --period 2026-04 --source data/invoices/april.csv --payments data/payments/april.csv --match-batches
bin/reconcile-ledger --period 2026-04 --source data/invoices/april.csv --payments data/payments/april.csv --match-ledger-lines
bin/reconcile-ledger --period 2026-04 --source data/invoices/april.csv --payments data/payments/april.csv --match-tax-lines
bin/reconcile-ledger --period 2026-04 --source data/invoices/april.csv --payments data/payments/april.csv --match-fees
bin/reconcile-ledger --period 2026-04 --source data/invoices/april.csv --payments data/payments/april.csv --match-discounts
bin/reconcile-ledger --period 2026-04 --source data/invoices/april.csv --payments data/payments/april.csv --match-writeoffs
```

### Matching behavior

`--match-invoices` enables invoice-number-first matching. When this mode is active, the runner normalizes invoice identifiers from remittance memos, strips known processor prefixes, and compares the normalized value against the invoice register. If multiple payment rows reference the same invoice, the runner aggregates them before variance calculation. If no invoice identifier is present, the runner falls back to customer account and amount matching according to `config/reconciliation.yml`.

## Amount fixtures

The regression suite includes representative invoice totals and payment amounts. These values are intentionally small enough for manual review while still covering rounding, partial payment, overpayment, and fee-offset cases.

### Invoice total examples

| Fixture key | Invoice total | Notes |
|---|---:|---|
| total_case_001 | $184.12 | standard subscription |
| total_case_002 | $197.45 | prorated seat change |
| total_case_003 | $203.08 | tax-inclusive invoice |
| total_case_004 | $211.64 | discount applied |
| total_case_005 | $218.90 | usage add-on |
| total_case_006 | $224.17 | annual true-up |
| total_case_007 | $229.39 | exception fixture |
| total_case_008 | $236.52 | late fee included |
| total_case_009 | $241.06 | credit memo offset |
| total_case_010 | $248.73 | multi-line invoice |
| total_case_011 | $255.18 | regional tax variance |
| total_case_012 | $263.44 | reseller billing |
| total_case_013 | $271.09 | metered usage |
| total_case_014 | $286.31 | manual adjustment |
| total_case_015 | $294.80 | renewal invoice |
| total_case_016 | $307.25 | bundled services |

### Paid amount examples

| Fixture key | Paid amount | Notes |
|---|---:|---|
| paid_case_001 | $462.18 | combined remittance |
| paid_case_002 | $471.06 | processor batch split |
| paid_case_003 | $478.55 | partial plus credit |
| paid_case_004 | $486.20 | ACH settlement |
| paid_case_005 | $492.87 | card settlement |
| paid_case_006 | $498.14 | wire transfer |
| paid_case_007 | $503.73 | exception fixture |
| paid_case_008 | $509.66 | overpayment |
| paid_case_009 | $516.02 | multi-invoice payment |
| paid_case_010 | $523.49 | fee-adjusted deposit |
| paid_case_011 | $531.75 | lockbox import |
| paid_case_012 | $538.08 | reseller remittance |
| paid_case_013 | $544.91 | manual cash receipt |
| paid_case_014 | $552.36 | settlement correction |
| paid_case_015 | $559.04 | delayed capture |
| paid_case_016 | $566.88 | batch consolidation |

## Variance policy

A reconciliation row is considered balanced when the absolute variance is less than or equal to the configured tolerance for the currency. USD invoice rows use a default tolerance of `$0.01` unless the customer contract specifies a different rounding rule. Variances above tolerance are written to `reports/monthly/exceptions-YYYY-MM.csv` with the invoice identifier, payment identifier, customer account, invoice total, paid amount, and variance reason.

Common variance reasons include processor fees posted as cash reductions, customer overpayments, partial payments, credit memos applied after invoice issuance, chargebacks, and manual write-offs. The exception report is retained for seven years with the monthly close package.

## Configuration excerpt

```yaml
periods:
  active_close: 2026-04
  prior_close: 2026-03

matching:
  invoice_id_weight: 100
  customer_account_weight: 80
  amount_weight: 70
  settlement_batch_weight: 60
  memo_weight: 40

outputs:
  exception_report: reports/monthly/exceptions-2026-04.csv
  audit_report: reports/audit/reconciliation-audit-2026-04.json
  summary_report: reports/monthly/reconciliation-summary-2026-04.md
```

## Audit notes

The audit report records the command invocation, input file checksums, row counts, matched row counts, unmatched invoice counts, unmatched payment counts, and variance totals. The report does not store full card data, bank account numbers, or customer secrets. Processor transaction identifiers are retained only when required to support the close package and external audit sampling.
