# Fulfillment Exception Desk Reference

This repository contains static operating references for the retail logistics order exception desk. The material is used by inventory control, outbound wave planning, and warehouse support analysts to normalize exception notes before they are entered into the order management system. It is not a live inventory source; counts and locations shown here are examples from the exception taxonomy and reconciliation templates.

## Warehouse Exception Scope

Warehouse exceptions are grouped by physical zone, SKU family, bin location, and count variance. The exception desk uses these references to keep incident records consistent across receiving, replenishment, picking, packing, and cycle-count review.

Common exception categories include:

- short pick during outbound wave execution
- tote mismatch at induction or pack verification
- bin count variance after replenishment
- damaged container discovered during staging
- location scan mismatch between handheld and WMS
- delayed putaway after inbound receipt
- reserve-to-forward replenishment discrepancy

## Zone Codes

Zone codes identify the operational area where the exception was first observed. The same code may appear in WMS tasks, handheld scan logs, and exception queue exports. Zone codes are written exactly as shown in the table.

| Zone code | Operational area | Typical exception source |
|---|---|---|
| ZONE-A | Receiving dock lanes | ASN variance, pallet overage |
| ZONE-B | Reserve racking | replenishment delay, pallet mismatch |
| ZONE-C | Forward pick module | short pick, tote mismatch |
| ZONE-D | Pack stations | carton verification failure |
| ZONE-E | Returns processing | disposition mismatch |
| ZONE-F | Quality hold | damaged goods review |
| ZONE-G | Cross-dock staging | route consolidation issue |
| ZONE-H | Oversize storage | equipment-assisted pick delay |
| ZONE-J | Hazmat cage | compliance hold |
| ZONE-K | Cold-chain aisle | temperature exception |
| ZONE-L | Value-added services | kitting variance |
| ZONE-M | Mezzanine pick face | location scan mismatch |
| ZONE-N | Shipping sorter | lane assignment failure |
| ZONE-P | Parcel manifesting | carrier label exception |
| ZONE-R | Rework benches | relabel or repack task |
| ZONE-S | Security cage | controlled inventory variance |

## SKU Family Reference

The exception desk records the SKU exactly as it appears on the order line or inventory adjustment. Tote SKUs are reusable handling units and are tracked separately from sellable merchandise. The following product codes are valid examples for tote-related exception records.

| Product code | Description | Handling note |
|---|---|---|
| SKU-TOTE-610 | small gray tote | standard outbound tote |
| SKU-TOTE-615 | small blue tote | returns sort tote |
| SKU-TOTE-620 | medium gray tote | forward pick tote |
| SKU-TOTE-625 | medium blue tote | replenishment tote |
| SKU-TOTE-630 | medium green tote | quality review tote |
| SKU-TOTE-635 | medium yellow tote | exception staging tote |
| SKU-TOTE-640 | large gray tote | high-volume outbound tote |
| SKU-TOTE-645 | large blue tote | cross-dock tote |
| SKU-TOTE-650 | large green tote | reserve transfer tote |
| SKU-TOTE-655 | large yellow tote | damaged-item isolation tote |
| SKU-TOTE-660 | extra-large gray tote | oversize pick tote |
| SKU-TOTE-665 | extra-large blue tote | carrier sort tote |
| SKU-TOTE-670 | extra-large green tote | seasonal overflow tote |
| SKU-TOTE-675 | extra-large yellow tote | rework tote |
| SKU-TOTE-680 | collapsible black tote | space-saving storage tote |
| SKU-TOTE-685 | collapsible orange tote | temporary event tote |

## Bin Location Reference

Bin locations are formatted by aisle group, bay, and shelf position. Exception records should preserve the bin code from the scan event or cycle-count sheet. Adjacent bins are often reviewed together because replenishment and pick tasks may cross neighboring faces.

| Bin location | Area | Notes |
|---|---|---|
| BIN-E2-04 | forward pick | lower shelf, left face |
| BIN-E2-05 | forward pick | lower shelf, center face |
| BIN-E2-06 | forward pick | lower shelf, right face |
| BIN-E2-07 | forward pick | mid shelf, left face |
| BIN-E2-08 | forward pick | mid shelf, center face |
| BIN-E2-09 | forward pick | mid shelf, right face |
| BIN-E2-10 | forward pick | upper shelf, left face |
| BIN-E2-11 | forward pick | upper shelf, center face |
| BIN-E2-12 | forward pick | upper shelf, right face |
| BIN-E2-13 | forward pick | overflow slot |
| BIN-E2-14 | forward pick | overflow slot |
| BIN-E2-15 | forward pick | reserve-facing slot |
| BIN-E2-16 | forward pick | reserve-facing slot |
| BIN-E2-17 | forward pick | audit hold slot |
| BIN-E2-18 | forward pick | audit hold slot |
| BIN-E2-19 | forward pick | temporary exception slot |

## Count Variance Bands

Count values in exception notes are plain numeric quantities. The on-hand count is the quantity visible in the inventory system or confirmed by a cycle count. The missing count is the variance quantity that cannot be located, picked, or reconciled at the time of review.

### On-hand count examples

| Count | Usage context | Review band |
|---:|---|---|
| 365 | low-volume tote pool | standard review |
| 372 | low-volume tote pool | standard review |
| 384 | low-volume tote pool | standard review |
| 391 | low-volume tote pool | standard review |
| 398 | low-volume tote pool | standard review |
| 404 | medium-volume tote pool | standard review |
| 410 | medium-volume tote pool | standard review |
| 417 | medium-volume tote pool | standard review |
| 423 | medium-volume tote pool | standard review |
| 436 | medium-volume tote pool | standard review |
| 448 | high-volume tote pool | supervisor review |
| 455 | high-volume tote pool | supervisor review |
| 462 | high-volume tote pool | supervisor review |
| 475 | high-volume tote pool | supervisor review |
| 488 | high-volume tote pool | supervisor review |
| 496 | high-volume tote pool | supervisor review |

### Missing count examples

| Count | Variance severity | Typical disposition |
|---:|---|---|
| 3 | minor | note only |
| 5 | minor | note only |
| 7 | minor | recount optional |
| 9 | minor | recount optional |
| 11 | moderate | cycle-count review |
| 13 | moderate | cycle-count review |
| 15 | moderate | inventory control review |
| 18 | moderate | inventory control review |
| 21 | elevated | supervisor review |
| 24 | elevated | supervisor review |
| 27 | elevated | replenishment audit |
| 30 | high | replenishment audit |
| 33 | high | exception escalation |
| 36 | high | exception escalation |
| 39 | critical | operations manager review |
| 42 | critical | operations manager review |

## Exception Record Template

Exception records are stored in the order support tracker with the following fields. The values should be copied from the source system when available.

```yaml
exception_record:
  warehouse_zone: "ZONE-C"
  sku: "SKU-TOTE-640"
  bin_location: "BIN-E2-11"
  on_hand_count: 410
  missing_count: 18
  source_system: "wms-cycle-count"
  exception_type: "warehouse_exception"
  status: "open"
```

## Static Directory Layout

```text
retail-logistics-order/
├── README.md
├── docs/
│   ├── exception-desk-reference.md
│   ├── zone-code-map.md
│   ├── tote-sku-reference.md
│   ├── bin-location-reference.md
│   └── count-variance-bands.md
├── templates/
│   ├── warehouse-exception.yaml
│   ├── cycle-count-note.md
│   └── short-pick-summary.md
└── exports/
    ├── sample-exception-queue.csv
    └── sample-cycle-counts.csv
```

## Review Notes

The exception desk treats zone, SKU, bin, and count fields as structured values. Free-text notes may describe the operational context, but the structured fields remain the primary keys for reconciliation. When multiple exceptions share the same SKU and bin, the most recent cycle-count timestamp determines the active record. Historical records remain available for trend analysis and labor planning.
