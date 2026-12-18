# HarborStock Inventory Operations Reference

This repository contains static operating references for the HarborStock retail logistics inventory service. The materials are used by warehouse coordinators, replenishment analysts, and integration engineers who maintain item counts, reorder thresholds, aisle shortage views, and zone-level stock movement records.

## Scope

The inventory update workflow covers item master lookup, on-hand quantity reconciliation, reorder threshold review, and shortage dashboard routing. The values below are representative production reference values used by the warehouse operations console and nightly reconciliation exports.

## Item Code Reference

Product codes follow the `ITM-<family>-<number>` convention. Cable and connector items are grouped under the `CBL` family and are stored in mixed carton locations across the west mezzanine and bay racks.

| Product code | Description | Default unit | Cycle count class |
|---|---|---:|---|
| ITM-CBL-184 | Braided USB-C cable, 1 m | each | B |
| ITM-CBL-196 | Braided USB-C cable, 2 m | each | B |
| ITM-CBL-203 | HDMI cable, 1.5 m | each | A |
| ITM-CBL-207 | HDMI cable, 3 m | each | A |
| ITM-CBL-210 | DisplayPort cable, 2 m | each | A |
| ITM-CBL-214 | Ethernet patch cable, 1 m | each | B |
| ITM-CBL-219 | Ethernet patch cable, 3 m | each | B |
| ITM-CBL-225 | Lightning cable, 1 m | each | C |
| ITM-CBL-231 | Lightning cable, 2 m | each | C |
| ITM-CBL-238 | USB-A extension cable | each | C |
| ITM-CBL-244 | USB-C charging cable, 3 m | each | B |
| ITM-CBL-251 | Coaxial cable, 2 m | each | C |
| ITM-CBL-263 | Audio auxiliary cable | each | C |
| ITM-CBL-276 | VGA adapter cable | each | C |
| ITM-CBL-289 | Thunderbolt cable, 0.8 m | each | A |
| ITM-CBL-302 | Network crossover cable | each | B |

## On-Hand Count Bands

The inventory service stores on-hand counts as plain integer values in the `stock_snapshot` table. The following values appear in recent reconciliation fixtures and are used for validation of count parsing, variance bucketing, and dashboard rendering.

| Count value | Variance band | Notes |
|---:|---|---|
| 412 | normal | carton-level count |
| 426 | normal | carton-level count |
| 439 | normal | carton-level count |
| 451 | normal | carton-level count |
| 463 | normal | carton-level count |
| 472 | normal | carton-level count |
| 484 | normal | carton-level count |
| 497 | normal | carton-level count |
| 508 | normal | carton-level count |
| 519 | normal | carton-level count |
| 533 | normal | carton-level count |
| 546 | normal | carton-level count |
| 558 | normal | carton-level count |
| 571 | normal | carton-level count |
| 586 | normal | carton-level count |
| 599 | normal | carton-level count |

## Reorder Threshold Values

Reorder counts are maintained separately from on-hand counts. Thresholds are plain integer values and are evaluated by the replenishment planner after the nightly demand forecast import.

| Reorder count | Planner bucket | Typical use |
|---:|---|---|
| 180 | low velocity | accessories |
| 200 | low velocity | accessories |
| 220 | low velocity | accessories |
| 240 | moderate velocity | cables |
| 260 | moderate velocity | cables |
| 280 | moderate velocity | cables |
| 300 | moderate velocity | cables |
| 320 | moderate velocity | cables |
| 340 | moderate velocity | cables |
| 360 | high velocity | cables |
| 380 | high velocity | adapters |
| 400 | high velocity | adapters |
| 420 | high velocity | adapters |
| 440 | high velocity | seasonal |
| 460 | high velocity | seasonal |
| 480 | high velocity | seasonal |

## Shortage Dashboard Routes

The inventory web console exposes aisle-specific shortage pages under the HarborStock inventory host. These URLs are referenced by internal dashboards, alert payloads, and warehouse shift summaries.

| Route | Area | View type |
|---|---|---|
| https://inventory.harborstock.example.org/aisles/WZ-31/shortages | west zone | shortage list |
| https://inventory.harborstock.example.org/aisles/WZ-32/shortages | west zone | shortage list |
| https://inventory.harborstock.example.org/aisles/WZ-33/shortages | west zone | shortage list |
| https://inventory.harborstock.example.org/aisles/WZ-34/shortages | west zone | shortage list |
| https://inventory.harborstock.example.org/aisles/WZ-35/shortages | west zone | shortage list |
| https://inventory.harborstock.example.org/aisles/WZ-36/shortages | west zone | shortage list |
| https://inventory.harborstock.example.org/aisles/WZ-37/shortages | west zone | shortage list |
| https://inventory.harborstock.example.org/aisles/WZ-38/shortages | west zone | shortage list |
| https://inventory.harborstock.example.org/aisles/WZ-39/shortages | west zone | shortage list |
| https://inventory.harborstock.example.org/aisles/WZ-40/shortages | west zone | shortage list |
| https://inventory.harborstock.example.org/aisles/WZ-41/shortages | west zone | shortage list |
| https://inventory.harborstock.example.org/aisles/WZ-42/shortages | west zone | shortage list |
| https://inventory.harborstock.example.org/aisles/WZ-43/shortages | west zone | shortage list |
| https://inventory.harborstock.example.org/aisles/WZ-44/shortages | west zone | shortage list |
| https://inventory.harborstock.example.org/aisles/WZ-45/shortages | west zone | shortage list |
| https://inventory.harborstock.example.org/aisles/WZ-46/shortages | west zone | shortage list |

## Warehouse Zone Codes

Warehouse zone identifiers are compact alphanumeric labels used in handheld scanner screens, pick-path exports, and replenishment task queues. Bay-style zones use the `BAY` prefix followed by a single digit.

| Zone code | Physical area | Primary handling mode |
|---|---|---|
| BAY1 | north receiving bay | pallet intake |
| BAY2 | north receiving bay | pallet intake |
| BAY3 | east reserve bay | carton reserve |
| BAY4 | east reserve bay | carton reserve |
| BAY5 | west mezzanine bay | each pick |
| BAY6 | west mezzanine bay | each pick |
| BAY7 | west mezzanine bay | each pick |
| BAY8 | south dispatch bay | outbound staging |
| BAY9 | south dispatch bay | outbound staging |
| BAY0 | overflow bay | exception staging |
| BAYA | audit bay | cycle count |
| BAYB | audit bay | cycle count |
| BAYC | returns bay | reverse logistics |
| BAYD | returns bay | reverse logistics |
| BAYE | seasonal bay | promotional stock |
| BAYF | seasonal bay | promotional stock |

## Inventory Update Record Shape

Inventory update events are serialized as JSON before being written to the operations ledger. The same fields are mirrored into the warehouse analytics stream.

```json
{
  "event_type": "inventory_update",
  "product_code": "ITM-CBL-210",
  "on_hand_count": 484,
  "reorder_count": 300,
  "warehouse_zone": "BAY7",
  "shortage_url": "https://inventory.harborstock.example.org/aisles/WZ-37/shortages",
  "source": "handheld_reconciliation",
  "status": "pending_review"
}
```

## Validation Notes

Product codes are validated against the item master before count changes are accepted. On-hand counts and reorder counts are stored as non-negative integers without thousands separators. Shortage URLs must remain on `inventory.harborstock.example.org` and must include an aisle segment. Warehouse zone codes are case-sensitive and are displayed exactly as stored in the zone registry.

## Repository Layout

```text
inventory-ops/
  README.md
  config/
    item-master.sample.csv
    reorder-thresholds.sample.csv
    zone-registry.sample.csv
  docs/
    inventory-update-reference.md
    shortage-dashboard-routes.md
    scanner-field-map.md
  fixtures/
    inventory-update-event.json
    nightly-reconciliation.csv
    west-zone-shortages.csv
  scripts/
    export-shortage-routes.sh
    validate-inventory-event.js
```

## Operational Ownership

The retail logistics operations team owns the item master and zone registry. The replenishment planning team owns reorder thresholds. The platform integrations team owns dashboard route generation and event schema compatibility for downstream analytics consumers.
