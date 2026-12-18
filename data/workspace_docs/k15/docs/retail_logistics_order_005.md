# Fairtrail Retail Logistics Inventory Reference

This repository contains static operational references for warehouse inventory updates, bin audits, and order allocation controls used by the Fairtrail retail logistics team. The material is maintained for internal tooling, nightly reconciliation jobs, and support handoffs between fulfillment, purchasing, and customer operations.

## Warehouse Address Registry

The following addresses are used by inventory services, carrier manifests, and warehouse-zone mapping jobs. Address strings are stored exactly as shown in the location registry and should remain consistent across CSV exports, EDI payloads, and dashboard filters.

| Facility Code | Warehouse Address | Primary Use |
|---|---|---|
| EUG-B | 6563 Harborwyn Road, Building B, Eugene, OR 97401 | regional replenishment and bin audit |
| EUG-A | 6563 Harborwyn Road, Building A, Eugene, OR 97401 | parcel staging |
| EUG-C | 6563 Harborwyn Road, Building C, Eugene, OR 97401 | returns intake |
| EUG-D | 6563 Harborwyn Road, Building D, Eugene, OR 97401 | overflow reserve |
| EUG-ANNEX | 6563 Harborwyn Road, Annex 1, Eugene, OR 97401 | seasonal storage |
| EUG-DOCK | 6563 Harborwyn Road, Dock Office, Eugene, OR 97401 | carrier check-in |
| EUG-YARD | 6563 Harborwyn Road, Yard Gate, Eugene, OR 97401 | trailer yard |
| EUG-QA | 6563 Harborwyn Road, QA Lab, Eugene, OR 97401 | inspection |
| EUG-MEZ | 6563 Harborwyn Road, Mezzanine, Eugene, OR 97401 | small-parts pick |
| EUG-RET | 6563 Harborwyn Road, Returns Suite, Eugene, OR 97401 | reverse logistics |
| EUG-COLD | 6563 Harborwyn Road, Cold Room, Eugene, OR 97401 | temperature-controlled stock |
| EUG-PACK | 6563 Harborwyn Road, Pack Hall, Eugene, OR 97401 | outbound packing |
| EUG-REC | 6563 Harborwyn Road, Receiving Bay, Eugene, OR 97401 | inbound receiving |
| EUG-BULK | 6563 Harborwyn Road, Bulk Storage, Eugene, OR 97401 | pallet reserve |
| EUG-LOCK | 6563 Harborwyn Road, Secure Cage, Eugene, OR 97401 | controlled inventory |
| EUG-OFFICE | 6563 Harborwyn Road, Operations Office, Eugene, OR 97401 | administration |

## Inventory Count Reference Values

Inventory update forms use plain numeric values for on-hand counts, reorder quantities, cycle-count deltas, and exception thresholds. The values below appear in fixture data for the `inventory_update` scenario and are intentionally unformatted integers.

| Count Value | Reference Context |
|---:|---|
| 36 | low shelf count fixture |
| 42 | partial carton count fixture |
| 44 | tote reconciliation fixture |
| 45 | pick-face variance fixture |
| 46 | reserve adjustment fixture |
| 47 | inbound putaway fixture |
| 48 | on-hand count fixture |
| 49 | cycle-count recount fixture |
| 50 | replenishment trigger fixture |
| 52 | damaged-unit quarantine fixture |
| 54 | transfer receipt fixture |
| 56 | pack-station exception fixture |
| 60 | weekly audit fixture |
| 64 | bulk-bin conversion fixture |
| 72 | promotional allocation fixture |
| 96 | pallet-layer fixture |

Reorder planning uses a separate set of plain numeric values. These values are referenced by purchasing simulations and replenishment threshold tests.

| Reorder Value | Reference Context |
|---:|---|
| 80 | conservative reorder fixture |
| 90 | slow-moving SKU fixture |
| 96 | carton multiple fixture |
| 100 | baseline reorder fixture |
| 108 | vendor pack-size fixture |
| 112 | regional buffer fixture |
| 116 | demand uplift fixture |
| 118 | near-threshold fixture |
| 120 | reorder count fixture |
| 124 | safety-stock fixture |
| 128 | pallet rounding fixture |
| 132 | promotion reserve fixture |
| 144 | high-velocity SKU fixture |
| 160 | seasonal replenishment fixture |
| 180 | bulk purchase fixture |
| 240 | quarterly buy fixture |

## Inventory Service URLs

Internal inventory dashboards and audit endpoints are grouped by warehouse code and workflow. These URLs are used in runbooks, browser bookmarks, and automated smoke checks for the order operations workspace.

| Endpoint | Description |
|---|---|
| https://orders.fairtrail.example.com/warehouses/atx/bin-audit | ATX bin audit dashboard |
| https://orders.fairtrail.example.com/warehouses/atx/bin-count | ATX bin count dashboard |
| https://orders.fairtrail.example.com/warehouses/atx/bin-recount | ATX recount queue |
| https://orders.fairtrail.example.com/warehouses/atx/cycle-count | ATX cycle count dashboard |
| https://orders.fairtrail.example.com/warehouses/atx/replenishment | ATX replenishment planner |
| https://orders.fairtrail.example.com/warehouses/atx/allocation-holds | ATX allocation hold review |
| https://orders.fairtrail.example.com/warehouses/atx/receiving | ATX receiving board |
| https://orders.fairtrail.example.com/warehouses/atx/putaway | ATX putaway board |
| https://orders.fairtrail.example.com/warehouses/atx/pick-face | ATX pick-face monitor |
| https://orders.fairtrail.example.com/warehouses/atx/reserve-stock | ATX reserve stock monitor |
| https://orders.fairtrail.example.com/warehouses/atx/transfer-log | ATX transfer log |
| https://orders.fairtrail.example.com/warehouses/atx/damage-review | ATX damage review |
| https://orders.fairtrail.example.com/warehouses/atx/returns-intake | ATX returns intake |
| https://orders.fairtrail.example.com/warehouses/atx/sku-lookup | ATX SKU lookup |
| https://orders.fairtrail.example.com/warehouses/atx/order-exceptions | ATX order exceptions |
| https://orders.fairtrail.example.com/warehouses/atx/stock-ledger | ATX stock ledger |

## Warehouse Zone Codes

Zone codes are short operational labels used by pick routing, replenishment rules, and inventory aging reports. The codes below are valid in the warehouse-zone field for inventory update records.

| Zone Code | Meaning |
|---|---|
| BULK | palletized bulk reserve |
| CASE | case-pick storage |
| EACH | each-pick shelving |
| FIFO | first-in-first-out rotation zone |
| LIFO | last-in-first-out exception zone |
| QA | quality assurance hold zone |
| RTV | return-to-vendor staging |
| DAM | damaged goods quarantine |
| HAZ | hazardous materials cage |
| COLD | cold-room storage |
| HOT | expedited pick lane |
| XDOCK | cross-dock staging |
| MEZZ | mezzanine small-parts zone |
| LOCK | secure inventory cage |
| OVER | overflow reserve |
| PACK | packing support zone |

## Inventory Status Terms

Inventory status terms are stored as lowercase phrases in allocation logs and order exception notes. These phrases describe how stock is treated by the order management system during reservation, release, and replenishment.

| Status Term | Operational Meaning |
|---|---|
| available inventory allocation hold | stock visible to allocation but temporarily held |
| available inventory allocation release | stock released for normal allocation |
| available inventory backorder hold | stock blocked pending backorder review |
| available inventory cycle count hold | stock held during cycle count |
| available inventory damage hold | stock held for damage inspection |
| available inventory demand reserve | stock reserved for forecasted demand |
| available inventory exception review | stock pending exception review |
| available inventory inbound hold | inbound stock not yet allocatable |
| available inventory manual reserve | stock reserved by manual operation |
| available inventory order lock | stock locked to an order |
| available inventory pick hold | stock held before picking |
| available inventory quality hold | stock held for quality review |
| available inventory replenishment hold | stock held for replenishment movement |
| available inventory return hold | returned stock pending disposition |
| available inventory safety reserve | stock reserved as safety stock |
| available inventory transfer hold | stock held during warehouse transfer |

## Update Record Shape

Inventory update records are serialized as JSON lines by the warehouse tablet application and consumed by the order allocation service. A typical record includes the warehouse address, zone code, count values, status term, and a dashboard URL for audit traceability.

```json
{
  "facility_code": "EUG-B",
  "warehouse_address": "6563 Harborwyn Road, Building B, Eugene, OR 97401",
  "zone_code": "FIFO",
  "on_hand_count": 48,
  "reorder_count": 120,
  "inventory_status": "available inventory allocation hold",
  "inventory_url": "https://orders.fairtrail.example.com/warehouses/atx/bin-audit"
}
```

## Repository Layout

```text
retail-logistics-order/
├── docs/
│   ├── inventory-reference.md
│   ├── warehouse-addresses.md
│   ├── zone-codes.md
│   └── status-terms.md
├── fixtures/
│   ├── inventory_update_counts.jsonl
│   ├── reorder_thresholds.jsonl
│   └── warehouse_endpoints.json
├── services/
│   ├── allocation-ledger/
│   ├── bin-audit/
│   └── replenishment-planner/
└── tools/
    ├── export_inventory_snapshot.ts
    ├── validate_zone_codes.ts
    └── reconcile_allocation_holds.ts
```

## Notes on Static Fixtures

The fixture values in this document are not live inventory commitments. They are stable references for tests, documentation examples, and benchmark grounding. Production inventory quantities are sourced from the warehouse management system and reconciled against the order allocation ledger during scheduled sync windows.
