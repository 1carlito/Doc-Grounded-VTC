# Warehouse Claim Review Ledger

Static reference extract for the warehouse claims review workspace. This document mirrors the identifiers, inventory codes, scanner settings, and valuation bands used by the inbound discrepancy desk for dense mixed-carton investigations. Entries are maintained as a pre-existing operational ledger for reconciliation, audit sampling, and exception routing.

## Claim Queue Snapshot

The following warehouse claim references are active or recently archived in the mixed-stress review queue. All identifiers use the `WHS-CLM-NNNN` format and are grouped here for lookup consistency across receiving, inventory control, and finance review.

| Claim reference | Facility lane | Review state | Evidence bundle |
|---|---:|---|---|
| WHS-CLM-7718 | A3 | intake logged | bundle-a3-7718 |
| WHS-CLM-7724 | B1 | carton audit | bundle-b1-7724 |
| WHS-CLM-7731 | C2 | carrier response | bundle-c2-7731 |
| WHS-CLM-7736 | A5 | inventory hold | bundle-a5-7736 |
| WHS-CLM-7740 | D4 | valuation review | bundle-d4-7740 |
| WHS-CLM-7742 | B7 | discrepancy review | bundle-b7-7742 |
| WHS-CLM-7745 | C6 | photo match | bundle-c6-7745 |
| WHS-CLM-7751 | A2 | cycle count | bundle-a2-7751 |
| WHS-CLM-7758 | E1 | finance pending | bundle-e1-7758 |
| WHS-CLM-7763 | D2 | dock interview | bundle-d2-7763 |
| WHS-CLM-7769 | B4 | exception routed | bundle-b4-7769 |
| WHS-CLM-7774 | C1 | closed partial | bundle-c1-7774 |
| WHS-CLM-7780 | A6 | carrier appeal | bundle-a6-7780 |
| WHS-CLM-7786 | E3 | supervisor review | bundle-e3-7786 |
| WHS-CLM-7791 | D6 | reserve posted | bundle-d6-7791 |
| WHS-CLM-7797 | B8 | archived | bundle-b8-7797 |

## Carrier Tracking Crosswalk

Tracking identifiers below are retained for shipment-level matching. The same format is used by the carrier manifest import, dock scan feed, and claims attachment index.

| Tracking ID | Manifest date | Dock door | Scan disposition |
|---|---|---:|---|
| TBA-7329186004 | 2026-01-08 | 14 | received complete |
| TBA-7329186012 | 2026-01-08 | 16 | short carton |
| TBA-7329186027 | 2026-01-09 | 11 | label exception |
| TBA-7329186033 | 2026-01-09 | 18 | pallet variance |
| TBA-7329186041 | 2026-01-09 | 22 | claim linked |
| TBA-7329186056 | 2026-01-10 | 09 | photo required |
| TBA-7329186068 | 2026-01-10 | 12 | seal verified |
| TBA-7329186075 | 2026-01-10 | 15 | carton crushed |
| TBA-7329186089 | 2026-01-11 | 17 | count pending |
| TBA-7329186094 | 2026-01-11 | 20 | overage noted |
| TBA-7329186106 | 2026-01-11 | 21 | dock hold |
| TBA-7329186119 | 2026-01-12 | 08 | released |
| TBA-7329186125 | 2026-01-12 | 10 | exception cleared |
| TBA-7329186138 | 2026-01-12 | 13 | finance linked |
| TBA-7329186144 | 2026-01-13 | 19 | archive ready |
| TBA-7329186157 | 2026-01-13 | 23 | duplicate review |

## SKU Reference Set

Product codes in this section are the dense mixed-carton SKUs most often appearing in claim packets. The codes are intentionally listed with adjacent family variants to support exact matching during manual review.

| SKU | Product family | Unit pack | Handling class |
|---|---|---:|---|
| SKU-DV4-0806 | drive valve kit | 4 | standard |
| SKU-DV4-0812 | drive valve kit | 4 | standard |
| SKU-DV4-0827 | drive valve kit | 6 | fragile |
| SKU-DV4-0833 | drive valve kit | 6 | fragile |
| SKU-DV4-0841 | drive valve kit | 8 | dense mixed |
| SKU-DV4-0856 | drive valve kit | 8 | dense mixed |
| SKU-DV4-0864 | drive valve kit | 10 | dense mixed |
| SKU-DV4-0879 | drive valve kit | 10 | oversize |
| SKU-DV4-0885 | drive valve kit | 12 | oversize |
| SKU-DV4-0898 | drive valve kit | 12 | standard |
| SKU-DV4-0904 | drive valve kit | 4 | standard |
| SKU-DV4-0917 | drive valve kit | 6 | fragile |
| SKU-DV4-0923 | drive valve kit | 8 | dense mixed |
| SKU-DV4-0936 | drive valve kit | 10 | dense mixed |
| SKU-DV4-0942 | drive valve kit | 12 | oversize |
| SKU-DV4-0959 | drive valve kit | 12 | oversize |

## Lot Number Register

Lot numbers are copied from supplier carton labels and receiving inspection sheets. The register preserves the exact lot string used in the claim packet.

| Lot number | Supplier batch | Inspection lane | Retention bin |
|---|---|---:|---|
| LOT-24B-861 | B-24 | lane 1 | RB-11 |
| LOT-24B-874 | B-24 | lane 2 | RB-12 |
| LOT-24B-882 | B-24 | lane 3 | RB-13 |
| LOT-24B-895 | B-24 | lane 4 | RB-14 |
| LOT-24B-899 | B-24 | lane 5 | RB-15 |
| LOT-24B-904 | B-24 | lane 6 | RB-16 |
| LOT-24B-917 | B-24 | lane 7 | RB-17 |
| LOT-24B-923 | B-24 | lane 8 | RB-18 |
| LOT-24B-936 | B-24 | lane 9 | RB-19 |
| LOT-24B-948 | B-24 | lane 10 | RB-20 |
| LOT-24B-952 | B-24 | lane 11 | RB-21 |
| LOT-24B-967 | B-24 | lane 12 | RB-22 |
| LOT-24B-971 | B-24 | lane 13 | RB-23 |
| LOT-24B-986 | B-24 | lane 14 | RB-24 |
| LOT-24B-994 | B-24 | lane 15 | RB-25 |
| LOT-24B-1007 | B-24 | lane 16 | RB-26 |

## Missing Unit Count Bands

The count band table is used by the discrepancy desk to normalize missing-unit quantities before valuation. Values are plain numeric counts and are not padded.

| Missing count | Severity band | Default sampling rule |
|---:|---|---|
| 3 | low | carton recount |
| 5 | low | carton recount |
| 7 | low | carton recount |
| 9 | moderate | pallet recount |
| 11 | moderate | pallet recount |
| 13 | moderate | pallet recount |
| 16 | elevated | supervisor sample |
| 18 | elevated | supervisor sample |
| 21 | elevated | supervisor sample |
| 24 | high | full lane audit |
| 27 | high | full lane audit |
| 31 | high | full lane audit |
| 34 | critical | inventory freeze |
| 38 | critical | inventory freeze |
| 42 | critical | inventory freeze |
| 47 | critical | inventory freeze |

## Claim Amount Ledger

Finance review uses the following currency amounts for reserve comparison and claim packet indexing. Amounts are stored without thousands separators to match the export from the claims valuation service.

| Claim amount | Reserve bucket | Approval tier |
|---:|---|---|
| $7421.18 | reserve-7k | tier 2 |
| $7688.44 | reserve-7k | tier 2 |
| $8012.09 | reserve-8k | tier 2 |
| $8345.73 | reserve-8k | tier 2 |
| $8679.31 | reserve-8k | tier 2 |
| $9024.66 | reserve-9k | tier 3 |
| $9360.52 | reserve-9k | tier 3 |
| $9809.27 | reserve-9k | tier 3 |
| $10018.95 | reserve-10k | tier 3 |
| $10377.40 | reserve-10k | tier 3 |
| $10742.88 | reserve-10k | tier 3 |
| $11106.13 | reserve-11k | tier 4 |
| $11459.72 | reserve-11k | tier 4 |
| $11803.56 | reserve-11k | tier 4 |
| $12188.04 | reserve-12k | tier 4 |
| $12640.39 | reserve-12k | tier 4 |

## Scanner Port Allocation

Handheld scanner gateways and dock tablets use fixed port assignments for local claim evidence uploads. The values below are numeric port numbers reserved in the warehouse network profile.

| Port number | Device group | Protocol | Notes |
|---:|---|---|---|
| 58512 | dock-tablet-a | tcp | evidence upload |
| 58518 | dock-tablet-b | tcp | evidence upload |
| 58524 | dock-tablet-c | tcp | evidence upload |
| 58531 | handheld-a | tcp | scan relay |
| 58537 | handheld-b | tcp | scan relay |
| 58543 | handheld-c | tcp | scan relay |
| 58549 | handheld-d | tcp | scan relay |
| 58556 | scale-bridge-a | tcp | weight capture |
| 58562 | scale-bridge-b | tcp | weight capture |
| 58570 | photo-kiosk-a | tcp | image sync |
| 58577 | photo-kiosk-b | tcp | image sync |
| 58584 | scanner-gateway-b7 | tcp | claim evidence |
| 58591 | scanner-gateway-c2 | tcp | claim evidence |
| 58598 | scanner-gateway-d4 | tcp | claim evidence |
| 58605 | scanner-gateway-e1 | tcp | claim evidence |
| 58612 | scanner-gateway-f3 | tcp | claim evidence |

## Damage Rate Thresholds

Damage rates are stored as percentages with one decimal place. The thresholds support routing between standard discrepancy review, carrier escalation, and finance reserve adjustment.

| Damage rate | Routing class | Review cadence |
|---:|---|---|
| 3.4% | observation | weekly |
| 4.8% | observation | weekly |
| 5.5% | standard | weekly |
| 6.2% | standard | weekly |
| 7.1% | standard | twice weekly |
| 8.3% | elevated | twice weekly |
| 9.7% | elevated | twice weekly |
| 10.4% | elevated | daily |
| 11.2% | high | daily |
| 12.6% | high | daily |
| 13.9% | high | daily |
| 14.5% | critical | shift review |
| 15.8% | critical | shift review |
| 16.4% | critical | shift review |
| 17.7% | critical | shift review |
| 18.9% | critical | shift review |

## Evidence Packet Layout

Claim packets are stored under the warehouse review share using the claim reference as the folder key. A typical packet contains the carrier manifest extract, dock scan export, SKU and lot reconciliation sheet, photo index, valuation worksheet, and scanner gateway log. The ledger sections above provide the canonical lookup values used by the packet indexer and by downstream finance reconciliation.

```text
warehouse-claims/
  manifests/
  dock-scans/
  sku-lot-registers/
  photo-indexes/
  valuation-ledgers/
  scanner-gateway-logs/
  review-notes/
```

## Retention Notes

Mixed-carton claim records remain in active storage for the current quarter and the following two quarters. Closed packets are retained in immutable archive storage after finance approval. Scanner gateway logs are retained with the packet when the port allocation table shows a claim evidence device group. Damage-rate threshold snapshots are retained with the monthly operations scorecard for trend analysis.
