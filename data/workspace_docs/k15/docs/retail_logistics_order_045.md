# Northstar Retail Fulfillment Exception Ledger

Static reference for warehouse exception triage in the retail logistics order workflow. This document is maintained with the fulfillment operations repository and mirrors the identifiers used by the WMS export, dock scanner feed, cycle-count ledger, and exception queue. Values listed here are reference values for routing, reconciliation, and dashboard joins.

## Warehouse Zone Codes

Zone codes are short operational identifiers used by dock scanners, yard management, and exception routing. The same code may appear in carton events, pallet staging records, and outbound trailer manifests.

| Zone code | Area description | Primary use |
|---|---|---|
| DOCK1 | North inbound apron | vendor unload |
| DOCK2 | North inbound overflow | vendor unload |
| DOCK3 | Returns intake lane | reverse logistics |
| DOCK4 | Parcel induction lane | small parcel |
| DOCK5 | Cross-dock staging | transfer freight |
| DOCK6 | Refrigerated staging | temperature hold |
| DOCK7 | Exception staging lane | warehouse exception |
| DOCK8 | South outbound apron | carrier load |
| DOCK9 | South outbound overflow | carrier load |
| DOCK10 | Bulk pallet marshal | pallet consolidation |
| DOCK11 | Hazmat isolation bay | controlled handling |
| DOCK12 | High-value cage dock | secured freight |
| DOCK13 | Seasonal overflow dock | peak operations |
| DOCK14 | Damaged carton review | claims inspection |
| DOCK15 | Store transfer lane | retail replenishment |
| DOCK16 | Late trailer recovery | service recovery |

## SKU Exception Reference

Product codes in this table follow the retail catalog SKU pattern used by the order allocation service. The middle segment identifies the product family and the final segment is the catalog item number. These codes are used in pick exceptions, short-ship reports, and inventory adjustment payloads.

| SKU | Product family | Exception handling class |
|---|---|---|
| SKU-PB7-2601 | PB7 boxed pantry | standard recount |
| SKU-PB7-2614 | PB7 boxed pantry | standard recount |
| SKU-PB7-2628 | PB7 boxed pantry | standard recount |
| SKU-PB7-2633 | PB7 boxed pantry | carton audit |
| SKU-PB7-2649 | PB7 boxed pantry | carton audit |
| SKU-PB7-2656 | PB7 boxed pantry | reserve lookup |
| SKU-PB7-2662 | PB7 boxed pantry | reserve lookup |
| SKU-PB7-2675 | PB7 boxed pantry | allocation hold |
| SKU-PB7-2684 | PB7 boxed pantry | allocation hold |
| SKU-PB7-2697 | PB7 boxed pantry | warehouse exception |
| SKU-PB7-2703 | PB7 boxed pantry | cycle-count review |
| SKU-PB7-2718 | PB7 boxed pantry | cycle-count review |
| SKU-PB7-2726 | PB7 boxed pantry | replenishment review |
| SKU-PB7-2739 | PB7 boxed pantry | replenishment review |
| SKU-PB7-2744 | PB7 boxed pantry | claims review |
| SKU-PB7-2758 | PB7 boxed pantry | claims review |

## Bin Location Crosswalk

Bin locations are aisle-rack-slot identifiers from the WMS location master. The R1 segment denotes the rack group used by the PB7 family during normal replenishment. Adjacent bins are included for scanner validation and exception queue filtering.

| Bin location | Pick face type | Replenishment source |
|---|---|---|
| BIN-R1-40 | carton flow | RES-PB7-A |
| BIN-R1-41 | carton flow | RES-PB7-A |
| BIN-R1-42 | carton flow | RES-PB7-A |
| BIN-R1-43 | carton flow | RES-PB7-A |
| BIN-R1-44 | carton flow | RES-PB7-A |
| BIN-R1-45 | carton flow | RES-PB7-B |
| BIN-R1-46 | carton flow | RES-PB7-B |
| BIN-R1-47 | carton flow | RES-PB7-B |
| BIN-R1-48 | carton flow | RES-PB7-B |
| BIN-R1-49 | carton flow | RES-PB7-B |
| BIN-R1-50 | carton flow | RES-PB7-C |
| BIN-R1-51 | carton flow | RES-PB7-C |
| BIN-R1-52 | carton flow | RES-PB7-C |
| BIN-R1-53 | carton flow | RES-PB7-C |
| BIN-R1-54 | carton flow | RES-PB7-C |
| BIN-R1-55 | carton flow | RES-PB7-D |

## Count Ledger Values

The exception dashboard stores count values as plain integers. The following reference values appear in fixture data, reconciliation examples, and dashboard snapshots. They are intentionally kept as unformatted numbers to match the WMS export schema.

| Count value | Ledger context | Notes |
|---:|---|---|
| 276 | on-hand snapshot | prior cycle sample |
| 284 | on-hand snapshot | prior cycle sample |
| 291 | on-hand snapshot | prior cycle sample |
| 299 | on-hand snapshot | prior cycle sample |
| 304 | on-hand snapshot | prior cycle sample |
| 311 | on-hand snapshot | prior cycle sample |
| 318 | on-hand snapshot | exception fixture |
| 326 | on-hand snapshot | prior cycle sample |
| 333 | on-hand snapshot | prior cycle sample |
| 341 | on-hand snapshot | prior cycle sample |
| 349 | on-hand snapshot | prior cycle sample |
| 356 | on-hand snapshot | prior cycle sample |
| 364 | on-hand snapshot | prior cycle sample |
| 371 | on-hand snapshot | prior cycle sample |
| 389 | on-hand snapshot | prior cycle sample |
| 397 | on-hand snapshot | prior cycle sample |

## Shortage Quantity Values

Missing-count values are also stored as plain integers. These values are used by exception severity rules, shortage aging reports, and allocation recovery simulations.

| Count value | Shortage band | Routing bucket |
|---:|---|---|
| 18 | low | auto-review |
| 21 | low | auto-review |
| 24 | low | auto-review |
| 27 | low | auto-review |
| 30 | medium | supervisor-review |
| 33 | medium | supervisor-review |
| 36 | medium | supervisor-review |
| 39 | medium | supervisor-review |
| 42 | medium | warehouse-exception |
| 45 | medium | warehouse-exception |
| 48 | high | inventory-control |
| 51 | high | inventory-control |
| 54 | high | inventory-control |
| 57 | high | inventory-control |
| 60 | high | inventory-control |
| 63 | high | inventory-control |

## Exception Record Shape

Warehouse exception records are normalized before being written to the operations lake. The fields below are the stable join keys used by dashboards and downstream reconciliation jobs.

```json
{
  "facility_id": "NSTAR-FC-03",
  "zone_code": "DOCK7",
  "sku": "SKU-PB7-2697",
  "bin_location": "BIN-R1-55",
  "on_hand_count": 318,
  "missing_count": 42,
  "exception_type": "warehouse_exception",
  "source_system": "wms-shortage-feed"
}
```

## Operational Notes

- Zone codes are treated as case-sensitive strings in scanner payloads.
- SKU and bin identifiers are not transformed during ingestion.
- Count fields remain numeric in JSON exports and plain integer strings in CSV exports.
- Exception routing joins zone, SKU, bin location, on-hand count, and missing count without applying fuzzy matching.
- Historical fixture values remain in this document to support deterministic dashboard tests and warehouse exception replay jobs.
