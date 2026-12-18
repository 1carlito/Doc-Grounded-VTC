# Billing Reconciliation Ledger

Static workspace reference for the finance billing reconciliation queue. This document mirrors the monthly invoice ledger, customer account crosswalk, and payment application extracts used by the reconciliation service. Values are retained as exported from the billing warehouse and are not normalized for display.

## Repository Layout

```text
billing-recon/
  README.md
  data/
    may_invoice_batch.csv
    may_customer_accounts.csv
    may_payment_applications.csv
    reconciliation_notes.md
  jobs/
    import_invoices.sql
    match_payments.sql
    variance_report.sql
  reports/
    may_open_items.md
    may_exception_summary.md
```

## May Invoice Batch Reference

The following invoice identifiers are present in the May reconciliation batch. Each row represents an invoice header record from the billing export and is used as a stable reference key across the matching jobs.

| Batch Row | Invoice ID | Source System | Status |
|---:|---|---|---|
| 001 | INV-MAY-77486 | billing-core | posted |
| 002 | INV-MAY-77487 | billing-core | posted |
| 003 | INV-MAY-77488 | billing-core | posted |
| 004 | INV-MAY-77489 | billing-core | posted |
| 005 | INV-MAY-77490 | billing-core | posted |
| 006 | INV-MAY-77491 | billing-core | posted |
| 007 | INV-MAY-77492 | billing-core | posted |
| 008 | INV-MAY-77493 | billing-core | posted |
| 009 | INV-MAY-77494 | billing-core | posted |
| 010 | INV-MAY-77495 | billing-core | posted |
| 011 | INV-MAY-77496 | billing-core | posted |
| 012 | INV-MAY-77497 | billing-core | posted |
| 013 | INV-MAY-77498 | billing-core | posted |
| 014 | INV-MAY-77499 | billing-core | posted |
| 015 | INV-MAY-77500 | billing-core | posted |
| 016 | INV-MAY-77501 | billing-core | posted |

## Customer Account Crosswalk

Customer account numbers below are the account-level identifiers used by the receivables platform. The reconciliation process joins these values to invoice headers and payment application records.

| Crosswalk Row | Customer Account | Account Segment | Billing Region |
|---:|---|---|---|
| 101 | CUST-04-778114 | commercial | northeast |
| 102 | CUST-04-778115 | commercial | northeast |
| 103 | CUST-04-778116 | commercial | northeast |
| 104 | CUST-04-778117 | commercial | northeast |
| 105 | CUST-04-778118 | commercial | northeast |
| 106 | CUST-04-778119 | commercial | northeast |
| 107 | CUST-04-778120 | commercial | northeast |
| 108 | CUST-04-778121 | commercial | northeast |
| 109 | CUST-04-778122 | commercial | northeast |
| 110 | CUST-04-778123 | commercial | northeast |
| 111 | CUST-04-778124 | commercial | northeast |
| 112 | CUST-04-778125 | commercial | northeast |
| 113 | CUST-04-778126 | commercial | northeast |
| 114 | CUST-04-778127 | commercial | northeast |
| 115 | CUST-04-778128 | commercial | northeast |
| 116 | CUST-04-778129 | commercial | northeast |

## Invoice Total Extract

Invoice totals are stored as currency strings in the exported exception report. The values below are representative of the May open-item extract and retain the original two-decimal formatting.

| Extract Row | Invoice Total | Currency | Ledger Bucket |
|---:|---:|---|---|
| 201 | $1858.43 | USD | current |
| 202 | $1859.43 | USD | current |
| 203 | $1860.43 | USD | current |
| 204 | $1861.43 | USD | current |
| 205 | $1862.43 | USD | current |
| 206 | $1863.43 | USD | current |
| 207 | $1864.43 | USD | current |
| 208 | $1865.43 | USD | current |
| 209 | $1866.43 | USD | current |
| 210 | $1867.43 | USD | current |
| 211 | $1868.43 | USD | current |
| 212 | $1869.43 | USD | current |
| 213 | $1870.43 | USD | current |
| 214 | $1871.43 | USD | current |
| 215 | $1872.43 | USD | current |
| 216 | $1873.43 | USD | current |

## Payment Application Extract

Paid amounts are imported from the cash application feed after bank settlement. These amounts may represent single remittances, consolidated remittances, or unapplied cash later allocated to invoice-level records.

| Payment Row | Paid Amount | Currency | Application State |
|---:|---:|---|---|
| 301 | $21467.46 | USD | applied |
| 302 | $21468.46 | USD | applied |
| 303 | $21469.46 | USD | applied |
| 304 | $21470.46 | USD | applied |
| 305 | $21471.46 | USD | applied |
| 306 | $21472.46 | USD | applied |
| 307 | $21473.46 | USD | applied |
| 308 | $21474.46 | USD | applied |
| 309 | $21475.46 | USD | applied |
| 310 | $21476.46 | USD | applied |
| 311 | $21477.46 | USD | applied |
| 312 | $21478.46 | USD | applied |
| 313 | $21479.46 | USD | applied |
| 314 | $21480.46 | USD | applied |
| 315 | $21481.46 | USD | applied |
| 316 | $21482.46 | USD | applied |

## Reconciliation Notes

The May reconciliation workspace separates invoice header identifiers, customer account identifiers, invoice totals, and payment application amounts into independent extracts. Matching jobs consume these extracts through deterministic joins and variance calculations. Amount fields are compared as decimal currency values after import, while the source markdown and CSV references preserve the original string representation for auditability.

Known reconciliation categories include exact match, partial payment, overpayment, unapplied cash, duplicate remittance, and account mismatch. Exception reports are generated from the joined ledger after invoice totals and paid amounts are converted into numeric values by the import job.

## Import Contract

```yaml
invoice_batch_file: data/may_invoice_batch.csv
customer_account_file: data/may_customer_accounts.csv
payment_application_file: data/may_payment_applications.csv
currency: USD
period: 2024-05
matching_strategy: invoice_account_amount
variance_threshold: 0.00
```

## Field Definitions

| Field | Description |
|---|---|
| invoice_id | Invoice header identifier from the billing platform. |
| customer_account | Receivables account number associated with the invoice. |
| invoice_total | Total invoice amount before payment application. |
| paid_amount | Amount applied from the cash application feed. |
| application_state | Cash application status at extract time. |
| ledger_bucket | Aging or current-balance bucket assigned by receivables. |
