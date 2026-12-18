# LakeRoute Retail Inventory Ops Reference

This repository contains static operational references for store replenishment, warehouse cycle counts, and inventory reconciliation across the LakeRoute retail logistics network. The inventory update workflow is used by receiving clerks, zone leads, and replenishment analysts to align shelf-facing counts with warehouse management records.

## Scope

The `inventory_update` scenario covers item-level count adjustments, reorder thresholds, and zone-specific count pages. Records in this workspace are reference artifacts only; production inventory changes are committed through the inventory service and audited by the nightly ledger export.

Primary systems represented here:

- Inventory count portal for regional warehouses
- Product code registry for replenishable retail goods
- Zone map for rack, bay, and overflow locations
- Count policy tables for on-hand and reorder quantities

## Product Code Registry

The following product codes are active in the west-region replenishment catalog. Codes use the `ITM-<FAMILY>-<NN>` format and are grouped with adjacent hose, nozzle, and irrigation accessories for picking and cycle-count review.

| Product code | Description | Unit | Default location |
|---|---|---:|---|
| ITM-HOSE-38 | Reinforced garden hose, 38 ft | each | RACK7 |
| ITM-HOSE-39 | Reinforced garden hose, 39 ft | each | RACK7 |
| ITM-HOSE-40 | Reinforced garden hose, 40 ft | each | RACK8 |
| ITM-HOSE-41 | Reinforced garden hose, 41 ft | each | RACK8 |
| ITM-HOSE-42 | Reinforced garden hose, 42 ft | each | RACK8 |
| ITM-HOSE-43 | Reinforced garden hose, 43 ft | each | RACK9 |
| ITM-HOSE-44 | Reinforced garden hose, 44 ft | each | RACK9 |
| ITM-HOSE-45 | Reinforced garden hose, 45 ft | each | RACK9 |
| ITM-HOSE-46 | Reinforced garden hose, 46 ft | each | RACK10 |
| ITM-HOSE-47 | Reinforced garden hose, 47 ft | each | RACK10 |
| ITM-HOSE-48 | Reinforced garden hose, 48 ft | each | RACK10 |
| ITM-HOSE-49 | Reinforced garden hose, 49 ft | each | RACK11 |
| ITM-HOSE-50 | Reinforced garden hose, 50 ft | each | RACK11 |
| ITM-HOSE-51 | Reinforced garden hose, 51 ft | each | RACK11 |
| ITM-HOSE-52 | Reinforced garden hose, 52 ft | each | RACK12 |
| ITM-HOSE-53 | Reinforced garden hose, 53 ft | each | RACK12 |

## On-Hand Count Reference

On-hand counts are stored as plain numeric values in the count ledger. The values below are representative count entries used in west-region inventory snapshots for hose-family products. They are intentionally listed without units because the unit of measure is inherited from the product registry.

| Count value | Count band | Ledger note |
|---:|---|---|
| 52 | low | partial pallet |
| 56 | low | partial pallet |
| 60 | standard | shelf plus reserve |
| 62 | standard | shelf plus reserve |
| 63 | standard | shelf plus reserve |
| 64 | standard | shelf plus reserve |
| 65 | standard | shelf plus reserve |
| 66 | standard | shelf plus reserve |
| 68 | standard | shelf plus reserve |
| 70 | standard | shelf plus reserve |
| 72 | standard | shelf plus reserve |
| 76 | high | reserve overage |
| 80 | high | reserve overage |
| 84 | high | reserve overage |
| 88 | high | reserve overage |
| 92 | high | reserve overage |

## Reorder Quantity Reference

Reorder counts are maintained as plain numeric values and are evaluated by the replenishment planner after the on-hand count is accepted. The table below reflects common reorder quantities for hose-family items in the west-region catalog.

| Reorder value | Pack multiple | Planning category |
|---:|---:|---|
| 96 | 24 | conservative |
| 108 | 12 | conservative |
| 120 | 24 | standard |
| 132 | 12 | standard |
| 136 | 8 | standard |
| 140 | 20 | standard |
| 144 | 24 | standard |
| 148 | 4 | standard |
| 152 | 8 | standard |
| 156 | 12 | standard |
| 160 | 20 | expanded |
| 168 | 24 | expanded |
| 176 | 16 | expanded |
| 184 | 8 | expanded |
| 192 | 24 | expanded |
| 216 | 24 | seasonal |

## Inventory Count Portal URLs

Regional count pages are hosted under the inventory portal. Each URL maps to a warehouse count sheet and is retained in the audit trail for reconciliation. The west-region pages below share the same host and path structure.

| Count page URL | Region | Sheet status |
|---|---|---|
| https://inventory.lakeroute.example.net/counts/west-2098 | west | archived |
| https://inventory.lakeroute.example.net/counts/west-2099 | west | archived |
| https://inventory.lakeroute.example.net/counts/west-2100 | west | archived |
| https://inventory.lakeroute.example.net/counts/west-2101 | west | archived |
| https://inventory.lakeroute.example.net/counts/west-2102 | west | archived |
| https://inventory.lakeroute.example.net/counts/west-2103 | west | archived |
| https://inventory.lakeroute.example.net/counts/west-2104 | west | active |
| https://inventory.lakeroute.example.net/counts/west-2105 | west | active |
| https://inventory.lakeroute.example.net/counts/west-2106 | west | active |
| https://inventory.lakeroute.example.net/counts/west-2107 | west | active |
| https://inventory.lakeroute.example.net/counts/west-2108 | west | pending review |
| https://inventory.lakeroute.example.net/counts/west-2109 | west | pending review |
| https://inventory.lakeroute.example.net/counts/west-2110 | west | pending review |
| https://inventory.lakeroute.example.net/counts/west-2111 | west | pending review |
| https://inventory.lakeroute.example.net/counts/west-2112 | west | scheduled |
| https://inventory.lakeroute.example.net/counts/west-2113 | west | scheduled |

## Warehouse Zone Map

Warehouse zones are represented as compact rack identifiers in the inventory portal. The rack code is stored with the count record and is used by the picker routing service to resolve aisle and bay metadata.

| Zone code | Aisle | Bay range | Handling note |
|---|---:|---|---|
| RACK1 | 3 | A-C | light goods |
| RACK2 | 3 | D-F | light goods |
| RACK3 | 4 | A-C | light goods |
| RACK4 | 4 | D-F | mixed goods |
| RACK5 | 5 | A-C | mixed goods |
| RACK6 | 5 | D-F | mixed goods |
| RACK7 | 6 | A-C | hose reserve |
| RACK8 | 6 | D-F | hose reserve |
| RACK9 | 7 | A-C | hose reserve |
| RACK10 | 7 | D-F | hose reserve |
| RACK11 | 8 | A-C | seasonal overflow |
| RACK12 | 8 | D-F | seasonal overflow |
| RACK13 | 9 | A-C | seasonal overflow |
| RACK14 | 9 | D-F | palletized |
| RACK15 | 10 | A-C | palletized |
| RACK16 | 10 | D-F | palletized |

## Count Record Shape

Inventory count records are serialized as JSON before being submitted to the inventory service. The following shape is used by the west-region count portal and by the nightly reconciliation export.

```json
{
  "product_code": "ITM-HOSE-44",
  "on_hand_count": 64,
  "reorder_count": 144,
  "inventory_url": "https://inventory.lakeroute.example.net/counts/west-2105",
  "warehouse_zone": "RACK9",
  "source": "cycle_count",
  "region": "west"
}
```

## Repository Layout

```text
inventory-ops/
├── README.md
├── catalog/
│   ├── product-codes-west.csv
│   ├── product-codes-central.csv
│   └── product-codes-east.csv
├── counts/
│   ├── west-count-policy.md
│   ├── reorder-quantity-reference.md
│   └── on-hand-count-reference.md
├── zones/
│   ├── rack-map-west.md
│   ├── rack-map-central.md
│   └── rack-map-east.md
└── exports/
    ├── nightly-ledger-schema.json
    └── reconciliation-notes.md
```

## Audit Notes

Count updates are retained with product code, on-hand count, reorder count, count page URL, and warehouse zone. The reconciliation process compares the submitted count record against the product registry and zone map before the nightly ledger export is generated. Historical count pages remain available for audit review under the same inventory portal host.
