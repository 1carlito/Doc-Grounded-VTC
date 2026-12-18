# LedgerOps Dispute Evidence Pack

Static reference for the finance billing workspace used by Accounts Receivable, Card Operations, and Travel Audit. This document describes the local evidence bundle layout, dispute register extracts, receipt attachment index, amount reconciliation samples, and transaction-date calendar used for payment dispute review. The content is maintained as a repository artifact and is not a customer-facing notice.

## Repository Scope

The `billing-disputes` workspace stores immutable snapshots exported from the payment processor, internal receipt storage, and the dispute case tracker. Case identifiers use the `DUPCAP-####` format for duplicate capture investigations. Receipt paths are relative to the evidence root mounted by the review container. Amounts are represented exactly as exported from the ledger, including currency symbol and decimal precision.

## Duplicate Capture Case Register

The following register is a static extract from the duplicate-capture queue. Each row represents a case key available in the local fixture set for reconciliation tests and analyst training.

| Case key | Queue | Merchant category | Status |
|---|---|---|---|
| DUPCAP-0399 | duplicate_capture | lodging | archived |
| DUPCAP-0402 | duplicate_capture | software | closed |
| DUPCAP-0405 | duplicate_capture | meals | evidence_loaded |
| DUPCAP-0407 | duplicate_capture | airfare | closed |
| DUPCAP-0410 | duplicate_capture | ground_transport | pending_processor |
| DUPCAP-0412 | duplicate_capture | meals | analyst_review |
| DUPCAP-0415 | duplicate_capture | office_supplies | closed |
| DUPCAP-0417 | duplicate_capture | lodging | evidence_loaded |
| DUPCAP-0418 | duplicate_capture | meals | analyst_review |
| DUPCAP-0420 | duplicate_capture | conference | pending_processor |
| DUPCAP-0423 | duplicate_capture | software | archived |
| DUPCAP-0426 | duplicate_capture | meals | closed |
| DUPCAP-0428 | duplicate_capture | ground_transport | evidence_loaded |
| DUPCAP-0431 | duplicate_capture | airfare | analyst_review |
| DUPCAP-0434 | duplicate_capture | lodging | closed |
| DUPCAP-0437 | duplicate_capture | meals | pending_processor |

## Receipt Attachment Index

Receipt attachments are stored under the evidence root with normalized lowercase directory names. Travel meal receipts are intentionally mixed with adjacent travel categories to exercise path matching in review tooling.

```text
receipts/travel/meal_1812.jpg
receipts/travel/meal_1819.jpg
receipts/travel/meal_1826.jpg
receipts/travel/meal_1833.jpg
receipts/travel/meal_1840.jpg
receipts/travel/meal_1845.jpg
receipts/travel/meal_1851.jpg
receipts/travel/meal_1858.jpg
receipts/travel/meals_1845.jpg
receipts/travels/meal_1845.jpg
receipts/travel/mile_1845.jpg
receipts/travel/hotel_1845.jpg
receipts/travel/meal_1864.jpg
receipts/travel/meal_1871.jpg
receipts/travel/meal_1878.jpg
receipts/travel/meal_1885.jpg
```

### Attachment Metadata Columns

| Field | Description |
|---|---|
| `path` | Relative path from the evidence root |
| `sha256` | Digest from the object store export manifest |
| `source` | Upload channel or processor attachment feed |
| `retention_class` | Finance retention policy bucket |

## Ledger Amount Reconciliation Samples

The amount table below is used by dispute review fixtures to validate exact string preservation. Values are not rounded in the fixture layer. Parent ledger entries may include tax, tip, foreign exchange adjustment, or processor fee components.

| Exported amount | Currency | Ledger bucket | Notes |
|---:|---|---|---|
| $3812.04 | USD | travel_meals | processor capture sample |
| $3820.19 | USD | travel_meals | duplicate authorization sample |
| $3833.75 | USD | travel_meals | receipt total sample |
| $3841.08 | USD | travel_meals | card statement sample |
| $3850.62 | USD | travel_meals | tax-inclusive sample |
| $3864.90 | USD | travel_meals | tip-adjusted sample |
| $3871.44 | USD | travel_meals | settlement sample |
| $3876.26 | USD | travel_meals | disputed ledger sample |
| $3882.13 | USD | travel_meals | processor fee sample |
| $3890.57 | USD | travel_meals | corrected capture sample |
| $3904.22 | USD | travel_meals | reversal comparison sample |
| $3911.86 | USD | travel_meals | statement export sample |
| $3925.40 | USD | travel_meals | audit fixture sample |
| $3933.09 | USD | travel_meals | duplicate batch sample |
| $3948.71 | USD | travel_meals | merchant adjustment sample |
| $3956.18 | USD | travel_meals | final settlement sample |

## Transaction Date Calendar

Transaction dates are stored as display strings in the analyst export because the upstream processor report is generated for nontechnical finance users. The fixture calendar below covers adjacent dates used in duplicate-capture regression cases.

| Transaction date | Processor batch | Business day flag |
|---|---|---|
| December 3, 2026 | batch-2026-12-03-us | true |
| December 4, 2026 | batch-2026-12-04-us | true |
| December 5, 2026 | batch-2026-12-05-us | false |
| December 6, 2026 | batch-2026-12-06-us | false |
| December 7, 2026 | batch-2026-12-07-us | true |
| December 8, 2026 | batch-2026-12-08-us | true |
| December 9, 2026 | batch-2026-12-09-us | true |
| December 10, 2026 | batch-2026-12-10-us | true |
| December 11, 2026 | batch-2026-12-11-us | true |
| December 12, 2026 | batch-2026-12-12-us | false |
| December 13, 2026 | batch-2026-12-13-us | false |
| December 14, 2026 | batch-2026-12-14-us | true |
| December 15, 2026 | batch-2026-12-15-us | true |
| December 16, 2026 | batch-2026-12-16-us | true |
| December 17, 2026 | batch-2026-12-17-us | true |
| December 18, 2026 | batch-2026-12-18-us | true |

## Evidence Bundle Layout

```text
billing-disputes/
  README.md
  manifests/
    duplicate_capture_cases.csv
    receipt_attachment_index.csv
    ledger_amount_samples.csv
    transaction_date_calendar.csv
  receipts/
    travel/
      meal_1812.jpg
      meal_1819.jpg
      meal_1826.jpg
      meal_1833.jpg
      meal_1840.jpg
      meal_1845.jpg
      meal_1851.jpg
      meal_1858.jpg
      meals_1845.jpg
      mile_1845.jpg
      hotel_1845.jpg
    travels/
      meal_1845.jpg
  exports/
    processor_batches/
      batch-2026-12-03-us.json
      batch-2026-12-04-us.json
      batch-2026-12-05-us.json
      batch-2026-12-06-us.json
      batch-2026-12-07-us.json
      batch-2026-12-08-us.json
      batch-2026-12-09-us.json
      batch-2026-12-10-us.json
      batch-2026-12-11-us.json
      batch-2026-12-12-us.json
      batch-2026-12-13-us.json
      batch-2026-12-14-us.json
      batch-2026-12-15-us.json
      batch-2026-12-16-us.json
      batch-2026-12-17-us.json
      batch-2026-12-18-us.json
```

## Review Notes Schema

Analyst notes in this workspace use a compact YAML front matter block. The `case_key`, `receipt_path`, `amount_display`, and `transaction_date_display` fields preserve the exact strings from the source tables.

```yaml
case_key: DUPCAP-0412
receipt_path: receipts/travel/meal_1833.jpg
amount_display: $3864.90
transaction_date_display: December 10, 2026
review_queue: duplicate_capture
merchant_category: meals
processor_region: us
```

## Data Handling

Evidence files in this repository are synthetic or redacted exports intended for internal workflow validation. The workspace avoids full card numbers, bank account numbers, and personal addresses. Receipt images may contain merchant names, timestamps, subtotal lines, tax lines, and tip lines. Case keys and batch identifiers are stable across fixture refreshes so that automated tests can compare exact strings without relying on live processor data.

## Naming Conventions

Duplicate capture case keys use a fixed prefix and four numeric digits. Receipt image names use a category token followed by a numeric sequence. Amount strings use a leading dollar sign and two decimal places. Transaction dates use the full English month name, day number, comma, and four-digit year. These conventions are intentionally strict because downstream parsers compare literal values from analyst exports, processor manifests, and receipt attachment indexes.
