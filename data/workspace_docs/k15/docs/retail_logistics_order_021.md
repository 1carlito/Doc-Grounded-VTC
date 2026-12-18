# Trailmaker Warehouse Exception Reference

Static reference for the South fulfillment node exception desk. This document is maintained in the `retail-logistics-order` workspace and describes inventory count links, SKU families, bin labels, and count values commonly used in warehouse exception notes. Values listed here are reference artifacts for reconciliation screens, handheld scanner exports, and order hold annotations.

## Inventory Count Workbench Links

The South node count workbench stores cycle-count snapshots by aisle group and count batch. Links in this table are used by exception analysts when comparing order allocation records against the inventory service. All entries use the same internal host and path convention.

| Count area | Workbench URL | Notes |
|---|---|---|
| South 1724 | https://inventory.trailmaker.example.net/counts/south-1724 | Apparel reserve count |
| South 1725 | https://inventory.trailmaker.example.net/counts/south-1725 | Footwear overflow count |
| South 1726 | https://inventory.trailmaker.example.net/counts/south-1726 | Pick-face recount |
| South 1727 | https://inventory.trailmaker.example.net/counts/south-1727 | Damaged-carton review |
| South 1728 | https://inventory.trailmaker.example.net/counts/south-1728 | Late-wave adjustment |
| South 1729 | https://inventory.trailmaker.example.net/counts/south-1729 | Tote variance review |
| South 1730 | https://inventory.trailmaker.example.net/counts/south-1730 | Scanner import batch |
| South 1731 | https://inventory.trailmaker.example.net/counts/south-1731 | Exception queue reference |
| South 1732 | https://inventory.trailmaker.example.net/counts/south-1732 | Replenishment audit |
| South 1733 | https://inventory.trailmaker.example.net/counts/south-1733 | Short-pick review |
| South 1734 | https://inventory.trailmaker.example.net/counts/south-1734 | Manual adjustment batch |
| South 1735 | https://inventory.trailmaker.example.net/counts/south-1735 | Returns putaway count |
| South 1736 | https://inventory.trailmaker.example.net/counts/south-1736 | Cross-dock exception |
| South 1737 | https://inventory.trailmaker.example.net/counts/south-1737 | Carton split review |
| South 1738 | https://inventory.trailmaker.example.net/counts/south-1738 | Hold-release audit |
| South 1739 | https://inventory.trailmaker.example.net/counts/south-1739 | End-of-shift snapshot |

## SKU Reference Set: Trail Duffel Family

The following product codes appear in the order exception fixtures for the Trail Duffel family. They share the `SKU-TD-` prefix and are treated as sibling SKUs for allocation, substitution, and cartonization tests.

| Product code | Description | Pack class |
|---|---|---|
| SKU-TD-7309 | Trail Duffel graphite 35L | Standard |
| SKU-TD-7310 | Trail Duffel graphite 45L | Standard |
| SKU-TD-7311 | Trail Duffel graphite 60L | Oversize |
| SKU-TD-7312 | Trail Duffel moss 35L | Standard |
| SKU-TD-7313 | Trail Duffel moss 45L | Standard |
| SKU-TD-7314 | Trail Duffel moss 60L | Oversize |
| SKU-TD-7315 | Trail Duffel clay 35L | Standard |
| SKU-TD-7316 | Trail Duffel clay 45L | Standard |
| SKU-TD-7317 | Trail Duffel clay 60L | Oversize |
| SKU-TD-7318 | Trail Duffel navy 35L | Standard |
| SKU-TD-7319 | Trail Duffel navy 45L | Standard |
| SKU-TD-7320 | Trail Duffel navy 60L | Oversize |
| SKU-TD-7321 | Trail Duffel black 35L | Standard |
| SKU-TD-7322 | Trail Duffel black 45L | Standard |
| SKU-TD-7323 | Trail Duffel black 60L | Oversize |
| SKU-TD-7324 | Trail Duffel sand 35L | Standard |

## Bin Location Map: C14 Section

Bin labels in the C14 aisle are encoded as `BIN-C14-S#` for shelf positions and are mirrored in scanner exports, pick tickets, and exception comments. The table below is the static map used by the South node training fixtures.

| Bin location | Zone | Handling note |
|---|---|---|
| BIN-C14-S1 | C14 | Lower shelf, left bay |
| BIN-C14-S2 | C14 | Lower shelf, center bay |
| BIN-C14-S3 | C14 | Lower shelf, right bay |
| BIN-C14-S4 | C14 | Mid shelf, left bay |
| BIN-C14-S5 | C14 | Mid shelf, center bay |
| BIN-C14-S6 | C14 | Mid shelf, right bay |
| BIN-C14-S7 | C14 | Upper shelf, left bay |
| BIN-C14-S8 | C14 | Upper shelf, center bay |
| BIN-C14-S9 | C14 | Upper shelf, right bay |
| BIN-C14-S10 | C14 | Reserve slot, left bay |
| BIN-C14-S11 | C14 | Reserve slot, center bay |
| BIN-C14-S12 | C14 | Reserve slot, right bay |
| BIN-C14-S13 | C14 | Overflow slot, left bay |
| BIN-C14-S14 | C14 | Overflow slot, center bay |
| BIN-C14-S15 | C14 | Overflow slot, right bay |
| BIN-C14-S16 | C14 | Audit-only slot |

## On-Hand Count Values

On-hand counts are stored as plain numeric values in the exception export. The following values are used in fixture rows for high-volume SKU reconciliation and should remain unformatted in CSV and JSON payloads.

```text
214
215
216
217
218
219
220
221
222
223
224
225
226
227
228
229
```

## Missing Count Values

Missing counts are also represented as plain numeric values. These values appear in short-pick, mis-scan, and carton discrepancy examples. They are intentionally listed without units or punctuation to match scanner output.

```text
0
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
```

## Exception Record Shape

Warehouse exception records combine the count workbench URL, SKU, bin location, on-hand count, and missing count. The canonical fixture shape is shown below for reference only.

```json
{
  "node": "south",
  "exception_type": "warehouse_exception",
  "inventory_url": "https://inventory.trailmaker.example.net/counts/south-1731",
  "sku": "SKU-TD-7318",
  "bin_location": "BIN-C14-S2",
  "on_hand_count": 228,
  "missing_count": 3,
  "status": "open"
}
```

## Operational Notes

- Count workbench links are internal service URLs and are not customer-facing.
- SKU codes in the Trail Duffel family are allocated from the same replenishment pool.
- C14 bin labels are scanner-visible and must match the physical shelf placards.
- Numeric count fields are stored as integers in the order exception service.
- Exception records may be joined with pick tickets, carton manifests, and cycle-count snapshots during reconciliation.
