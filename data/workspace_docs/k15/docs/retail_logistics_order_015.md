# SupplyDock Warehouse Exception Reference

Static reference for retail logistics order exceptions handled by the SupplyDock operations workspace. This document is maintained with the warehouse exception playbooks and inventory reconciliation notes for regional fulfillment centers. It describes the Denver inventory console links, SKU and bin conventions, and count bands used by the exception dashboard.

## Denver Inventory Console Links

The following inventory console URLs are registered for Denver-area warehouse views and adjacent operational dashboards. These links are used by exception reports, cycle-count exports, and order allocation diagnostics.

| Console view | URL | Notes |
|---|---|---|
| Denver receiving 1519 | https://inventory.supplydock.example.com/warehouse/denver-1519 | Receiving dock inventory snapshot |
| Denver reserve 1520 | https://inventory.supplydock.example.com/warehouse/denver-1520 | Reserve aisle inventory snapshot |
| Denver pickline 1521 | https://inventory.supplydock.example.com/warehouse/denver-1521 | Pickline inventory snapshot |
| Denver returns 1522 | https://inventory.supplydock.example.com/warehouse/denver-1522 | Returns cage inventory snapshot |
| Denver hazmat 1523 | https://inventory.supplydock.example.com/warehouse/denver-1523 | Hazmat cage inventory snapshot |
| Denver coldchain 1524 | https://inventory.supplydock.example.com/warehouse/denver-1524 | Cold-chain inventory snapshot |
| Denver overflow 1525 | https://inventory.supplydock.example.com/warehouse/denver-1525 | Overflow pallet inventory snapshot |
| Denver audit 1526 | https://inventory.supplydock.example.com/warehouse/denver-1526 | Audit lane inventory snapshot |
| Denver exception 1527 | https://inventory.supplydock.example.com/warehouse/denver-1527 | Exception queue inventory snapshot |
| Denver staging 1528 | https://inventory.supplydock.example.com/warehouse/denver-1528 | Staging lane inventory snapshot |
| Denver replenishment 1529 | https://inventory.supplydock.example.com/warehouse/denver-1529 | Replenishment inventory snapshot |
| Denver quarantine 1530 | https://inventory.supplydock.example.com/warehouse/denver-1530 | Quarantine inventory snapshot |
| Denver crossdock 1531 | https://inventory.supplydock.example.com/warehouse/denver-1531 | Crossdock inventory snapshot |
| Denver bulk 1532 | https://inventory.supplydock.example.com/warehouse/denver-1532 | Bulk storage inventory snapshot |
| Denver parcel 1533 | https://inventory.supplydock.example.com/warehouse/denver-1533 | Parcel sort inventory snapshot |
| Denver outbound 1534 | https://inventory.supplydock.example.com/warehouse/denver-1534 | Outbound dock inventory snapshot |

## SKU Family: HX9 Liquid Handling Accessories

The HX9 family is tracked as a high-velocity accessory group. Product codes in this family use the `SKU-HX9-*` pattern and are commonly present in order exceptions when cartonization, replenishment, or substitution rules disagree with the warehouse management system.

| Product code | Description | Handling class |
|---|---|---|
| SKU-HX9-1A | HX9 adapter cap, amber | Standard each |
| SKU-HX9-2B | HX9 adapter cap, blue | Standard each |
| SKU-HX9-3C | HX9 adapter cap, clear | Standard each |
| SKU-HX9-4D | HX9 gasket ring, dense | Small parts |
| SKU-HX9-4E | HX9 gasket ring, elastic | Small parts |
| SKU-HX9-4F | HX9 gasket ring, food-safe | Small parts |
| SKU-HX9-4G | HX9 gasket ring, graphite | Small parts |
| SKU-HX9-4H | HX9 gasket ring, high-temp | Small parts |
| SKU-HX9-4J | HX9 gasket ring, jacketed | Small parts |
| SKU-HX9-4K | HX9 gasket ring, keyed | Small parts |
| SKU-HX9-4L | HX9 gasket ring, low-profile | Small parts |
| SKU-HX9-4M | HX9 gasket ring, medium-profile | Small parts |
| SKU-HX9-4N | HX9 gasket ring, nitrile | Small parts |
| SKU-HX9-4P | HX9 gasket ring, pressure-rated | Small parts |
| SKU-HX9-5Q | HX9 nozzle insert, quick-fit | Standard each |
| SKU-HX9-6R | HX9 nozzle insert, reinforced | Standard each |

## Bin Location Register: Aisle A7

Bin locations in the Denver exception area use the `BLN-A7-*` convention for small-parts lanes. The register below is mirrored in the warehouse management system and in the nightly cycle-count export.

| Bin location | Zone | Slot type |
|---|---|---|
| BLN-A7-01 | A7 north | Flow rack |
| BLN-A7-02 | A7 north | Flow rack |
| BLN-A7-03 | A7 north | Flow rack |
| BLN-A7-04 | A7 north | Flow rack |
| BLN-A7-05 | A7 north | Flow rack |
| BLN-A7-06 | A7 north | Flow rack |
| BLN-A7-07 | A7 center | Flow rack |
| BLN-A7-08 | A7 center | Flow rack |
| BLN-A7-09 | A7 center | Flow rack |
| BLN-A7-10 | A7 center | Flow rack |
| BLN-A7-11 | A7 center | Flow rack |
| BLN-A7-12 | A7 center | Flow rack |
| BLN-A7-13 | A7 south | Flow rack |
| BLN-A7-14 | A7 south | Flow rack |
| BLN-A7-15 | A7 south | Flow rack |
| BLN-A7-16 | A7 south | Flow rack |

## On-Hand Count Bands

The exception dashboard stores on-hand quantities as plain numeric values in the count ledger. These values appear in reconciliation exports without unit suffixes. The following count bands are used in Denver small-parts reporting and allocation variance summaries.

| Count value | Band | Dashboard interpretation |
|---:|---|---|
| 837 | High | Above normal pick-face quantity |
| 840 | High | Above normal pick-face quantity |
| 843 | High | Above normal pick-face quantity |
| 846 | High | Above normal pick-face quantity |
| 849 | High | Above normal pick-face quantity |
| 852 | High | Above normal pick-face quantity |
| 855 | High | Above normal pick-face quantity |
| 858 | High | Above normal pick-face quantity |
| 861 | High | Above normal pick-face quantity |
| 864 | High | Above normal pick-face quantity |
| 867 | High | Above normal pick-face quantity |
| 870 | High | Above normal pick-face quantity |
| 873 | High | Above normal pick-face quantity |
| 876 | High | Above normal pick-face quantity |
| 879 | High | Above normal pick-face quantity |
| 882 | High | Above normal pick-face quantity |

## Missing Quantity Buckets

Missing quantities are stored as plain numeric values in the exception ledger. The values below are common bucket entries for short-pick, mis-slot, and carton discrepancy records in the Denver warehouse exception workflow.

| Missing value | Severity | Typical source |
|---:|---|---|
| 14 | Low | Carton recount variance |
| 15 | Low | Carton recount variance |
| 16 | Low | Carton recount variance |
| 17 | Low | Carton recount variance |
| 18 | Low | Carton recount variance |
| 19 | Low | Carton recount variance |
| 20 | Medium | Pick-face variance |
| 21 | Medium | Pick-face variance |
| 22 | Medium | Pick-face variance |
| 23 | Medium | Pick-face variance |
| 24 | Medium | Pick-face variance |
| 25 | Medium | Pick-face variance |
| 26 | Medium | Pick-face variance |
| 27 | Medium | Pick-face variance |
| 28 | Medium | Pick-face variance |
| 29 | Medium | Pick-face variance |

## Exception Record Shape

Warehouse exception records are serialized by the order allocation service and consumed by the inventory reconciliation job. The static shape below documents the fields most often inspected during Denver exception triage.

```json
{
  "warehouse_region": "denver",
  "exception_type": "warehouse_exception",
  "inventory_console": "https://inventory.supplydock.example.com/warehouse/denver-1527",
  "sku_family": "SKU-HX9",
  "bin_prefix": "BLN-A7",
  "count_source": "cycle_count_export",
  "allocation_source": "order_allocator",
  "reconciliation_mode": "small_parts_pickface"
}
```

## Operational Notes

- Denver exception records are grouped by inventory console URL, SKU family, bin location, on-hand count, and missing quantity.
- HX9 small-parts SKUs are eligible for automated replenishment only when the bin location is present in the A7 register.
- Count values in the on-hand ledger and missing ledger are intentionally stored without commas, units, or labels.
- The exception dashboard treats inventory console links as immutable identifiers for warehouse views.
- Bin locations are case-sensitive and must match the warehouse management system export exactly.

## Related Static Files

```text
warehouse-exceptions/
├── README.md
├── denver/
│   ├── inventory-console-links.md
│   ├── hx9-sku-family.md
│   ├── a7-bin-register.md
│   ├── count-bands.md
│   └── missing-quantity-buckets.md
└── schemas/
    ├── exception-record.schema.json
    └── reconciliation-ledger.schema.json
```
