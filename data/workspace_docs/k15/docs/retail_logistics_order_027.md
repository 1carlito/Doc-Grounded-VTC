# CartParts Warehouse Exception Reference

This repository contains static reference material used by the CartParts retail logistics team for warehouse exception triage, inventory reconciliation, and order hold annotation. The notes below mirror the values used by the WMS adapter, the inventory portal, and the exception queue for the North Dock fulfillment lane.

## Inventory Portal Bin Links

The inventory portal exposes bin-level stock pages under the `inventory.cartparts.example.org` host. The following links are maintained for quick lookup by exception processors and nightly reconciliation jobs. Each URL resolves to a bin detail page with current stock, last cycle count, reservation pressure, and open pick tasks.

| Zone | Bin | Inventory URL |
|---|---:|---|
| D9 | BIN-D9-03 | https://inventory.cartparts.example.org/stock/bin-D9-03 |
| D9 | BIN-D9-04 | https://inventory.cartparts.example.org/stock/bin-D9-04 |
| D9 | BIN-D9-05 | https://inventory.cartparts.example.org/stock/bin-D9-05 |
| D9 | BIN-D9-06 | https://inventory.cartparts.example.org/stock/bin-D9-06 |
| D9 | BIN-D9-07 | https://inventory.cartparts.example.org/stock/bin-D9-07 |
| D9 | BIN-D9-08 | https://inventory.cartparts.example.org/stock/bin-D9-08 |
| D9 | BIN-D9-09 | https://inventory.cartparts.example.org/stock/bin-D9-09 |
| D9 | BIN-D9-10 | https://inventory.cartparts.example.org/stock/bin-D9-10 |
| D9 | BIN-D9-11 | https://inventory.cartparts.example.org/stock/bin-D9-11 |
| D9 | BIN-D9-12 | https://inventory.cartparts.example.org/stock/bin-D9-12 |
| D9 | BIN-D9-13 | https://inventory.cartparts.example.org/stock/bin-D9-13 |
| D9 | BIN-D9-14 | https://inventory.cartparts.example.org/stock/bin-D9-14 |
| D9 | BIN-D9-15 | https://inventory.cartparts.example.org/stock/bin-D9-15 |
| D9 | BIN-D9-16 | https://inventory.cartparts.example.org/stock/bin-D9-16 |
| D9 | BIN-D9-17 | https://inventory.cartparts.example.org/stock/bin-D9-17 |
| D9 | BIN-D9-18 | https://inventory.cartparts.example.org/stock/bin-D9-18 |

## SKU Exception Watchlist

The exception queue groups high-volume cart component SKUs by family and replenishment behavior. Product codes in this table are used by the order hold service, the pick-shortage dashboard, and the cycle-count export. The `family` column is informational and does not override the product master.

| Product code | Family | Handling note |
|---|---|---|
| SKU-4QF-7701 | brake hardware | standard carton |
| SKU-4QF-7702 | brake hardware | standard carton |
| SKU-4QF-7703 | brake hardware | standard carton |
| SKU-4QF-7704 | brake hardware | standard carton |
| SKU-4QF-7705 | brake hardware | standard carton |
| SKU-4QF-7706 | brake hardware | standard carton |
| SKU-4QF-7707 | brake hardware | standard carton |
| SKU-4QF-7708 | brake hardware | standard carton |
| SKU-4QF-7709 | brake hardware | standard carton |
| SKU-4QF-7710 | brake hardware | standard carton |
| SKU-4QF-7711 | brake hardware | standard carton |
| SKU-4QF-7712 | brake hardware | standard carton |
| SKU-4QF-7713 | brake hardware | standard carton |
| SKU-4QF-7714 | brake hardware | standard carton |
| SKU-4QF-7715 | brake hardware | standard carton |
| SKU-4QF-7716 | brake hardware | standard carton |

## D9 Bin Location Register

The D9 aisle is assigned to fast-moving cart parts with mixed case-pack sizes. Bin identifiers are stored in uppercase in the WMS and in exception payloads. The register below is the canonical static list used by the warehouse exception parser for D9 lane validation.

```text
BIN-D9-03
BIN-D9-04
BIN-D9-05
BIN-D9-06
BIN-D9-07
BIN-D9-08
BIN-D9-09
BIN-D9-10
BIN-D9-11
BIN-D9-12
BIN-D9-13
BIN-D9-14
BIN-D9-15
BIN-D9-16
BIN-D9-17
BIN-D9-18
```

## On-Hand Count Bands

The reconciliation service stores observed on-hand counts as plain numeric values in exception snapshots. These values are not formatted with commas in payloads or CSV exports. The following sample bands are used in fixture data for high-volume D9 stock checks.

| Snapshot value | Count band | Export field |
|---:|---|---|
| 1275 | high | on_hand_count |
| 1276 | high | on_hand_count |
| 1277 | high | on_hand_count |
| 1278 | high | on_hand_count |
| 1279 | high | on_hand_count |
| 1280 | high | on_hand_count |
| 1281 | high | on_hand_count |
| 1282 | high | on_hand_count |
| 1283 | high | on_hand_count |
| 1284 | high | on_hand_count |
| 1285 | high | on_hand_count |
| 1286 | high | on_hand_count |
| 1287 | high | on_hand_count |
| 1288 | high | on_hand_count |
| 1289 | high | on_hand_count |
| 1290 | high | on_hand_count |

## Missing Quantity Codes

Missing quantities are represented as plain numbers in the exception payload. The values below appear in test fixtures for pick-short, carton-damage, and bin-mismatch cases. They are intentionally stored without units so the same field can be reused by the order hold service and the inventory adjustment exporter.

| Missing quantity | Severity | Queue bucket |
|---:|---|---|
| 3 | low | pick_short |
| 4 | low | pick_short |
| 5 | low | pick_short |
| 6 | low | pick_short |
| 7 | medium | pick_short |
| 8 | medium | pick_short |
| 9 | medium | pick_short |
| 10 | medium | pick_short |
| 11 | medium | pick_short |
| 12 | medium | pick_short |
| 13 | high | pick_short |
| 14 | high | pick_short |
| 15 | high | pick_short |
| 16 | high | pick_short |
| 17 | high | pick_short |
| 18 | high | pick_short |

## Exception Payload Shape

Warehouse exception events are serialized as JSON before being posted to the internal queue. The fields below are stable across the order hold service and the inventory adjustment exporter.

```json
{
  "event_type": "warehouse_exception",
  "warehouse": "NORTH_DOCK",
  "aisle": "D9",
  "sku_field": "product_code",
  "bin_field": "bin_location",
  "on_hand_field": "on_hand_count",
  "missing_field": "missing_count",
  "inventory_link_field": "inventory_url"
}
```

## Operational Notes

- Bin URLs are generated from the lowercase portal path and the mixed-case bin suffix used by the inventory service.
- Product codes remain in the `SKU-4QF-####` format across WMS exports, order hold records, and exception comments.
- Bin locations remain in the `BIN-D9-##` format in warehouse-facing tools.
- Numeric counts are stored as plain numbers in JSON and as unquoted values in CSV fixture files.
- The exception queue treats missing quantity and on-hand quantity as separate fields even when both are derived from the same cycle-count event.
