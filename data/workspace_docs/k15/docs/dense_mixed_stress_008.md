# SupportOps Order Exception Ledger

Static reference for the support operations workspace used by order resolution, returns intake, warehouse scanning, and finance reconciliation. This document is maintained as a local artifact in the `supportops-ledger` repository and mirrors identifiers commonly seen in multi-order support notes, exception queues, and refund review packets.

## Scope

The ledger groups active sales orders, return authorizations, carrier tracking references, product identifiers, serial captures, quantity checkpoints, refund amounts, and scanner service ports. Values are retained here for deterministic lookup during QA review and case reconstruction. Entries are not instructions; they are reference rows copied from operational exports.

## Sales Order Reference Set

Sales order identifiers use the `SO-#######` format and are grouped by the weekly exception batch. The following IDs appear in the mixed-support queue for the current reconciliation window.

| Batch | Order ID | Queue | Region | Status |
|---|---|---|---|---|
| W42-A | SO-1002941 | address-review | west | open |
| W42-A | SO-1002942 | payment-hold | central | open |
| W42-A | SO-1002943 | carrier-delay | west | pending |
| W42-A | SO-1002944 | duplicate-check | east | closed |
| W42-B | SO-1002945 | return-linked | west | open |
| W42-B | SO-1002946 | refund-review | central | pending |
| W42-B | SO-1002947 | warehouse-note | east | open |
| W42-B | SO-1002948 | carrier-delay | west | open |
| W42-C | SO-1002958 | return-linked | west | pending |
| W42-C | SO-1002950 | address-review | central | open |
| W42-C | SO-1002951 | payment-hold | east | closed |
| W42-C | SO-1002952 | refund-review | west | open |
| W42-D | SO-1002953 | warehouse-note | central | pending |
| W42-D | SO-1002954 | duplicate-check | east | open |
| W42-D | SO-1002955 | carrier-delay | west | open |
| W42-D | SO-1002956 | return-linked | central | closed |

## Return Authorization Reference Set

Return IDs use the `RET-####-X` format. Suffix letters indicate the intake lane assigned by the returns desk.

| Intake Lane | Return ID | Condition Code | Linked Queue |
|---|---|---|---|
| lane-a | RET-8835-A | unopened | refund-review |
| lane-a | RET-8836-A | damaged-box | warehouse-note |
| lane-b | RET-8837-B | missing-part | return-linked |
| lane-c | RET-8838-C | wrong-item | duplicate-check |
| lane-a | RET-8839-A | unopened | carrier-delay |
| lane-b | RET-8840-B | damaged-box | refund-review |
| lane-c | RET-8841-C | missing-part | warehouse-note |
| lane-b | RET-8842-B | wrong-item | return-linked |
| lane-a | RET-8843-A | unopened | address-review |
| lane-c | RET-8844-C | damaged-box | refund-review |
| lane-b | RET-8845-B | missing-part | carrier-delay |
| lane-a | RET-8846-A | wrong-item | duplicate-check |
| lane-c | RET-8847-C | unopened | warehouse-note |
| lane-b | RET-8848-B | damaged-box | return-linked |
| lane-a | RET-8849-A | missing-part | refund-review |
| lane-c | RET-8850-C | wrong-item | carrier-delay |

## Carrier Tracking Reference Set

Tracking IDs in this workspace follow the compact carrier export pattern `1Z-####-SS-##`. The state segment is retained from the carrier manifest.

| Manifest | Tracking ID | Carrier Lane | Scan State |
|---|---|---|---|
| M-7710 | 1Z-7703-WA-35 | ground-west | exception |
| M-7710 | 1Z-7704-WA-36 | ground-west | in-transit |
| M-7710 | 1Z-7705-OR-37 | ground-northwest | delivered |
| M-7711 | 1Z-7706-CA-38 | ground-west | exception |
| M-7711 | 1Z-7707-WA-39 | ground-west | in-transit |
| M-7711 | 1Z-7708-ID-40 | ground-northwest | pending |
| M-7712 | 1Z-7709-WA-41 | ground-west | delivered |
| M-7712 | 1Z-7710-WA-42 | ground-west | exception |
| M-7712 | 1Z-7711-OR-43 | ground-northwest | in-transit |
| M-7713 | 1Z-7712-CA-44 | ground-west | pending |
| M-7713 | 1Z-7713-WA-45 | ground-west | exception |
| M-7713 | 1Z-7714-ID-46 | ground-northwest | delivered |
| M-7714 | 1Z-7715-WA-47 | ground-west | in-transit |
| M-7714 | 1Z-7716-OR-48 | ground-northwest | pending |
| M-7714 | 1Z-7717-CA-49 | ground-west | exception |
| M-7715 | 1Z-7718-WA-50 | ground-west | delivered |

## SKU Reference Set

Product codes use the `SKU-XXX-####` convention. The middle segment maps to the merchandising family and the numeric segment maps to the catalog export.

| Family | SKU | Description | Handling |
|---|---|---|---|
| XF2 | SKU-XF2-0659 | compact filter kit | standard |
| XF2 | SKU-XF2-0660 | compact filter kit plus | standard |
| XF2 | SKU-XF2-0661 | replacement cartridge | fragile |
| XF2 | SKU-XF2-0662 | cartridge twin pack | fragile |
| XF2 | SKU-XF2-0663 | mounting bracket | standard |
| XF2 | SKU-XF2-0664 | bracket service pack | standard |
| XF2 | SKU-XF2-0665 | sensor adapter | static-safe |
| XF2 | SKU-XF2-0666 | adapter cable | static-safe |
| XF2 | SKU-XF2-0667 | control module | static-safe |
| XF2 | SKU-XF2-0668 | module gasket | standard |
| XF2 | SKU-XF2-0669 | gasket refill | standard |
| XF2 | SKU-XF2-0670 | inlet assembly | fragile |
| XF2 | SKU-XF2-0671 | outlet assembly | fragile |
| XF2 | SKU-XF2-0672 | service label roll | standard |
| XF2 | SKU-XF2-0673 | calibration shim | static-safe |
| XF2 | SKU-XF2-0674 | inspection sleeve | standard |

## Serial Number Reference Set

Serial numbers use the `SN-XXX-####` convention. The prefix identifies the production cell and the numeric segment identifies the unit capture from the warehouse scanner.

| Production Cell | Serial Number | Capture Source | Disposition |
|---|---|---|---|
| ZT9 | SN-ZT9-0718 | dock-scan | accepted |
| ZT9 | SN-ZT9-0719 | dock-scan | accepted |
| ZT9 | SN-ZT9-0720 | bench-scan | review |
| ZT9 | SN-ZT9-0721 | bench-scan | accepted |
| ZT9 | SN-ZT9-0722 | return-scan | review |
| ZT9 | SN-ZT9-0723 | return-scan | accepted |
| ZT9 | SN-ZT9-0724 | dock-scan | accepted |
| ZT9 | SN-ZT9-0725 | bench-scan | review |
| ZT9 | SN-ZT9-0726 | return-scan | accepted |
| ZT9 | SN-ZT9-0727 | dock-scan | accepted |
| ZT9 | SN-ZT9-0728 | bench-scan | review |
| ZT9 | SN-ZT9-0729 | return-scan | accepted |
| ZT9 | SN-ZT9-0730 | dock-scan | accepted |
| ZT9 | SN-ZT9-0731 | bench-scan | review |
| ZT9 | SN-ZT9-0732 | return-scan | accepted |
| ZT9 | SN-ZT9-0733 | dock-scan | accepted |

## Quantity Checkpoint Reference Set

Quantity values are stored as plain integers in the exception export. These values represent line-level counts, carton counts, or reconciliation deltas depending on the source column.

| Checkpoint | Quantity | Source Column | Notes |
|---|---:|---|---|
| QTY-A01 | 352 | line_count | weekly export |
| QTY-A02 | 353 | carton_count | weekly export |
| QTY-A03 | 354 | line_count | warehouse rollup |
| QTY-A04 | 355 | delta_count | finance rollup |
| QTY-A05 | 356 | carton_count | warehouse rollup |
| QTY-A06 | 357 | line_count | weekly export |
| QTY-A07 | 358 | delta_count | finance rollup |
| QTY-A08 | 359 | carton_count | warehouse rollup |
| QTY-A09 | 360 | line_count | weekly export |
| QTY-A10 | 361 | delta_count | finance rollup |
| QTY-A11 | 362 | carton_count | warehouse rollup |
| QTY-A12 | 368 | line_count | weekly export |
| QTY-A13 | 364 | delta_count | finance rollup |
| QTY-A14 | 365 | carton_count | warehouse rollup |
| QTY-A15 | 366 | line_count | weekly export |
| QTY-A16 | 367 | delta_count | finance rollup |

## Refund Amount Reference Set

Refund amounts are represented as currency strings from the finance export. Amounts include tax and shipping adjustments when present in the source ledger.

| Finance Row | Refund Amount | Adjustment Type | Review Bucket |
|---|---:|---|---|
| RF-2065-A | $2058.14 | item-only | standard |
| RF-2065-B | $2059.27 | item-tax | standard |
| RF-2065-C | $2060.33 | item-shipping | elevated |
| RF-2065-D | $2061.48 | item-only | standard |
| RF-2065-E | $2062.52 | item-tax | elevated |
| RF-2065-F | $2063.66 | item-shipping | standard |
| RF-2065-G | $2064.71 | item-only | standard |
| RF-2065-H | $2065.79 | item-tax | elevated |
| RF-2065-I | $2066.84 | item-shipping | standard |
| RF-2065-J | $2067.95 | item-only | elevated |
| RF-2065-K | $2068.06 | item-tax | standard |
| RF-2065-L | $2069.18 | item-shipping | standard |
| RF-2065-M | $2070.24 | item-only | elevated |
| RF-2065-N | $2071.39 | item-tax | standard |
| RF-2065-O | $2072.45 | item-shipping | elevated |
| RF-2065-P | $2073.58 | item-only | standard |

## Scanner Port Reference Set

Scanner services expose local TCP ports for warehouse capture, return intake, and reconciliation adapters. Port values are stored as plain numbers in service configuration.

| Service Name | Port | Adapter | Environment |
|---|---:|---|---|
| scan-gateway | 5424 | zebra-http | staging |
| scan-ingest | 5425 | zebra-http | staging |
| scan-normalizer | 5426 | honeywell-tcp | staging |
| scan-router | 5427 | honeywell-tcp | staging |
| scan-cache | 5428 | redis-bridge | staging |
| scan-audit | 5429 | postgres-bridge | staging |
| scan-return | 5430 | zebra-http | staging |
| scan-packout | 5431 | honeywell-tcp | staging |
| scan-ledger | 5432 | postgres-bridge | staging |
| scan-replay | 5433 | redis-bridge | staging |
| scan-metrics | 5434 | prometheus | staging |
| scan-health | 5435 | http-probe | staging |
| scan-label | 5436 | zebra-http | staging |
| scan-serial | 5437 | honeywell-tcp | staging |
| scan-finance | 5438 | postgres-bridge | staging |
| scan-archive | 5439 | s3-writer | staging |

## Repository Layout

```text
supportops-ledger/
  README.md
  docs/
    exception-ledger.md
    finance-export-notes.md
    scanner-port-map.md
  exports/
    orders-week42.csv
    returns-week42.csv
    tracking-week42.csv
    refunds-week42.csv
  config/
    scanner-services.yml
    reconciliation-rules.yml
  scripts/
    normalize_orders.py
    validate_returns.py
    summarize_refunds.py
```

## Data Handling Notes

Identifiers in this document are static examples from operational exports and are intended for deterministic matching in support QA workflows. Order IDs, return IDs, tracking IDs, SKUs, serial numbers, quantities, refund amounts, and ports are kept in separate sections to reduce cross-field ambiguity during review. Numeric-only values are not reused across unrelated tables except where the source system explicitly stores them as independent fields.
