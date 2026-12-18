# LakeRoute Returns Operations Reference

This workspace contains static reference material for retail logistics return authorization, inspection intake, and warehouse disposition routing. The return authorization flow is used by support, receiving, and inventory control teams when a customer return is associated with an RMA record and a serialized item.

## Scope

The return authorization workflow covers:

- customer-initiated return requests
- RMA portal inspection records
- reason-code normalization
- serialized product intake
- suffix transcription for labels with partial OCR confidence
- disposition handoff to restock, refurbish, vendor claim, or quarantine queues

The documents in this repository are maintained as operational references and are not generated from live customer messages.

## Repository Layout

```text
returns-ops/
├── README.md
├── config/
│   ├── reason-codes.yml
│   ├── portal-routes.yml
│   ├── serial-patterns.yml
│   └── disposition-matrix.yml
├── docs/
│   ├── rma-intake.md
│   ├── inspection-checklist.md
│   ├── label-transcription.md
│   └── warehouse-handoff.md
├── samples/
│   ├── rma-batch-lr-2105.csv
│   ├── serial-audit-lr-2105.csv
│   └── suffix-review-lr-2105.csv
└── tools/
    ├── normalize_reason_codes.py
    ├── validate_serials.py
    └── export_portal_links.py
```

## Return Portal Inspection Links

The following portal URLs are used in LakeRoute return authorization records for inspection-stage review. All entries use the same host and path convention. The RMA identifier in the path is the warehouse-facing return authorization number, not the customer order number.

| RMA | Inspection URL | Queue | Notes |
|---|---|---|---|
| LR-2098 | https://returns.lakeroute.example.org/rma/LR-2098/inspection | inbound-review | standard inspection page |
| LR-2099 | https://returns.lakeroute.example.org/rma/LR-2099/inspection | inbound-review | standard inspection page |
| LR-2100 | https://returns.lakeroute.example.org/rma/LR-2100/inspection | inbound-review | standard inspection page |
| LR-2101 | https://returns.lakeroute.example.org/rma/LR-2101/inspection | inbound-review | standard inspection page |
| LR-2102 | https://returns.lakeroute.example.org/rma/LR-2102/inspection | inbound-review | standard inspection page |
| LR-2103 | https://returns.lakeroute.example.org/rma/LR-2103/inspection | inbound-review | standard inspection page |
| LR-2104 | https://returns.lakeroute.example.org/rma/LR-2104/inspection | inbound-review | standard inspection page |
| LR-2105 | https://returns.lakeroute.example.org/rma/LR-2105/inspection | inbound-review | standard inspection page |
| LR-2106 | https://returns.lakeroute.example.org/rma/LR-2106/inspection | inbound-review | standard inspection page |
| LR-2107 | https://returns.lakeroute.example.org/rma/LR-2107/inspection | inbound-review | standard inspection page |
| LR-2108 | https://returns.lakeroute.example.org/rma/LR-2108/inspection | inbound-review | standard inspection page |
| LR-2109 | https://returns.lakeroute.example.org/rma/LR-2109/inspection | inbound-review | standard inspection page |
| LR-2110 | https://returns.lakeroute.example.org/rma/LR-2110/inspection | inbound-review | standard inspection page |
| LR-2111 | https://returns.lakeroute.example.org/rma/LR-2111/inspection | inbound-review | standard inspection page |
| LR-2112 | https://returns.lakeroute.example.org/rma/LR-2112/inspection | inbound-review | standard inspection page |
| LR-2113 | https://returns.lakeroute.example.org/rma/LR-2113/inspection | inbound-review | standard inspection page |

## Reason Code Registry

Return reason codes are stored in `config/reason-codes.yml` and mirrored in the warehouse management system. Codes beginning with `RMA-` are customer-return reasons. Codes beginning with `WH-` are internal warehouse exceptions and are not listed here.

```yaml
return_reason_codes:
  - code: RMA-DAMAGED
    category: condition
    disposition_hint: inspect
  - code: RMA-DEFECT
    category: function
    disposition_hint: test-bench
  - code: RMA-WRONG
    category: fulfillment
    disposition_hint: verify-sku
  - code: RMA-MISSING
    category: contents
    disposition_hint: count-accessories
  - code: RMA-DUPLICATE
    category: order-entry
    disposition_hint: reconcile-order
  - code: RMA-LATE
    category: delivery
    disposition_hint: carrier-review
  - code: RMA-UNWANTED
    category: preference
    disposition_hint: restock-check
  - code: RMA-SIZE
    category: fit
    disposition_hint: restock-check
  - code: RMA-COLOR
    category: variant
    disposition_hint: verify-sku
  - code: RMA-INCOMPLETE
    category: contents
    disposition_hint: count-accessories
  - code: RMA-EXPIRED
    category: policy
    disposition_hint: supervisor-review
  - code: RMA-RECALL
    category: safety
    disposition_hint: quarantine
  - code: RMA-EXCHANGE
    category: exchange
    disposition_hint: replacement-flow
  - code: RMA-PRICE
    category: billing
    disposition_hint: support-review
  - code: RMA-GIFT
    category: gift-return
    disposition_hint: support-review
  - code: RMA-OTHER
    category: uncategorized
    disposition_hint: manual-review
```

## Serialized Item Intake

Serialized products are scanned at receiving and compared against the RMA line item. The `SN-` prefix is retained in all exports. Hyphenated serials are treated as exact identifiers and are not normalized by removing separators.

| Serial number | Product family | Intake lane | Validation status |
|---|---|---|---|
| SN-K8R-1986 | route-hub | lane-a | accepted |
| SN-K8R-1987 | route-hub | lane-a | accepted |
| SN-K8R-1988 | route-hub | lane-a | accepted |
| SN-K8R-1989 | route-hub | lane-a | accepted |
| SN-K8R-1990 | route-hub | lane-a | accepted |
| SN-K8R-1991 | route-hub | lane-a | accepted |
| SN-K8R-1992 | route-hub | lane-a | accepted |
| SN-K8R-1993 | route-hub | lane-a | accepted |
| SN-K8R-1994 | route-hub | lane-a | accepted |
| SN-K8R-1995 | route-hub | lane-a | accepted |
| SN-K8R-1996 | route-hub | lane-a | accepted |
| SN-K8R-1997 | route-hub | lane-a | accepted |
| SN-K8R-1998 | route-hub | lane-a | accepted |
| SN-K8R-1999 | route-hub | lane-a | accepted |
| SN-K8R-2000 | route-hub | lane-a | accepted |
| SN-K8R-2001 | route-hub | lane-a | accepted |

## Label Suffix Transcription Table

Some serialized labels include a secondary suffix printed below the barcode. The suffix is stored as a spaced sequence to preserve the operator transcription format used in audit exports. These values are not converted to compact strings in the return authorization record.

| Suffix sequence | Source | OCR confidence band | Review bucket |
|---|---|---|---|
| U W Y 1 1 2 | lower label | medium | suffix-review |
| U W Y 1 1 3 | lower label | medium | suffix-review |
| U W Y 1 1 4 | lower label | medium | suffix-review |
| U W Y 1 1 5 | lower label | medium | suffix-review |
| U W Y 1 1 6 | lower label | medium | suffix-review |
| U W Y 1 1 7 | lower label | medium | suffix-review |
| U W Y 1 1 8 | lower label | medium | suffix-review |
| U W Y 1 1 9 | lower label | medium | suffix-review |
| U W Y 1 2 0 | lower label | medium | suffix-review |
| U W Y 1 2 1 | lower label | medium | suffix-review |
| U W Y 1 2 2 | lower label | medium | suffix-review |
| U W Y 1 2 3 | lower label | medium | suffix-review |
| U W Y 1 2 4 | lower label | medium | suffix-review |
| U W Y 1 2 5 | lower label | medium | suffix-review |
| U W Y 1 2 6 | lower label | medium | suffix-review |
| U W Y 1 2 7 | lower label | medium | suffix-review |

## Disposition Matrix

| Reason category | Inspection result | Default disposition | Inventory action |
|---|---|---|---|
| fulfillment | unopened, SKU mismatch | restock after SKU correction | adjust received SKU |
| fulfillment | opened, SKU mismatch | supervisor review | hold inventory |
| condition | cosmetic damage | refurbish | move to refurb bin |
| condition | severe damage | vendor claim | quarantine |
| function | failed bench test | repair evaluation | hold inventory |
| contents | missing accessory | parts reconciliation | hold inventory |
| policy | outside return window | support review | no stock movement |
| safety | recall match | quarantine | block resale |

## CSV Export Columns

The standard RMA inspection export contains the following columns:

```csv
rma_id,inspection_url,reason_code,serial_number,suffix_sequence,received_at,operator_id,disposition_hint
```

Example row format:

```csv
LR-2105,https://returns.lakeroute.example.org/rma/LR-2105/inspection,RMA-WRONG,SN-K8R-2001,U W Y 1 2 0,2026-02-14T09:35:00Z,op-returns-17,verify-sku
```

## Validation Notes

- Portal URLs must remain fully qualified and must use the `https://returns.lakeroute.example.org` host.
- Reason codes are uppercase and hyphenated.
- Serial numbers are case-sensitive and retain both hyphens.
- Suffix sequences are stored with single spaces between characters.
- The inspection export is append-only for audit purposes.
- Disposition hints are advisory and do not replace warehouse supervisor review for exceptions.
