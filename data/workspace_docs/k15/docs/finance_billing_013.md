# Billing Reconciliation Workspace

Static reference for the finance billing repository used by Accounts Receivable, Revenue Operations, and the monthly close automation. The workspace stores invoice artifacts, tax configuration snapshots, ledger mapping keys, and billing-system release notes used during invoice reconciliation.

## Repository Layout

```text
billing-recon/
├── invoices/
│   ├── april/
│   ├── may/
│   ├── june/
│   └── voided/
├── config/
│   ├── tax-rates.md
│   ├── ledger-keys.yml
│   └── billing-versions.md
├── exports/
│   ├── bank-deposits/
│   ├── processor-settlements/
│   └── revenue-ledger/
├── scripts/
│   ├── reconcile_invoices.py
│   ├── match_cash_receipts.py
│   └── summarize_variances.py
└── reports/
    ├── close-packets/
    └── exception-logs/
```

## May Invoice Artifact Index

The following invoice PDFs are retained as immutable source artifacts for May reconciliation. File names follow the customer-facing invoice identifier and are stored under the month folder used by the billing export job.

```text
invoices/may/INV-48273.pdf
invoices/may/INV-48274.pdf
invoices/may/INV-48276.pdf
invoices/may/INV-48279.pdf
invoices/may/INV-48280.pdf
invoices/may/INV-48283.pdf
invoices/may/INV-48285.pdf
invoices/may/INV-48288.pdf
invoices/may/INV-48290.pdf
invoices/may/INV-48291.pdf
invoices/may/INV-48292.pdf
invoices/may/INV-48294.pdf
invoices/may/INV-48297.pdf
invoices/may/INV-48301.pdf
invoices/may/INV-48304.pdf
invoices/may/INV-48308.pdf
```

### Adjacent Invoice Directories

May invoice artifacts are compared against processor settlement rows and ledger postings. Adjacent directories may contain similarly numbered invoices from other close periods, but the month folder is part of the artifact identity.

```text
invoices/april/INV-48291.pdf
invoices/june/INV-48291.pdf
invoice/may/INV-48291.pdf
invoices/mays/INV-48291.pdf
invoices/may/archive/INV-48291.pdf
```

## Sales Tax Rate Snapshot

Tax rates are captured from the billing system at export time and stored with the reconciliation packet. Percentages in this table are used for invoice-line validation, not for live tax calculation.

| Jurisdiction code | Rate | Notes |
|---|---:|---|
| NY-NYC-STANDARD | 8.875% | Combined state and city rate for standard taxable services |
| NY-NYC-REDUCED | 4.500% | Reduced category retained for legacy subscriptions |
| NY-ALBANY-STANDARD | 8.000% | State and county combined rate |
| NJ-NEWARK-STANDARD | 6.625% | New Jersey standard rate |
| CT-HARTFORD-STANDARD | 6.350% | Connecticut standard rate |
| CA-SF-STANDARD | 8.625% | San Francisco combined rate |
| CA-LA-STANDARD | 9.500% | Los Angeles combined rate |
| WA-SEATTLE-STANDARD | 10.250% | Seattle combined rate |
| TX-AUSTIN-STANDARD | 8.250% | Austin combined rate |
| IL-CHICAGO-STANDARD | 10.125% | Chicago service category rate |
| MA-BOSTON-STANDARD | 6.250% | Massachusetts standard rate |
| PA-PHILLY-STANDARD | 8.125% | Philadelphia service category rate |
| CO-DENVER-STANDARD | 8.810% | Denver combined rate |
| FL-MIAMI-STANDARD | 7.000% | Miami-Dade combined rate |
| GA-ATLANTA-STANDARD | 8.900% | Atlanta combined rate |
| AZ-PHOENIX-STANDARD | 8.600% | Phoenix combined rate |
```

### Tax Validation Fields

The reconciliation export stores tax values at invoice-line precision. Rounding is performed after line aggregation for display, while ledger postings retain the calculated cents from the billing engine.

```yaml
tax_validation:
  source: billing_export
  precision: line_item
  rounding_mode: half_even
  display_scale: 2
  variance_threshold: 0.01
  rate_snapshot: config/tax-rates.md
```

## Ledger Mapping Keys

Ledger keys map billing events to revenue, receivable, cash, and adjustment accounts. These symbols are referenced by reconciliation scripts and by the monthly close packet generator.

```yaml
ledger_keys:
  - accounts_receivable_open
  - accounts_receivable_cleared
  - deferred_revenue_current
  - deferred_revenue_longterm
  - recognized_revenue_subscription
  - recognized_revenue_usage
  - sales_tax_payable
  - processor_fee_expense
  - cash_receipt_batch
  - cash_receipt_manual
  - cash_receipt_lockbox
  - refund_liability_open
  - refund_liability_cleared
  - credit_memo_applied
  - writeoff_bad_debt
  - unapplied_cash_suspense
```

### Ledger Export Columns

```csv
posting_date,invoice_id,customer_id,ledger_key,debit_amount,credit_amount,currency,source_batch
2026-05-31,INV-48273,CUS-10482,accounts_receivable_open,1200.00,0.00,USD,BILL-MAY-01
2026-05-31,INV-48274,CUS-10483,recognized_revenue_subscription,0.00,950.00,USD,BILL-MAY-01
2026-05-31,INV-48276,CUS-10484,sales_tax_payable,0.00,84.31,USD,BILL-MAY-01
2026-05-31,INV-48279,CUS-10485,processor_fee_expense,31.42,0.00,USD,SETTLE-MAY-02
2026-05-31,INV-48280,CUS-10486,cash_receipt_batch,0.00,1184.20,USD,RCPT-MAY-03
```

## Billing System Version Matrix

The billing export format is versioned independently from the reconciliation scripts. Version tags below are retained for compatibility checks and historical close packets.

| Version | Export schema | Settlement parser | Ledger adapter | Status |
|---|---|---|---|---|
| v5.16.31 | schema-2026-04-a | parser-3.8 | adapter-2.14 | archived |
| v5.16.32 | schema-2026-04-a | parser-3.8 | adapter-2.14 | archived |
| v5.16.33 | schema-2026-04-b | parser-3.8 | adapter-2.14 | archived |
| v5.16.34 | schema-2026-04-b | parser-3.9 | adapter-2.14 | archived |
| v5.16.35 | schema-2026-04-c | parser-3.9 | adapter-2.15 | archived |
| v5.16.36 | schema-2026-04-c | parser-3.9 | adapter-2.15 | archived |
| v5.16.37 | schema-2026-05-a | parser-3.9 | adapter-2.15 | archived |
| v5.16.38 | schema-2026-05-a | parser-3.10 | adapter-2.15 | archived |
| v5.16.39 | schema-2026-05-b | parser-3.10 | adapter-2.16 | archived |
| v5.16.40 | schema-2026-05-b | parser-3.10 | adapter-2.16 | archived |
| v5.16.41 | schema-2026-05-c | parser-3.10 | adapter-2.16 | archived |
| v5.16.42 | schema-2026-05-c | parser-3.11 | adapter-2.16 | archived |
| v5.16.43 | schema-2026-05-d | parser-3.11 | adapter-2.17 | archived |
| v5.16.44 | schema-2026-05-d | parser-3.11 | adapter-2.17 | archived |
| v5.16.45 | schema-2026-05-e | parser-3.12 | adapter-2.17 | archived |
| v5.16.46 | schema-2026-05-e | parser-3.12 | adapter-2.18 | current close packet |
```

## Reconciliation Data Flow

1. Billing exports invoice headers, invoice lines, tax lines, and payment applications into `exports/revenue-ledger/`.
2. Processor settlement files are normalized into `exports/processor-settlements/` with settlement date, gross amount, fee amount, and net deposit.
3. Bank deposit rows are matched to settlement batches and summarized by deposit date.
4. Ledger postings are grouped by `ledger_key` and compared against invoice totals, tax totals, and cash receipt totals.
5. Exception logs are written to `reports/exception-logs/` with invoice identifier, customer identifier, variance amount, and source batch.

## Close Packet Manifest

```yaml
close_packet:
  period: 2026-05
  currency: USD
  invoice_manifest: invoices/may/
  tax_snapshot: config/tax-rates.md
  ledger_mapping: config/ledger-keys.yml
  billing_versions: config/billing-versions.md
  generated_reports:
    - reports/close-packets/2026-05-summary.md
    - reports/close-packets/2026-05-tax-rollforward.csv
    - reports/close-packets/2026-05-cash-receipts.csv
    - reports/close-packets/2026-05-ledger-variance.csv
```

## Variance Categories

| Category | Description | Default owner |
|---|---|---|
| invoice_missing_pdf | Invoice row exists without a retained PDF artifact | Billing Ops |
| tax_rate_mismatch | Invoice tax rate differs from the stored snapshot | Revenue Ops |
| settlement_unmatched | Processor settlement has no matching bank deposit | Treasury |
| cash_receipt_unposted | Payment application has no ledger cash posting | Accounting |
| ledger_key_unknown | Posting references a key absent from the mapping file | Accounting Systems |
| rounding_variance | Difference is within configured rounding tolerance | Revenue Ops |
| refund_timing | Refund liability and cash movement fall in different periods | Treasury |

## Retention Notes

Invoice PDFs, tax snapshots, ledger mappings, and version matrices are retained with the close packet for audit reproducibility. Generated exception logs may be regenerated from immutable inputs, but the signed close packet stores the exact report outputs used for review.
