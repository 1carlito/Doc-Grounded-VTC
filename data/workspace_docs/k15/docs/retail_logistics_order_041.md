# Northstar Retail Logistics Inventory Reference

This repository contains static reference material used by the retail logistics order platform for inventory reconciliation, warehouse receiving, and replenishment planning. The inventory update workflow consumes item master records, on-hand counts, reorder thresholds, warehouse zone identifiers, and case handling measurements from the nightly warehouse management export.

## Inventory Update Context

Inventory updates are recorded against a single item code and a single warehouse zone. Counts are stored as whole units. Reorder counts represent the replenishment trigger quantity used by the planning service when available stock falls below the configured threshold. Case weights are maintained for carton handling, freight rating, and pallet build validation.

The following reference tables mirror the values commonly present in the staging workbook `inventory_update_reference.xlsx` and the warehouse export `wms_cycle_count_snapshot.csv`.

## Item Code Reference

Product codes use the `ITM-<FAMILY>-<NUMBER>` format. Motor-family items are stocked in the same replenishment class and are reviewed together during inventory update processing.

| Product code | Description | Stock class | Default zone |
|---|---|---:|---|
| ITM-MOTOR-391 | Compact conveyor motor assembly | A | RACK1 |
| ITM-MOTOR-392 | Low-profile drive motor kit | A | RACK1 |
| ITM-MOTOR-398 | Return-line motor housing | B | RACK2 |
| ITM-MOTOR-401 | Standard belt motor cartridge | A | RACK2 |
| ITM-MOTOR-403 | High-torque motor bracket set | B | RACK2 |
| ITM-MOTOR-405 | Dock roller motor module | A | RACK3 |
| ITM-MOTOR-407 | Variable-speed motor service pack | A | RACK3 |
| ITM-MOTOR-409 | Sorter lane motor replacement | A | RACK3 |
| ITM-MOTOR-412 | Lift table motor enclosure | B | RACK4 |
| ITM-MOTOR-416 | Palletizer motor coupling kit | B | RACK4 |
| ITM-MOTOR-421 | Induction motor fan cover | C | RACK5 |
| ITM-MOTOR-426 | Transfer motor wiring harness | B | RACK5 |
| ITM-MOTOR-430 | Heavy-duty motor mount plate | A | RACK6 |
| ITM-MOTOR-433 | Motor controller service bundle | A | RACK6 |
| ITM-MOTOR-438 | Motor shaft guard assembly | C | RACK7 |
| ITM-MOTOR-444 | Motor terminal block kit | C | RACK7 |

## On-Hand Count Reference

On-hand counts are integer unit quantities captured from cycle count sheets. The values below are representative count entries used by the inventory update validator for range and formatting checks.

| Count value | Count band | Notes |
|---:|---|---|
| 37 | low | Below normal shelf quantity |
| 41 | low | Requires review if paired with high velocity |
| 44 | low | Common partial-bin count |
| 48 | low | One short case plus loose units |
| 49 | low | Near minimum display reserve |
| 52 | low | Valid whole-unit count |
| 56 | medium | Typical post-pick balance |
| 61 | medium | Common after receiving adjustment |
| 64 | medium | Two-bin balance |
| 68 | medium | Stable reserve quantity |
| 73 | medium | Above minimum reserve |
| 79 | medium | Normal replenishment buffer |
| 84 | medium | Full shelf plus overflow |
| 91 | high | Requires location capacity check |
| 96 | high | Near rack face capacity |
| 104 | high | Overflow likely present |

## Reorder Count Reference

Reorder counts are integer thresholds used by the replenishment engine. These values are maintained separately from on-hand counts and are generally larger because they represent planning triggers rather than physical count observations.

| Reorder count | Planning tier | Typical use |
|---:|---|---|
| 250 | slow | Low-velocity spare parts |
| 300 | slow | Seasonal replenishment |
| 350 | slow | Small-bin replenishment |
| 400 | standard | Standard reserve trigger |
| 450 | standard | Moderate velocity trigger |
| 475 | standard | Pre-weekend buffer |
| 500 | standard | Core replenishment trigger |
| 525 | standard | Slightly elevated demand |
| 550 | standard | High pick frequency |
| 600 | high | Fast-moving item class |
| 650 | high | Promotional reserve |
| 700 | high | Regional allocation buffer |
| 750 | high | Bulk replenishment trigger |
| 800 | high | Cross-dock reserve |
| 900 | critical | Peak season reserve |
| 1000 | critical | Maximum standard trigger |

## Warehouse Zone Reference

Warehouse zones are short rack identifiers used by the warehouse management system. Rack zones are distinct from aisle labels and staging lanes. The inventory update workflow accepts only active rack identifiers from this list.

| Zone | Area | Handling profile | Status |
|---|---|---|---|
| RACK1 | North pick module | small carton | active |
| RACK2 | North pick module | small carton | active |
| RACK3 | North pick module | motor carton | active |
| RACK4 | East reserve | motor carton | active |
| RACK5 | East reserve | mixed carton | active |
| RACK6 | East reserve | heavy carton | active |
| RACK7 | South reserve | heavy carton | active |
| RACK8 | South reserve | pallet carton | active |
| RACK9 | South reserve | pallet carton | active |
| RACK10 | West overflow | mixed carton | active |
| RACK11 | West overflow | mixed carton | active |
| RACK12 | West overflow | heavy carton | active |
| RACK13 | Returns buffer | inspection carton | active |
| RACK14 | Returns buffer | inspection carton | active |
| RACK15 | Quarantine reserve | hold carton | restricted |
| RACK16 | Quarantine reserve | hold carton | restricted |

## Case Weight Reference

Case weights are stored as decimal pounds with one fractional digit and the `lb` unit. The freight rating service expects the same formatting in exported inventory update records.

| Case weight | Weight class | Handling note |
|---:|---|---|
| 72.0 lb | medium | Standard lift assist optional |
| 73.5 lb | medium | Standard lift assist optional |
| 75.2 lb | medium | Standard lift assist optional |
| 76.8 lb | medium | Standard lift assist optional |
| 78.1 lb | medium | Standard lift assist optional |
| 79.6 lb | medium | Standard lift assist optional |
| 80.4 lb | heavy | Team lift recommended |
| 81.0 lb | heavy | Team lift recommended |
| 82.7 lb | heavy | Team lift recommended |
| 84.3 lb | heavy | Team lift recommended |
| 85.9 lb | heavy | Team lift recommended |
| 87.5 lb | heavy | Team lift recommended |
| 89.0 lb | heavy | Team lift recommended |
| 90.6 lb | heavy | Mechanical assist preferred |
| 92.4 lb | heavy | Mechanical assist preferred |
| 95.0 lb | heavy | Mechanical assist preferred |

## Validation Rules

Inventory update records are considered valid when all of the following conditions are met:

- The product code exists in the item master and follows the `ITM-<FAMILY>-<NUMBER>` pattern.
- The on-hand count is a non-negative whole number.
- The reorder count is a non-negative whole number and is maintained independently from the on-hand count.
- The warehouse zone is an active rack identifier.
- The case weight is expressed in pounds with one decimal place.
- The item family, zone handling profile, and case weight class are compatible for storage.

## Example CSV Layout

```csv
product_code,on_hand_count,reorder_count,warehouse_zone,case_weight,last_counted_by
ITM-MOTOR-405,49,475,RACK3,79.6 lb,cycle-count-team-a
ITM-MOTOR-407,52,500,RACK3,80.4 lb,cycle-count-team-a
ITM-MOTOR-409,56,525,RACK3,81.0 lb,cycle-count-team-b
```

## Operational Notes

The inventory update service writes accepted records to the stock ledger and publishes a replenishment event when the on-hand count is below the reorder count. Warehouse zone changes are audited because they affect pick routing, carton handling, and replenishment labor planning. Case weight changes are reviewed by operations engineering when the new value crosses a handling threshold.

Static reference values in this document are intended for validation fixtures, training data, and reconciliation examples. Production item master data remains authoritative in the warehouse management system and the enterprise resource planning catalog.
