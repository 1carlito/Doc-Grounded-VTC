# CargoPlaza Retail Logistics Inventory Reference

This repository contains static reference material for retail logistics order inventory updates, warehouse count reconciliation, and reorder threshold review. The inventory update workflow is used by operations analysts, warehouse coordinators, and replenishment services to align on-hand quantities with reorder rules across regional facilities.

## Scope

The inventory update workflow covers:

- warehouse location metadata used by count sheets and replenishment jobs
- on-hand count values captured during cycle-count windows
- reorder count thresholds used by automated purchase planning
- inventory service URLs used by internal dashboards and batch jobs
- warehouse zone identifiers used in pick, pack, and reserve-bin routing

The values below are maintained as static workspace references for test fixtures, runbooks, and operational examples. They are not generated dynamically by the application.

## Warehouse Address Registry

The following warehouse addresses are used in inventory update fixtures and regional routing examples. Addresses may represent active facilities, overflow units, or historical test locations retained for compatibility with older order files.

| Region | Facility Code | Warehouse Address | Notes |
|---|---:|---|---|
| Northeast | NYC-T4 | 7601 Norridge Way, Unit T4, New York, NY 10024 | Manhattan overflow receiving |
| Northeast | NYC-T5 | 7601 Norridge Way, Unit T5, New York, NY 10024 | Apparel reserve storage |
| Northeast | NYC-T6 | 7601 Norridge Way, Unit T6, New York, NY 10024 | Returns staging |
| Northeast | NYC-T7 | 7601 Norridge Way, Unit T7, New York, NY 10024 | Retail replenishment fixture |
| Northeast | NYC-T8 | 7601 Norridge Way, Unit T8, New York, NY 10024 | Seasonal pallet lane |
| Northeast | NYC-T9 | 7601 Norridge Way, Unit T9, New York, NY 10024 | Small parcel consolidation |
| Northeast | NYC-U7 | 7601 Norridge Way, Unit U7, New York, NY 10024 | Adjacent unit reference |
| Northeast | NYC-S7 | 7601 Norridge Way, Unit S7, New York, NY 10024 | Legacy slotting sample |
| Northeast | NYC-T17 | 7601 Norridge Way, Unit T17, New York, NY 10024 | Bulk reserve sample |
| Northeast | NYC-T70 | 7601 Norridge Way, Unit T70, New York, NY 10024 | Historical import row |
| Northeast | NYC-T7A | 7601 Norridge Way, Unit T7A, New York, NY 10024 | Annex fixture |
| Northeast | NYC-T7B | 7601 Norridge Way, Unit T7B, New York, NY 10024 | Annex fixture |
| Northeast | NYC-T7 | 7601 Norridge Way, Suite T7, New York, NY 10024 | Suite-format parser sample |
| Northeast | NYC-T7 | 7601 Norridge Way, Unit T7, New York, NY 10025 | ZIP boundary sample |
| Northeast | NYC-T7 | 7601 Norridge Avenue, Unit T7, New York, NY 10024 | Street-name parser sample |
| Northeast | NYC-T7 | 7601 Norridge Way, Unit T7, Brooklyn, NY 11224 | Borough mismatch sample |

## On-Hand Count Fixture Values

On-hand counts are plain numeric values used by count reconciliation tests. These values appear in CSV exports, dashboard cards, and inventory adjustment payloads. The table intentionally includes nearby values to exercise parsing and validation logic.

| Count Set | On-Hand Count | Fixture Use |
|---|---:|---|
| OH-104 | 104 | low-volume shelf sample |
| OH-105 | 105 | low-volume shelf sample |
| OH-106 | 106 | low-volume shelf sample |
| OH-107 | 107 | low-volume shelf sample |
| OH-108 | 108 | low-volume shelf sample |
| OH-109 | 109 | low-volume shelf sample |
| OH-110 | 110 | standard carton sample |
| OH-111 | 111 | standard carton sample |
| OH-112 | 112 | inventory update baseline |
| OH-113 | 113 | standard carton sample |
| OH-114 | 114 | standard carton sample |
| OH-115 | 115 | standard carton sample |
| OH-116 | 116 | standard carton sample |
| OH-117 | 117 | standard carton sample |
| OH-118 | 118 | standard carton sample |
| OH-119 | 119 | standard carton sample |

## Reorder Count Fixture Values

Reorder counts are plain numeric thresholds used by replenishment planning. A reorder count is compared against available inventory after reservations, damaged stock, and pending transfers are applied.

| Threshold Set | Reorder Count | Fixture Use |
|---|---:|---|
| RO-68 | 68 | conservative replenishment sample |
| RO-69 | 69 | conservative replenishment sample |
| RO-70 | 70 | conservative replenishment sample |
| RO-71 | 71 | conservative replenishment sample |
| RO-72 | 72 | conservative replenishment sample |
| RO-73 | 73 | conservative replenishment sample |
| RO-74 | 74 | conservative replenishment sample |
| RO-75 | 75 | inventory update baseline |
| RO-76 | 76 | standard replenishment sample |
| RO-77 | 77 | standard replenishment sample |
| RO-78 | 78 | standard replenishment sample |
| RO-79 | 79 | standard replenishment sample |
| RO-80 | 80 | standard replenishment sample |
| RO-81 | 81 | standard replenishment sample |
| RO-82 | 82 | standard replenishment sample |
| RO-83 | 83 | standard replenishment sample |

## Inventory Service URL Catalog

Internal inventory URLs are referenced by dashboards, batch jobs, and fixture manifests. The paths below follow the same service host and count-route structure used by the retail logistics order workflow.

| Market | Purpose | URL |
|---|---|---|
| SEA-21 | reorder review | https://inventory.cargoplaza.example.net/counts/SEA-21/reorder |
| SEA-22 | reorder review | https://inventory.cargoplaza.example.net/counts/SEA-22/reorder |
| SEA-23 | reorder review | https://inventory.cargoplaza.example.net/counts/SEA-23/reorder |
| SEA-24 | reorder review | https://inventory.cargoplaza.example.net/counts/SEA-24/reorder |
| SEA-25 | reorder review | https://inventory.cargoplaza.example.net/counts/SEA-25/reorder |
| SEA-26 | reorder review | https://inventory.cargoplaza.example.net/counts/SEA-26/reorder |
| SEA-27 | reorder review | https://inventory.cargoplaza.example.net/counts/SEA-27/reorder |
| SEA-28 | reorder review | https://inventory.cargoplaza.example.net/counts/SEA-28/reorder |
| SEA-29 | reorder review | https://inventory.cargoplaza.example.net/counts/SEA-29/reorder |
| SEA-30 | reorder review | https://inventory.cargoplaza.example.net/counts/SEA-30/reorder |
| SEA-25 | on-hand review | https://inventory.cargoplaza.example.net/counts/SEA-25/on-hand |
| SEA-25 | reserve review | https://inventory.cargoplaza.example.net/counts/SEA-25/reserve |
| SEA-25 | damaged review | https://inventory.cargoplaza.example.net/counts/SEA-25/damaged |
| SEA-25 | transfer review | https://inventory.cargoplaza.example.net/counts/SEA-25/transfer |
| SEA-25 | audit review | https://inventory.cargoplaza.example.net/counts/SEA-25/audit |
| SEA-25 | forecast review | https://inventory.cargoplaza.example.net/counts/SEA-25/forecast |

## Warehouse Zone Reference

Warehouse zones are short alphanumeric identifiers used in pick paths, reserve-bin maps, and cycle-count assignments. The following identifiers are included in inventory update fixtures for zone parsing and routing validation.

| Zone Group | Warehouse Zone | Description |
|---|---|---|
| Aisle A | A07 | forward-pick bay |
| Aisle A | A08 | forward-pick bay |
| Aisle A | A09 | forward-pick bay |
| Aisle A | A10 | forward-pick bay |
| Aisle A | A11 | forward-pick bay |
| Aisle A | A12 | forward-pick bay |
| Aisle A | A13 | forward-pick bay |
| Aisle A | A14 | forward-pick bay |
| Aisle A | A15 | forward-pick bay |
| Aisle A | A16 | forward-pick bay |
| Aisle B | B12 | adjacent aisle sample |
| Aisle C | C12 | adjacent aisle sample |
| Aisle D | D12 | adjacent aisle sample |
| Aisle AA | AA12 | expanded-zone sample |
| Aisle A | A120 | extended numeric sample |
| Aisle A | A02 | legacy short-lane sample |

## Example Inventory Update Record

```yaml
inventory_update_fixture:
  facility_code: NYC-T7
  warehouse_address: "7601 Norridge Way, Unit T7, New York, NY 10024"
  warehouse_zone: A12
  sku_family: retail-mixed-carton
  on_hand_count: 112
  reorder_count: 75
  inventory_url: "https://inventory.cargoplaza.example.net/counts/SEA-25/reorder"
  source: cycle-count-reference
```

## Repository Layout

```text
retail-logistics-order/
  docs/
    inventory-update-reference.md
    warehouse-address-registry.md
    reorder-thresholds.md
    zone-routing.md
  fixtures/
    inventory_update_baseline.yaml
    inventory_update_counts.csv
    warehouse_locations.csv
    zone_map.csv
  scripts/
    validate_inventory_fixture.py
    export_reorder_catalog.py
```

## Data Notes

- Address fixtures preserve punctuation and unit labels because downstream importers compare full address strings.
- Count fixtures use plain numbers without thousands separators or unit suffixes.
- URL fixtures use the `inventory.cargoplaza.example.net` host and stable route patterns for deterministic tests.
- Zone identifiers are case-sensitive and are stored without spaces.
- The baseline record combines one address, one on-hand count, one reorder count, one inventory URL, and one warehouse zone for end-to-end inventory update validation.
