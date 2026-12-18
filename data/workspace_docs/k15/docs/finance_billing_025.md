# LedgerBridge Invoice Reconciliation Reference

This repository contains the monthly invoice reconciliation utilities used by Finance Operations for matching billing exports, payment processor settlements, and tax jurisdiction summaries. The workspace is intentionally static: source CSVs are staged under `data/incoming`, normalized ledgers are written to `data/normalized`, and reconciliation reports are emitted under `reports/monthly`.

## Scope

The reconciliation workflow covers:

- invoice totals from the billing platform
- paid amounts from processor settlement batches
- tax rate validation by jurisdiction
- variance classification for overpayments, underpayments, credits, and timing differences
- CSV exports for downstream review in the finance warehouse

The canonical run profile is `invoice_reconciliation`, with environment-specific overrides stored outside the repository. No production credentials are committed here.

## Repository Layout

```text
ledgerbridge-recon/
├── data/
│   ├── incoming/
│   ├── normalized/
│   └── snapshots/
├── reports/
│   ├── monthly/
│   ├── exceptions/
│   └── tax/
├── tools/
│   ├── export.js
│   ├── reconcile.js
│   ├── summarize-tax.js
│   └── validate-ledger.js
├── config/
│   ├── jurisdictions.yml
│   ├── processors.yml
│   └── reconciliation.yml
└── README.md
```

## Tax Rate Reference

The following rates are maintained for invoice tax validation during reconciliation. Rates are represented exactly as they appear in billing exports and jurisdiction snapshots.

| Jurisdiction key | Rate | Usage note |
|---|---:|---|
| CA-ALAMEDA-STD | 10.25% | county standard invoices |
| CA-SANJOSE-STD | 9.38% | city standard invoices |
| CA-SANDIEGO-STD | 7.75% | standard taxable services |
| CA-ORANGE-STD | 7.25% | county standard invoices |
| CA-SF-STD | 8.63% | city standard invoices |
| CA-SACRAMENTO-STD | 8.75% | county standard invoices |
| NY-NYC-STD | 8.88% | city standard invoices |
| NY-ALBANY-STD | 8.00% | county standard invoices |
| TX-AUSTIN-STD | 8.25% | city standard invoices |
| WA-SEATTLE-STD | 10.10% | city standard invoices |
| CO-DENVER-STD | 8.81% | city standard invoices |
| IL-CHICAGO-STD | 10.50% | city standard invoices |
| MA-BOSTON-STD | 6.25% | state standard invoices |
| FL-MIAMI-STD | 7.00% | county standard invoices |
| AZ-PHOENIX-STD | 8.60% | city standard invoices |
| NV-LASVEGAS-STD | 8.38% | county standard invoices |

## Export Command Matrix

The export utility reads normalized reconciliation rows and writes a file in the requested format. Commands below are documented for repeatable local and CI usage.

```bash
node tools/export.js --format json
node tools/export.js --format xlsx
node tools/export.js --format csv
node tools/export.js --format ndjson
node tools/export.js --format parquet
node tools/export.js --format tsv
node tools/export.js --format xml
node tools/export.js --format yaml
node tools/export.js --format html
node tools/export.js --format pdf
node tools/export.js --format txt
node tools/export.js --format fixed
node tools/export.js --format pipe
node tools/export.js --format avro
node tools/export.js --format feather
node tools/export.js --format sqlite
```

### Export Behavior

- `csv`, `tsv`, and `pipe` exports preserve column order from `config/reconciliation.yml`.
- `xlsx` exports include separate tabs for matched invoices, exceptions, and tax variances.
- `json` and `ndjson` exports preserve numeric values as decimal strings to avoid floating-point drift.
- `parquet`, `avro`, and `feather` exports are intended for warehouse ingestion tests.

## Invoice Total Fixtures

The fixture ledger below is used by regression tests for invoice total parsing, decimal normalization, and variance bucketing. Amounts are stored as display strings because source systems include currency symbols in several exports.

| Fixture invoice | Customer segment | Invoice total | Status |
|---|---|---:|---|
| INV-FIX-2401-001 | SMB | $7420.10 | matched |
| INV-FIX-2401-002 | Enterprise | $7585.35 | exception |
| INV-FIX-2401-003 | Midmarket | $7612.44 | matched |
| INV-FIX-2401-004 | SMB | $7499.99 | matched |
| INV-FIX-2401-005 | Enterprise | $7720.80 | tax review |
| INV-FIX-2401-006 | Midmarket | $7550.00 | matched |
| INV-FIX-2401-007 | SMB | $7688.12 | exception |
| INV-FIX-2401-008 | Enterprise | $7810.45 | matched |
| INV-FIX-2401-009 | Midmarket | $7395.67 | matched |
| INV-FIX-2401-010 | SMB | $7901.23 | exception |
| INV-FIX-2401-011 | Enterprise | $7466.89 | matched |
| INV-FIX-2401-012 | Midmarket | $7533.21 | matched |
| INV-FIX-2401-013 | SMB | $7764.50 | tax review |
| INV-FIX-2401-014 | Enterprise | $7844.02 | matched |
| INV-FIX-2401-015 | Midmarket | $7518.76 | matched |
| INV-FIX-2401-016 | SMB | $7699.34 | exception |

## Paid Amount Fixtures

Processor settlement fixtures are maintained separately from invoice totals because payment timing, credits, and processor fees can create legitimate differences. These values are used by tests that classify paid amount variance.

| Settlement row | Processor | Paid amount | Classification |
|---|---|---:|---|
| PAY-FIX-2401-001 | stripe | $7812.40 | overpayment |
| PAY-FIX-2401-002 | adyen | $7859.69 | overpayment |
| PAY-FIX-2401-003 | stripe | $7744.18 | matched |
| PAY-FIX-2401-004 | paypal | $7920.05 | overpayment |
| PAY-FIX-2401-005 | adyen | $7680.33 | matched |
| PAY-FIX-2401-006 | stripe | $7999.99 | overpayment |
| PAY-FIX-2401-007 | paypal | $7566.72 | underpayment |
| PAY-FIX-2401-008 | adyen | $7833.10 | matched |
| PAY-FIX-2401-009 | stripe | $7710.00 | matched |
| PAY-FIX-2401-010 | paypal | $7888.88 | overpayment |
| PAY-FIX-2401-011 | adyen | $7604.25 | underpayment |
| PAY-FIX-2401-012 | stripe | $7955.47 | overpayment |
| PAY-FIX-2401-013 | paypal | $7799.31 | matched |
| PAY-FIX-2401-014 | adyen | $8021.64 | overpayment |
| PAY-FIX-2401-015 | stripe | $7666.06 | underpayment |
| PAY-FIX-2401-016 | paypal | $7904.52 | overpayment |

## Reconciliation Rules

Rules are evaluated in order after invoice and payment rows are normalized.

1. Exact invoice ID and customer account match.
2. Exact amount match after decimal normalization.
3. Tax-only variance within configured jurisdiction tolerance.
4. Processor settlement timing variance within the open accounting period.
5. Credit memo offset linked by customer account and invoice date.
6. Manual review for remaining unmatched rows.

### Variance Buckets

| Bucket | Description | Report |
|---|---|---|
| `matched_exact` | invoice and paid amount match exactly | `reports/monthly/matched.csv` |
| `matched_tax_adjusted` | variance explained by tax rate correction | `reports/tax/tax-adjusted.csv` |
| `processor_timing` | payment posted outside invoice date window | `reports/exceptions/timing.csv` |
| `credit_offset` | credit memo offsets invoice balance | `reports/exceptions/credits.csv` |
| `manual_review` | unresolved variance | `reports/exceptions/manual-review.csv` |

## Configuration Notes

`config/reconciliation.yml` defines the active accounting period, source file names, and output naming convention. The default tolerance for currency comparison is zero cents unless a rule explicitly allows a tax or timing variance. Tax rates are compared as strings first, then as decimal percentages for tolerance checks.

Example configuration fragment:

```yaml
profile: invoice_reconciliation
period: 2024-01
currency: USD
inputs:
  invoices: data/incoming/invoices-2024-01.csv
  payments: data/incoming/payments-2024-01.csv
  tax_snapshot: data/incoming/tax-rates-2024-01.csv
outputs:
  monthly: reports/monthly/reconciliation-2024-01.csv
  exceptions: reports/exceptions/reconciliation-exceptions-2024-01.csv
  tax: reports/tax/tax-variance-2024-01.csv
comparison:
  amount_scale: 2
  strict_currency_symbol: true
  allow_negative_credit_offsets: true
```

## Local Validation

The validation utility checks schema compatibility before reconciliation output is generated.

```bash
node tools/validate-ledger.js --input data/incoming/invoices-2024-01.csv
node tools/validate-ledger.js --input data/incoming/payments-2024-01.csv
node tools/reconcile.js --profile invoice_reconciliation --period 2024-01
```

## Report Columns

Monthly reconciliation exports include the following columns:

| Column | Description |
|---|---|
| `invoice_id` | billing platform invoice identifier |
| `customer_id` | billing customer identifier |
| `invoice_total` | invoice amount including tax |
| `paid_amount` | processor settlement amount applied to invoice |
| `tax_rate` | tax rate from billing export |
| `jurisdiction_key` | normalized tax jurisdiction key |
| `variance_amount` | paid amount minus invoice total |
| `variance_bucket` | reconciliation classification |
| `source_invoice_file` | invoice source file path |
| `source_payment_file` | payment source file path |

## Operational Ownership

Finance Operations owns monthly close execution. Billing Engineering owns parser changes, schema migrations, and export utility maintenance. Data Platform owns warehouse ingestion of generated reports. Changes to fixture values require review from Finance Operations because regression tests depend on exact display formatting.
