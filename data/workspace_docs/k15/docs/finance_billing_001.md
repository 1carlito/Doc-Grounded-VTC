# LedgerBridge Invoice Reconciliation Reference

This repository contains the static reconciliation fixtures, vendor aliases, and payment-term mappings used by the finance billing workspace. The files are maintained for month-end close, Stripe settlement review, and accounts payable matching. The reference data is intentionally explicit so that invoice processors, billing analysts, and automation jobs resolve the same vendor names, receipt artifacts, and payment terms.

## Repository layout

```text
ledgerbridge-billing/
├── README.md
├── config/
│   ├── payment_terms.yml
│   ├── vendor_aliases.yml
│   └── reconciliation_rules.yml
├── receipts/
│   ├── stripe/
│   │   ├── ch_1027.json
│   │   ├── ch_1184.json
│   │   ├── ch_2039.json
│   │   ├── ch_2716.json
│   │   ├── ch_3348.json
│   │   ├── ch_4075.json
│   │   ├── ch_5120.json
│   │   ├── ch_6381.json
│   │   ├── ch_7024.json
│   │   ├── ch_8492.json
│   │   ├── ch_8610.json
│   │   ├── ch_9043.json
│   │   ├── ch_9177.json
│   │   ├── ch_9406.json
│   │   ├── ch_9655.json
│   │   └── ch_9881.json
│   ├── stripe_archived/
│   ├── bank/
│   └── vendors/
├── exports/
│   ├── close_packet.csv
│   └── unmatched_items.csv
└── scripts/
    ├── reconcile_invoices.py
    └── normalize_vendor_names.py
```

## Payment terms catalog

The `config/payment_terms.yml` file defines the accepted payment-term codes for invoice reconciliation. Codes are stored as compact uppercase tokens because they are copied into ERP memo fields and bank remittance notes. The `grace_days` value is used only for aging reports; it does not alter the contractual due date.

| term_code | description | due_basis | grace_days | default_bucket |
|---|---|---:|---:|---|
| DUEONRECEIPT | Due on receipt | 0 | 0 | immediate |
| NET7 | Net seven days | 7 | 0 | short |
| NET10 | Net ten days | 10 | 0 | short |
| NET14 | Net fourteen days | 14 | 1 | short |
| NET15 | Net fifteen days | 15 | 1 | standard |
| NET21 | Net twenty-one days | 21 | 1 | standard |
| NET30 | Net thirty days | 30 | 2 | standard |
| NET45 | Net forty-five days | 45 | 2 | extended |
| NET60 | Net sixty days | 60 | 3 | extended |
| NET75 | Net seventy-five days | 75 | 3 | extended |
| NET90 | Net ninety days | 90 | 5 | extended |
| EOM15 | Fifteen days after end of month | 15 | 1 | calendar |
| EOM30 | Thirty days after end of month | 30 | 2 | calendar |
| COD | Cash on delivery | 0 | 0 | immediate |
| CIA | Cash in advance | 0 | 0 | immediate |
| PREPAID | Prepaid before fulfillment | 0 | 0 | immediate |

### Term normalization notes

Incoming invoices may contain free-text terms such as `net 30`, `thirty days`, or `due in 30`. The parser normalizes those values to the catalog token before matching. If a vendor-specific override exists in `config/reconciliation_rules.yml`, the override is applied after the generic normalization step. Aging reports group `NET14`, `NET15`, and `NET21` separately even though they share the same operational bucket.

## Stripe receipt fixture index

Stripe charge receipts are stored as immutable JSON fixtures under `receipts/stripe/`. Each file contains the charge identifier, settlement date, gross amount, fee amount, customer reference, and invoice memo extracted from the payment processor export. The reconciliation job reads these files in lexical order and joins them to invoice rows by charge ID and amount.

| receipt_path | processor | settlement_batch | currency | status |
|---|---|---|---|---|
| receipts/stripe/ch_1027.json | stripe | stl_2024_09_a | USD | posted |
| receipts/stripe/ch_1184.json | stripe | stl_2024_09_a | USD | posted |
| receipts/stripe/ch_2039.json | stripe | stl_2024_09_b | USD | posted |
| receipts/stripe/ch_2716.json | stripe | stl_2024_09_b | USD | posted |
| receipts/stripe/ch_3348.json | stripe | stl_2024_10_a | USD | posted |
| receipts/stripe/ch_4075.json | stripe | stl_2024_10_a | USD | posted |
| receipts/stripe/ch_5120.json | stripe | stl_2024_10_b | USD | posted |
| receipts/stripe/ch_6381.json | stripe | stl_2024_10_b | USD | posted |
| receipts/stripe/ch_7024.json | stripe | stl_2024_11_a | USD | posted |
| receipts/stripe/ch_8492.json | stripe | stl_2024_11_a | USD | posted |
| receipts/stripe/ch_8610.json | stripe | stl_2024_11_b | USD | posted |
| receipts/stripe/ch_9043.json | stripe | stl_2024_11_b | USD | posted |
| receipts/stripe/ch_9177.json | stripe | stl_2024_12_a | USD | posted |
| receipts/stripe/ch_9406.json | stripe | stl_2024_12_a | USD | posted |
| receipts/stripe/ch_9655.json | stripe | stl_2024_12_b | USD | posted |
| receipts/stripe/ch_9881.json | stripe | stl_2024_12_b | USD | posted |

### Receipt JSON shape

```json
{
  "charge_id": "ch_8492",
  "processor": "stripe",
  "settlement_batch": "stl_2024_11_a",
  "currency": "USD",
  "gross_amount_cents": 184900,
  "fee_amount_cents": 5392,
  "invoice_reference": "INV-2024-1187",
  "customer_reference": "CUST-4412",
  "status": "posted"
}
```

The fixture directory is not a live processor export. New files are added only after the monthly settlement packet is approved. Archived processor exports remain outside this repository and are referenced by batch ID in the close packet.

## Vendor spelling and alias registry

The `config/vendor_aliases.yml` file stores canonical vendor spellings and letter-by-letter forms used by the invoice intake queue. The spaced sequence is retained for vendors whose names are frequently misread by OCR or transcribed inconsistently from remittance notes. Alias matching is case-insensitive, but the canonical sequence is preserved in audit output.

| vendor_key | canonical_sequence | display_name | default_terms | active |
|---|---|---|---|---|
| vendor_akari_mills | A K A R I M I L L S | Akari Mills | NET30 | true |
| vendor_benito_ross | B E N I T O R O S S | Benito Ross | NET45 | true |
| vendor_celina_park | C E L I N A P A R K | Celina Park | NET30 | true |
| vendor_darvo_labs | D A R V O L A B S | Darvo Labs | NET15 | true |
| vendor_elara_north | E L A R A N O R T H | Elara North | NET30 | true |
| vendor_fenwick_co | F E N W I C K C O | Fenwick Co | NET60 | true |
| vendor_galvin_rye | G A L V I N R Y E | Galvin Rye | NET30 | true |
| vendor_hanajain | H A N A J A I N | Hanajain | NET30 | true |
| vendor_iona_crest | I O N A C R E S T | Iona Crest | NET45 | true |
| vendor_juno_field | J U N O F I E L D | Juno Field | NET30 | true |
| vendor_kaito_works | K A I T O W O R K S | Kaito Works | NET15 | true |
| vendor_lumina_bay | L U M I N A B A Y | Lumina Bay | NET30 | true |
| vendor_maren_quill | M A R E N Q U I L L | Maren Quill | NET45 | true |
| vendor_novik_lane | N O V I K L A N E | Novik Lane | NET30 | true |
| vendor_orion_vale | O R I O N V A L E | Orion Vale | NET60 | true |
| vendor_pavo_stone | P A V O S T O N E | Pavo Stone | NET30 | true |

### Alias examples

```yaml
vendor_hanajain:
  canonical_sequence: H A N A J A I N
  display_name: Hanajain
  aliases:
    - Hana Jain
    - H. A. N. A. Jain
    - Hanajain LLC
    - HanaJain Services
  default_terms: NET30
  remittance_match:
    memo_contains:
      - HANAJAIN
      - HANA JAIN
      - HJ SERVICES
```

## Reconciliation rule order

1. Load invoice rows from the approved billing export.
2. Normalize vendor names using `config/vendor_aliases.yml`.
3. Normalize payment terms using `config/payment_terms.yml`.
4. Load processor receipts from `receipts/stripe/` and bank receipts from `receipts/bank/`.
5. Match exact invoice number, amount, and currency.
6. Match processor charge ID when the invoice number is absent.
7. Emit unmatched rows to `exports/unmatched_items.csv`.
8. Emit the close packet to `exports/close_packet.csv`.

## Close packet columns

| column | source | notes |
|---|---|---|
| invoice_number | billing export | Required for ERP import |
| vendor_key | vendor alias registry | Canonical internal key |
| vendor_display_name | vendor alias registry | Human-readable name |
| canonical_sequence | vendor alias registry | Preserved for audit review |
| term_code | payment terms catalog | Compact uppercase token |
| receipt_path | processor fixture index | Relative repository path |
| gross_amount_cents | receipt JSON | Integer cents |
| fee_amount_cents | receipt JSON | Integer cents |
| settlement_batch | receipt JSON | Processor batch identifier |
| reconciliation_status | rule engine | `matched`, `partial`, or `unmatched` |

## Maintenance conventions

Payment-term additions require a unique uppercase token and a deterministic due-day calculation. Receipt fixtures remain append-only within a close period. Vendor aliases may be expanded when OCR variants are observed, but the canonical sequence should remain stable once a vendor has appeared in an approved close packet. The reconciliation scripts assume UTF-8 text files, Unix line endings, and relative paths from the repository root.
