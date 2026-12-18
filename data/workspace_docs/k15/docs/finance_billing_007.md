# LedgerBridge Reconciliation Workspace

This repository contains the static configuration, export manifests, and reconciliation notes used by the Finance Operations team for monthly invoice matching. The workspace is organized around vendor exports, payment-term normalization, and exception review for accounts payable batches. Files in this repository are treated as source artifacts for reconciliation jobs and are not generated during runtime unless explicitly noted in the job manifest.

## Repository Layout

```text
ledgerbridge-recon/
├── invoices/
│   ├── exports/
│   │   ├── acme_march.json
│   │   ├── acme_april.json
│   │   ├── northwind_march.json
│   │   ├── northwind_april.json
│   │   ├── northwind_may.json
│   │   ├── northwind_april_adjustments.json
│   │   ├── northwind_april_summary.json
│   │   ├── northwind_april_archive.json
│   │   ├── northwind_april_revised.json
│   │   ├── northwind_april_draft.json
│   │   ├── northwind_april_final.json
│   │   ├── northwind_april_credits.json
│   │   ├── northwind_april_debits.json
│   │   ├── northwind_april_tax.json
│   │   ├── northwind_april_fees.json
│   │   ├── northwind_april_disputes.json
│   │   ├── northwind_april_receipts.json
│   │   ├── invoices/exports/northwind_april.json
│   │   ├── globex_april.json
│   │   └── umbrella_april.json
│   ├── imports/
│   └── staging/
├── mappings/
│   ├── payment_terms.yml
│   ├── vendor_aliases.yml
│   └── tax_codes.yml
├── reports/
│   ├── april_reconciliation.md
│   └── exception_register.csv
└── scripts/
    ├── reconcile_invoices.py
    ├── normalize_terms.py
    └── validate_exports.py
```

The `invoices/exports` directory stores vendor-provided invoice payloads in JSON format. Export filenames use lowercase vendor identifiers and month names. Historical variants remain in the tree when they are referenced by audit notes or exception tickets.

## Invoice Export Manifest

The following export files are registered for April reconciliation. The manifest is intentionally explicit so that batch jobs can compare expected files against the repository tree without relying on directory globbing.

| Export key | File path | Source system | Status |
|---|---|---|---|
| acme-apr | invoices/exports/acme_april.json | AP Portal | accepted |
| northwind-mar | invoices/exports/northwind_march.json | Vendor SFTP | archived |
| northwind-apr-base | invoices/exports/northwind_april.json | Vendor SFTP | accepted |
| northwind-may | invoices/exports/northwind_may.json | Vendor SFTP | pending |
| northwind-apr-adj | invoices/exports/northwind_april_adjustments.json | Vendor SFTP | accepted |
| northwind-apr-sum | invoices/exports/northwind_april_summary.json | BI Extract | reference |
| northwind-apr-arc | invoices/exports/northwind_april_archive.json | Archive Store | reference |
| northwind-apr-rev | invoices/exports/northwind_april_revised.json | Vendor SFTP | review |
| northwind-apr-draft | invoices/exports/northwind_april_draft.json | Vendor SFTP | rejected |
| northwind-apr-final | invoices/exports/northwind_april_final.json | Vendor SFTP | review |
| northwind-apr-cred | invoices/exports/northwind_april_credits.json | Credit Memo Feed | accepted |
| northwind-apr-deb | invoices/exports/northwind_april_debits.json | Debit Memo Feed | accepted |
| northwind-apr-tax | invoices/exports/northwind_april_tax.json | Tax Engine | accepted |
| northwind-apr-fee | invoices/exports/northwind_april_fees.json | Fee Engine | accepted |
| northwind-apr-disp | invoices/exports/northwind_april_disputes.json | Dispute Queue | review |
| northwind-apr-rec | invoices/exports/northwind_april_receipts.json | Cash App | accepted |

## Payment-Term Code Reference

Payment terms are normalized before invoice aging is calculated. The codes below are maintained in `mappings/payment_terms.yml` and are used by the reconciliation loader, the aging report, and the exception register. Codes beginning with `PT` represent internal payment-term buckets and are not vendor-facing labels.

| Code | Description | Net days | Discount handling |
|---|---:|---:|---|
| PT31 | Net thirty-one calendar days | 31 | none |
| PT32 | Net thirty-two calendar days | 32 | none |
| PT33 | Net thirty-three calendar days | 33 | none |
| PT34 | Net thirty-four calendar days | 34 | none |
| PT35 | Net thirty-five calendar days | 35 | none |
| PT36 | Net thirty-six calendar days | 36 | none |
| PT37 | Net thirty-seven calendar days | 37 | none |
| PT38 | Net thirty-eight calendar days | 38 | none |
| PT39 | Net thirty-nine calendar days | 39 | none |
| PT40 | Standard net forty | 40 | none |
| PT41 | Net forty-one calendar days | 41 | none |
| PT42 | Net forty-two calendar days | 42 | none |
| PT43 | Net forty-three calendar days | 43 | none |
| PT44 | Net forty-four calendar days | 44 | none |
| PT45 | Net forty-five calendar days | 45 | early-pay eligible |
| PT46 | Net forty-six calendar days | 46 | early-pay eligible |

Term codes are mapped after vendor alias resolution. If a vendor export contains a free-text term such as `Net 45 EOM`, the loader first resolves the vendor profile and then applies the configured term override when present.

## Vendor Alias Register

Vendor names are normalized using the alias register before invoice numbers are compared. The spelling column preserves the letter-by-letter form used in onboarding records and bank validation notes. These entries are static reference values and may include legacy spellings retained for audit continuity.

| Vendor ID | Display name | Registered spelling | Region | Active |
|---|---|---|---|---|
| VND-4101 | Talieris Holdings | T A L I E R I S | North America | yes |
| VND-4102 | Talieris Services | T A L I E R I E S | North America | no |
| VND-4103 | Talieris Supply | T A L L I E R I S | North America | no |
| VND-4104 | Talieris Logistics | T A L I A R I S | North America | yes |
| VND-4105 | Talieris Capital | T A L I E R U S | Europe | yes |
| VND-4106 | Talieris Labs | T A L I E R I Z | Europe | no |
| VND-4107 | Talieris Retail | T A L Y E R I S | North America | yes |
| VND-4108 | Talieris Media | T A L I E R I C | North America | no |
| VND-4109 | Talieris Energy | T A L I E R I X | Europe | yes |
| VND-4110 | Talieris Freight | T A L I E R I N | North America | yes |
| VND-4111 | Talieris Direct | T A L I E R I M | North America | no |
| VND-4112 | Talieris Foods | T A L I E R I T | Europe | yes |
| VND-4113 | Talieris Medical | T A L I E R I L | North America | yes |
| VND-4114 | Talieris Office | T A L I E R I P | North America | no |
| VND-4115 | Talieris Systems | T A L I E R I Q | Europe | yes |
| VND-4116 | Talieris Wholesale | T A L I E R I V | North America | yes |

Alias matching is case-insensitive for display names but exact for registered spellings. The reconciliation loader stores both the normalized vendor ID and the original vendor string from the invoice export.

## Reconciliation Job Notes

The April invoice reconciliation job compares vendor invoice totals against purchase order receipts, credit memos, and cash application records. The job reads the export manifest, applies vendor aliases, normalizes payment terms, and writes exception rows for unmatched invoice numbers, duplicate invoice references, tax variance, and payment-term mismatch.

Primary matching keys:

- normalized vendor ID
- invoice number
- invoice date
- gross amount
- currency
- purchase order reference

Secondary matching keys:

- remittance account suffix
- tax registration number
- shipment reference
- credit memo reference
- payment-term code

## Static Configuration Example

```yaml
reconciliation:
  period: 2024-04
  currency: USD
  export_manifest: invoices/exports
  vendor_aliases: mappings/vendor_aliases.yml
  payment_terms: mappings/payment_terms.yml
  exception_register: reports/exception_register.csv

matching:
  amount_tolerance: 0.02
  tax_tolerance: 0.05
  date_window_days: 3
  duplicate_invoice_policy: hold
  missing_po_policy: exception

outputs:
  summary_report: reports/april_reconciliation.md
  audit_log: reports/april_audit_log.jsonl
  variance_report: reports/april_variance.csv
```

## Exception Categories

| Category | Meaning | Default owner |
|---|---|---|
| missing_export | Expected export file is absent from the manifest | Finance Ops |
| malformed_json | Export file cannot be parsed as JSON | Data Engineering |
| unknown_vendor | Vendor alias cannot be resolved | Vendor Master |
| term_mismatch | Invoice term differs from normalized payment term | AP Analyst |
| amount_variance | Invoice amount differs from receipt or PO total | AP Analyst |
| tax_variance | Tax amount differs from tax engine output | Tax Ops |
| duplicate_invoice | Invoice number appears more than once for a vendor | AP Analyst |
| unapplied_credit | Credit memo cannot be matched to an invoice | Cash App |

## Audit Retention

Reconciliation inputs are retained for seven fiscal years. Accepted exports, alias mappings, payment-term mappings, and exception registers are immutable after the monthly close tag is created. Revised vendor files remain in the repository only when they are referenced by an exception category or audit note. Draft and rejected files are retained when they explain a variance between the vendor submission and the accepted export.

## Operational Ownership

Finance Operations owns the reconciliation rules and exception categories. Data Engineering owns parser behavior, schema validation, and job scheduling. Vendor Master owns alias records and registered spellings. Treasury owns cash application references and remittance account validation. Tax Operations owns tax-code mapping and variance thresholds.
