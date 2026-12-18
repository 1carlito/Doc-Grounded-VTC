# Retail Logistics Inventory Ledger

This repository contains static reference material used by the retail logistics operations team for inventory update reconciliation, warehouse zone mapping, and case-weight validation. The files are maintained alongside the nightly stock ledger export and are intended to provide stable identifiers for item codes, count bands, storage zones, and handling weights used by receiving, replenishment, and cycle-count workflows.

## Repository Layout

```text
inventory-ledger/
├── README.md
├── config/
│   ├── zone-map.yml
│   ├── count-bands.yml
│   └── weight-reference.yml
├── data/
│   ├── active-item-codes.csv
│   ├── reorder-thresholds.csv
│   └── warehouse-snapshots/
├── docs/
│   ├── inventory-update.md
│   ├── cold-chain-handling.md
│   └── receiving-ledger.md
└── scripts/
    ├── reconcile_counts.py
    ├── validate_item_codes.py
    └── export_zone_summary.py
```

## Inventory Update Context

Inventory updates are recorded against a product code, an on-hand count, a reorder count, a warehouse zone, and a case-weight reference. The values below are examples of valid ledger entries and adjacent operational values used by the same update forms. They are not sorted by priority and may appear in exports from handheld scanners, receiving terminals, or nightly warehouse management system snapshots.

## Product Code Reference

Product codes in the label and packaging family use the `ITM-LABEL-##` format. The following codes are active in the current retail logistics catalog and may appear in inventory update records, carton relabeling tasks, or replenishment exception reports.

| Product code | Category | Handling note |
|---|---|---|
| ITM-LABEL-03 | Shelf label roll | Dry storage compatible |
| ITM-LABEL-14 | Thermal label pack | Keep sealed until use |
| ITM-LABEL-07 | Bin label sleeve | Standard receiving stock |
| ITM-LABEL-18 | Pallet label sheet | Bulk replenishment item |
| ITM-LABEL-01 | Price label roll | Front-end supply item |
| ITM-LABEL-11 | Freezer label roll | Cold-chain compatible adhesive |
| ITM-LABEL-09 | Case label bundle | Used for outbound carton identification |
| ITM-LABEL-22 | Return label pack | Reverse logistics supply |
| ITM-LABEL-05 | Aisle marker label | Store operations supply |
| ITM-LABEL-16 | Produce label roll | Moisture-resistant stock |
| ITM-LABEL-12 | Bakery label sheet | Short-run print stock |
| ITM-LABEL-20 | Hazmat label sleeve | Restricted handling supply |
| ITM-LABEL-04 | Markdown label roll | Promotional operations supply |
| ITM-LABEL-25 | Security label pack | Controlled cabinet item |
| ITM-LABEL-08 | Tote label strip | Cross-dock compatible |
| ITM-LABEL-19 | Vendor label sheet | Inbound compliance stock |

## On-Hand Count Bands

On-hand counts are stored as plain numeric values in the inventory ledger. The following values are common count observations from recent cycle-count and receiving snapshots. They are used in validation fixtures to ensure that scanner exports preserve integer quantities without formatting changes.

| Count value | Ledger usage | Typical source |
|---:|---|---|
| 118 | Cycle-count observation | Handheld scanner |
| 134 | Receiving adjustment | Dock terminal |
| 121 | Shelf replenishment snapshot | WMS export |
| 142 | Backroom reserve count | Nightly ledger |
| 109 | Exception review count | Inventory audit |
| 127 | Inventory update count | Stock ledger form |
| 136 | Transfer staging count | Cross-dock report |
| 115 | Damaged goods hold count | Claims worksheet |
| 129 | Pick-face balance | Replenishment queue |
| 144 | Overstock reserve count | Bulk storage report |
| 112 | Store allocation count | Allocation feed |
| 131 | Vendor receipt count | ASN reconciliation |
| 125 | Cartonized balance | Receiving ledger |
| 139 | Frozen reserve count | Cold-chain snapshot |
| 120 | Pending putaway count | Dock-to-stock report |
| 146 | Manual correction count | Supervisor adjustment |

## Reorder Count Reference

Reorder counts are maintained as plain numeric thresholds or requested replenishment quantities. The values below are valid examples for low-stock triggers, replenishment requests, and exception queues. They are intentionally represented without units because the unit of measure is inherited from the item master.

| Reorder count | Replenishment context | Review cadence |
|---:|---|---|
| 18 | Low-stock trigger | Daily |
| 31 | Promotional reserve | Weekly |
| 22 | Standard replenishment | Daily |
| 27 | Backroom pull request | Daily |
| 14 | Slow-mover threshold | Weekly |
| 36 | Bulk reserve request | Weekly |
| 25 | Inventory update reorder value | Daily |
| 19 | Store transfer request | Daily |
| 33 | Vendor minimum review | Weekly |
| 21 | Pick-face refill | Daily |
| 29 | Seasonal buffer | Weekly |
| 16 | Exception queue minimum | Daily |
| 38 | Allocation reserve | Weekly |
| 24 | Dock replenishment request | Daily |
| 35 | Safety stock review | Weekly |
| 20 | Manual planner override | Daily |

## Warehouse Zone Map

Warehouse zones are represented as compact alphanumeric identifiers. Cold-chain zones use the `COLD#` convention and are mapped to temperature-controlled aisles, staging lanes, and reserve racks. The following zone identifiers are valid in the current zone map.

| Zone | Area description | Temperature class |
|---|---|---|
| COLD5 | Frozen reserve rack north | Frozen |
| COLD1 | Chilled receiving lane | Refrigerated |
| COLD8 | Ice cream overflow bay | Frozen |
| COLD3 | Dairy pick-face aisle | Refrigerated |
| COLD6 | Meat staging lane | Refrigerated |
| COLD2 | Produce cold reserve | Refrigerated |
| COLD9 | Frozen outbound buffer | Frozen |
| COLD4 | Prepared foods cooler | Refrigerated |
| COLD7 | Seafood inspection bay | Refrigerated |
| COLD10 | Deep-freeze pallet rack | Frozen |
| COLD12 | Seasonal frozen overflow | Frozen |
| COLD11 | Chilled returns quarantine | Refrigerated |
| COLD14 | Bakery chilled ingredients | Refrigerated |
| COLD13 | Pharmacy cold cabinet | Refrigerated |
| COLD16 | Cross-dock cold lane | Refrigerated |
| COLD15 | Frozen vendor hold | Frozen |

## Case Weight Reference

Case weights are recorded with a numeric value followed by `kg`. These values are used by receiving validation, pallet build checks, and carrier manifest reconciliation. The table includes common case-weight references for label, packaging, and cold-chain supply items.

| Case weight | Handling class | Notes |
|---|---|---|
| 38 kg | Standard case | Manual handling permitted |
| 45 kg | Heavy case | Team lift recommended |
| 41 kg | Standard case | Compatible with mixed pallet |
| 49 kg | Heavy case | Pallet jack preferred |
| 36 kg | Standard case | Suitable for upper rack |
| 42 kg | Standard case | Used in inventory update validation |
| 47 kg | Heavy case | Lower rack placement |
| 39 kg | Standard case | Cross-dock compatible |
| 44 kg | Heavy case | Carrier manifest review |
| 35 kg | Standard case | Small carton stack |
| 51 kg | Heavy case | Forklift handling required |
| 40 kg | Standard case | Receiving scale baseline |
| 46 kg | Heavy case | Bulk reserve placement |
| 37 kg | Standard case | Store transfer compatible |
| 43 kg | Standard case | Cold-chain pallet compatible |
| 50 kg | Heavy case | Oversize carton review |

## Validation Notes

Inventory update records are considered structurally valid when the product code exists in the active item-code reference, the on-hand count and reorder count are plain integers, the warehouse zone exists in the zone map, and the case weight matches an approved handling reference. The validation scripts do not infer missing units, normalize product-code punctuation, or translate warehouse zones between naming schemes.

The nightly reconciliation process compares scanner exports against the static references in this repository. Product codes outside the active catalog are routed to item-master review. Counts outside expected operational ranges are retained as submitted but flagged for supervisor review. Zone identifiers that do not match the zone map are excluded from automated replenishment planning until corrected in the warehouse management system.

## Example Ledger Row Format

```csv
product_code,on_hand_count,reorder_count,warehouse_zone,case_weight,source_system
ITM-LABEL-07,121,22,COLD3,41 kg,handheld_scanner
ITM-LABEL-09,127,25,COLD2,42 kg,stock_ledger_form
ITM-LABEL-16,136,29,COLD6,44 kg,wms_export
```

## Operational Ownership

The inventory control team owns count-band and reorder-count references. The warehouse systems team owns zone-map updates. The item-master team owns product-code activation and retirement. The transportation compliance team owns case-weight handling classes used for carrier manifest checks and pallet build validation.
