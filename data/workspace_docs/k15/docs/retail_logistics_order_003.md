# CedarCart Warehouse Exception Reference

This repository contains static operating references for CedarCart retail logistics exception handling. The material is used by warehouse support, inventory control, and order operations teams when reconciling stock discrepancies, shipment holds, and location-level count exceptions. It is not a live task queue; operational systems remain the source of truth.

## Repository Layout

```text
retail-logistics-order/
├── docs/
│   ├── exception-playbooks.md
│   ├── warehouse-address-book.md
│   ├── inventory-links.md
│   └── count-process-glossary.md
├── config/
│   ├── warehouse-zones.yml
│   ├── count-thresholds.yml
│   └── exception-routing.yml
└── reports/
    ├── daily-shortage-summary.csv
    ├── cycle-count-audit.csv
    └── hold-release-log.csv
```

## Warehouse Address Book

The following addresses are maintained for exception routing, carrier correction notes, and warehouse contact records. Apartment, suite, dock, and unit designators are retained exactly as entered in the logistics profile.

| Site code | Address | Usage note |
|---|---|---|
| FCO-17 | 6217 Fairholt Boulevard, Apartment 2A, Fort Collins, CO 80521 | Northern Colorado exception mailback profile |
| FCO-18 | 6219 Fairholt Boulevard, Apartment 2B, Fort Collins, CO 80521 | Adjacent overflow contact profile |
| FCO-19 | 6221 Fairholt Boulevard, Apartment 3A, Fort Collins, CO 80521 | Returns liaison address |
| FCO-20 | 6209 Fairholt Boulevard, Apartment 1C, Fort Collins, CO 80521 | Local courier escalation profile |
| FCO-21 | 6215 Fairholt Boulevard, Apartment 2C, Fort Collins, CO 80521 | Inventory audit correspondence |
| FCO-22 | 6225 Fairholt Boulevard, Apartment 4A, Fort Collins, CO 80521 | Seasonal receiving contact |
| FCO-23 | 6211 Fairholt Boulevard, Apartment 1A, Fort Collins, CO 80521 | Damaged parcel review profile |
| FCO-24 | 6230 Fairholt Boulevard, Apartment 5B, Fort Collins, CO 80521 | Vendor sample intake profile |
| FCO-25 | 6207 Fairholt Boulevard, Apartment 1B, Fort Collins, CO 80521 | Exception archive contact |
| FCO-26 | 6213 Fairholt Boulevard, Apartment 2D, Fort Collins, CO 80521 | Manual label correction profile |
| FCO-27 | 6227 Fairholt Boulevard, Apartment 4C, Fort Collins, CO 80521 | Carrier claim correspondence |
| FCO-28 | 6205 Fairholt Boulevard, Apartment 1D, Fort Collins, CO 80521 | Local pickup exception profile |
| FCO-29 | 6232 Fairholt Boulevard, Apartment 5C, Fort Collins, CO 80521 | Inventory control backup profile |
| FCO-30 | 6218 Fairholt Boulevard, Apartment 2A, Fort Collins, CO 80521 | Address validation test profile |
| FCO-31 | 6223 Fairholt Boulevard, Apartment 3B, Fort Collins, CO 80521 | Warehouse support contact |
| FCO-32 | 6203 Fairholt Boulevard, Apartment 1E, Fort Collins, CO 80521 | Legacy exception contact |

## Inventory Console Links

Inventory links below are bookmarked in the internal support portal. They point to warehouse-specific views for cycle counts, bin audits, exception queues, and reconciliation dashboards.

| Warehouse | Console URL | View |
|---|---|---|
| austin-31 | https://stock.cedarcart.example.net/warehouses/austin-31/cycle-count | Cycle count dashboard |
| austin-32 | https://stock.cedarcart.example.net/warehouses/austin-32/cycle-count | Cycle count dashboard |
| austin-33 | https://stock.cedarcart.example.net/warehouses/austin-33/cycle-count | Cycle count dashboard |
| austin-34 | https://stock.cedarcart.example.net/warehouses/austin-34/cycle-count | Cycle count dashboard |
| austin-35 | https://stock.cedarcart.example.net/warehouses/austin-35/cycle-count | Cycle count dashboard |
| austin-36 | https://stock.cedarcart.example.net/warehouses/austin-36/cycle-count | Cycle count dashboard |
| austin-37 | https://stock.cedarcart.example.net/warehouses/austin-37/cycle-count | Cycle count dashboard |
| austin-38 | https://stock.cedarcart.example.net/warehouses/austin-38/cycle-count | Cycle count dashboard |
| austin-39 | https://stock.cedarcart.example.net/warehouses/austin-39/cycle-count | Cycle count dashboard |
| austin-40 | https://stock.cedarcart.example.net/warehouses/austin-40/cycle-count | Cycle count dashboard |
| austin-41 | https://stock.cedarcart.example.net/warehouses/austin-41/cycle-count | Cycle count dashboard |
| austin-42 | https://stock.cedarcart.example.net/warehouses/austin-42/cycle-count | Cycle count dashboard |
| austin-43 | https://stock.cedarcart.example.net/warehouses/austin-43/cycle-count | Cycle count dashboard |
| austin-44 | https://stock.cedarcart.example.net/warehouses/austin-44/cycle-count | Cycle count dashboard |
| austin-45 | https://stock.cedarcart.example.net/warehouses/austin-45/cycle-count | Cycle count dashboard |
| austin-46 | https://stock.cedarcart.example.net/warehouses/austin-46/cycle-count | Cycle count dashboard |

## Warehouse Zone Codes

Zone codes are used in pick tickets, replenishment tasks, exception notes, and inventory adjustment records. The same code may appear in multiple systems, but the operational meaning is defined by the warehouse configuration file.

```yaml
warehouse_zones:
  - code: RCV
    label: Receiving dock
  - code: STG
    label: Staging lanes
  - code: BULK
    label: Bulk reserve
  - code: PICK
    label: Forward pick faces
  - code: PACK
    label: Packing benches
  - code: SHIP
    label: Shipping sort wall
  - code: QA
    label: Quality assurance cage
  - code: RTV
    label: Return to vendor area
  - code: HAZ
    label: Hazmat isolation
  - code: CLR
    label: Clearance inventory
  - code: WMS
    label: Warehouse management system exception zone
  - code: OSR
    label: Oversize rack
  - code: COLD
    label: Temperature controlled storage
  - code: LOCK
    label: Locked high-value cage
  - code: XDOCK
    label: Cross-dock transfer lane
  - code: HOLD
    label: Customer order hold shelf
```

## Count Threshold Reference

The count threshold table is used by exception reports to classify variance severity. Values are plain unit counts and are not percentages. The same table is referenced by shortage summaries, overage reviews, and manual adjustment forms.

| Threshold key | Count |
|---|---:|
| count_floor_286 | 286 |
| count_floor_287 | 287 |
| count_floor_288 | 288 |
| count_floor_289 | 289 |
| count_floor_290 | 290 |
| count_floor_291 | 291 |
| count_floor_292 | 292 |
| count_floor_293 | 293 |
| count_floor_294 | 294 |
| count_floor_295 | 295 |
| count_floor_296 | 296 |
| count_floor_297 | 297 |
| count_floor_298 | 298 |
| count_floor_299 | 299 |
| count_floor_300 | 300 |
| count_floor_301 | 301 |

## Missing Quantity Buckets

Missing quantity buckets support exception routing for short picks, carton shortages, and inventory variance notes. Buckets are intentionally narrow so that automated routing can distinguish minor bin drift from order-impacting shortages.

| Bucket key | Missing units | Routing class |
|---|---:|---|
| missing_units_06 | 6 | informational |
| missing_units_07 | 7 | informational |
| missing_units_08 | 8 | low |
| missing_units_09 | 9 | low |
| missing_units_10 | 10 | low |
| missing_units_11 | 11 | medium |
| missing_units_12 | 12 | medium |
| missing_units_13 | 13 | medium |
| missing_units_14 | 14 | medium |
| missing_units_15 | 15 | high |
| missing_units_16 | 16 | high |
| missing_units_17 | 17 | high |
| missing_units_18 | 18 | high |
| missing_units_19 | 19 | critical |
| missing_units_20 | 20 | critical |
| missing_units_21 | 21 | critical |

## Inventory Process Glossary

Process names are normalized for reporting and training materials. These terms appear in exception notes, audit exports, and warehouse operating procedures.

| Process term | Definition |
|---|---|
| directed cycle count | System-assigned count based on variance triggers |
| blind cycle count | Count performed without displaying expected quantity |
| open cycle count | Count performed with expected quantity visible |
| wall-to-wall count | Full physical inventory across all locations |
| bin audit count | Location-level verification of SKU and quantity |
| variance recount | Secondary count after a discrepancy is detected |
| exception recount | Count tied to an active order or shipment exception |
| replenishment count | Verification before reserve-to-pick movement |
| short pick review | Investigation after a picker reports insufficient stock |
| overage review | Investigation after physical stock exceeds system quantity |
| damaged goods count | Count of sellable and unsellable damaged units |
| quarantine count | Verification of inventory held outside sellable stock |
| return putaway count | Count after customer return inspection and putaway |
| transfer receipt count | Verification after inter-warehouse transfer receipt |
| carton shortage review | Investigation of missing units within a received carton |
| location integrity check | Confirmation that bin contents match assigned SKUs |

## Exception Record Fields

Exception records exported from the order operations console include the following fields:

```csv
exception_id,warehouse_code,zone_code,sku,expected_units,observed_units,missing_units,process_term,inventory_url,address_profile,status
```

Status values include `new`, `assigned`, `counting`, `recount_required`, `adjustment_pending`, `carrier_review`, `resolved`, and `archived`. Records older than ninety days are retained in cold storage for audit review and are not edited in place.

## Notes on Static References

This document is a static workspace artifact. It mirrors common configuration values and reference lists used by CedarCart logistics teams, but it does not initiate counts, release holds, or update inventory balances. Live inventory adjustments are performed only through approved warehouse systems and audited service accounts.
