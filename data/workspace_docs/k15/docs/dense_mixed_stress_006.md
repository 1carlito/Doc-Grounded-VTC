# HarborClaim Warehouse Review Pack

Static reference for the Seattle inbound exception desk, used by inventory control, carrier recovery, and finance review. This document is maintained in the `ops/warehouse-claims` workspace and mirrors the values exported from the claim ledger, parcel trace feed, SKU master, lot registry, scanner configuration, and valuation worksheet.

## Claim ledger snapshot

The following warehouse claim identifiers are active in the Seattle review queue for the current reconciliation batch. Identifiers use the `WHC-SEA-####` format and are grouped here without priority markings.

| Claim ID | Queue | Facility | Status |
|---|---|---|---|
| WHC-SEA-1172 | inbound-shortage | SEA-03 | evidence-open |
| WHC-SEA-1173 | inbound-shortage | SEA-03 | evidence-open |
| WHC-SEA-1174 | carton-damage | SEA-02 | valuation-pending |
| WHC-SEA-1175 | pallet-mismatch | SEA-01 | carrier-review |
| WHC-SEA-1176 | inbound-shortage | SEA-03 | finance-hold |
| WHC-SEA-1177 | carton-damage | SEA-02 | evidence-open |
| WHC-SEA-1178 | seal-exception | SEA-04 | carrier-review |
| WHC-SEA-1179 | inbound-shortage | SEA-03 | valuation-pending |
| WHC-SEA-1180 | inbound-shortage | SEA-03 | evidence-open |
| WHC-SEA-1181 | pallet-mismatch | SEA-01 | evidence-open |
| WHC-SEA-1182 | carton-damage | SEA-02 | finance-hold |
| WHC-SEA-1183 | seal-exception | SEA-04 | carrier-review |
| WHC-SEA-1184 | inbound-shortage | SEA-03 | valuation-pending |
| WHC-SEA-1185 | pallet-mismatch | SEA-01 | evidence-open |
| WHC-SEA-1186 | carton-damage | SEA-02 | evidence-open |
| WHC-SEA-1187 | inbound-shortage | SEA-03 | carrier-review |

## Parcel trace references

Tracking references below are normalized from the carrier manifest import. Hyphenated display is retained for audit readability and must match the claim attachment index.

| Tracking ID | Carrier lane | Manifest date | Scan state |
|---|---|---|---|
| 9400-1000-0000-8842-1099 | PDX-SEA | 2024-05-18 | dock-received |
| 9400-1000-0000-8842-1100 | PDX-SEA | 2024-05-18 | dock-received |
| 9400-1000-0000-8842-1101 | PDX-SEA | 2024-05-18 | exception |
| 9400-1000-0000-8842-1102 | PDX-SEA | 2024-05-18 | dock-received |
| 9400-1000-0000-8842-1103 | PDX-SEA | 2024-05-18 | exception |
| 9400-1000-0000-8842-1104 | PDX-SEA | 2024-05-18 | dock-received |
| 9400-1000-0000-8842-1105 | PDX-SEA | 2024-05-18 | dock-received |
| 9400-1000-0000-8842-1106 | PDX-SEA | 2024-05-18 | exception |
| 9400-1000-0000-8842-1107 | PDX-SEA | 2024-05-18 | exception |
| 9400-1000-0000-8842-1108 | PDX-SEA | 2024-05-18 | dock-received |
| 9400-1000-0000-8842-1109 | PDX-SEA | 2024-05-18 | dock-received |
| 9400-1000-0000-8842-1110 | PDX-SEA | 2024-05-18 | exception |
| 9400-1000-0000-8842-1111 | PDX-SEA | 2024-05-18 | dock-received |
| 9400-1000-0000-8842-1112 | PDX-SEA | 2024-05-18 | dock-received |
| 9400-1000-0000-8842-1113 | PDX-SEA | 2024-05-18 | exception |
| 9400-1000-0000-8842-1114 | PDX-SEA | 2024-05-18 | dock-received |

## SKU master extract

Product codes in this extract are the warehouse-facing SKU aliases used by receiving, not the retail catalog numbers. The `RVR` family covers riverstone outdoor fixtures and related replacement kits.

| SKU | Description | Unit pack | Storage zone |
|---|---|---:|---|
| SKU-RVR-486 | Riverstone lantern base kit | 2 | B-14 |
| SKU-RVR-487 | Riverstone lantern glass sleeve | 6 | B-14 |
| SKU-RVR-488 | Riverstone patio stake set | 4 | B-15 |
| SKU-RVR-489 | Riverstone solar cap assembly | 8 | B-15 |
| SKU-RVR-490 | Riverstone bracket hardware | 12 | B-16 |
| SKU-RVR-491 | Riverstone low-voltage lead | 10 | B-16 |
| SKU-RVR-492 | Riverstone diffuser panel | 6 | B-14 |
| SKU-RVR-493 | Riverstone fixture housing | 3 | B-14 |
| SKU-RVR-494 | Riverstone gasket service kit | 20 | B-17 |
| SKU-RVR-495 | Riverstone mounting collar | 8 | B-17 |
| SKU-RVR-496 | Riverstone replacement lens | 6 | B-14 |
| SKU-RVR-497 | Riverstone transformer cover | 5 | B-18 |
| SKU-RVR-498 | Riverstone cable splice pack | 15 | B-18 |
| SKU-RVR-499 | Riverstone anchor plate | 10 | B-16 |
| SKU-RVR-500 | Riverstone weather seal | 25 | B-17 |
| SKU-RVR-501 | Riverstone carton insert set | 30 | B-19 |

## Lot registry extract

Lot numbers are assigned by production wave and inbound appointment. The `24A` segment indicates the first 2024 allocation cycle for this vendor family.

| Lot number | Vendor batch | Received dock | QA disposition |
|---|---|---|---|
| LOT-24A-544 | RV-SEA-051 | Dock 7 | released |
| LOT-24A-545 | RV-SEA-051 | Dock 7 | released |
| LOT-24A-546 | RV-SEA-052 | Dock 8 | released |
| LOT-24A-547 | RV-SEA-052 | Dock 8 | hold-sample |
| LOT-24A-548 | RV-SEA-053 | Dock 7 | released |
| LOT-24A-549 | RV-SEA-053 | Dock 7 | released |
| LOT-24A-550 | RV-SEA-054 | Dock 9 | hold-sample |
| LOT-24A-551 | RV-SEA-054 | Dock 9 | released |
| LOT-24A-552 | RV-SEA-055 | Dock 8 | released |
| LOT-24A-553 | RV-SEA-055 | Dock 8 | released |
| LOT-24A-554 | RV-SEA-056 | Dock 7 | hold-sample |
| LOT-24A-555 | RV-SEA-056 | Dock 7 | released |
| LOT-24A-556 | RV-SEA-057 | Dock 9 | released |
| LOT-24A-557 | RV-SEA-057 | Dock 9 | released |
| LOT-24A-558 | RV-SEA-058 | Dock 8 | hold-sample |
| LOT-24A-559 | RV-SEA-058 | Dock 8 | released |

## Count variance worksheet

The count variance column records missing units after blind recount and supervisor confirmation. Values are plain integers because the worksheet is imported into the finance claim calculator.

| Recount line | Missing units | Recount method | Reviewer |
|---|---:|---|---|
| CV-SEA-01 | 2 | blind-carton | A. Nordin |
| CV-SEA-02 | 4 | blind-carton | A. Nordin |
| CV-SEA-03 | 6 | pallet-layer | M. Ibarra |
| CV-SEA-04 | 8 | pallet-layer | M. Ibarra |
| CV-SEA-05 | 9 | blind-carton | J. Kwan |
| CV-SEA-06 | 11 | pallet-layer | J. Kwan |
| CV-SEA-07 | 13 | dock-sweep | R. Patel |
| CV-SEA-08 | 15 | dock-sweep | R. Patel |
| CV-SEA-09 | 17 | blind-carton | A. Nordin |
| CV-SEA-10 | 19 | pallet-layer | M. Ibarra |
| CV-SEA-11 | 21 | dock-sweep | J. Kwan |
| CV-SEA-12 | 23 | blind-carton | R. Patel |
| CV-SEA-13 | 25 | pallet-layer | A. Nordin |
| CV-SEA-14 | 27 | dock-sweep | M. Ibarra |
| CV-SEA-15 | 29 | blind-carton | J. Kwan |
| CV-SEA-16 | 31 | pallet-layer | R. Patel |

## Claim valuation worksheet

Currency amounts are stored as fixed two-decimal strings in the claim export. The values below include product cost, inbound freight allocation, and handling adjustment where applicable.

| Valuation line | Claim amount | Basis | Finance state |
|---|---:|---|---|
| VAL-SEA-01 | $18420.10 | cost-plus-freight | draft |
| VAL-SEA-02 | $19105.35 | cost-plus-freight | draft |
| VAL-SEA-03 | $19880.00 | cost-plus-freight | reviewed |
| VAL-SEA-04 | $20415.75 | cost-plus-freight | reviewed |
| VAL-SEA-05 | $20990.50 | cost-plus-freight | draft |
| VAL-SEA-06 | $21305.90 | cost-plus-freight | reviewed |
| VAL-SEA-07 | $21640.20 | cost-plus-freight | draft |
| VAL-SEA-08 | $21975.45 | cost-plus-freight | reviewed |
| VAL-SEA-09 | $22410.80 | cost-plus-freight | draft |
| VAL-SEA-10 | $22995.15 | cost-plus-freight | reviewed |
| VAL-SEA-11 | $23360.60 | cost-plus-freight | draft |
| VAL-SEA-12 | $23825.25 | cost-plus-freight | reviewed |
| VAL-SEA-13 | $24190.70 | cost-plus-freight | draft |
| VAL-SEA-14 | $24755.05 | cost-plus-freight | reviewed |
| VAL-SEA-15 | $25220.40 | cost-plus-freight | draft |
| VAL-SEA-16 | $25885.95 | cost-plus-freight | reviewed |

## Scanner service ports

Receiving scanners publish local event streams to the warehouse edge collector. Port assignments are reserved per dock cluster and are listed in the same format used by the scanner daemon configuration.

```ini
scanner.port.5509=Dock-1-handheld-A
scanner.port.5510=Dock-1-handheld-B
scanner.port.5511=Dock-2-handheld-A
scanner.port.5512=Dock-2-handheld-B
scanner.port.5513=Dock-3-handheld-A
scanner.port.5514=Dock-3-handheld-B
scanner.port.5515=Dock-4-handheld-A
scanner.port.5516=Dock-4-handheld-B
scanner.port.5517=Dock-5-handheld-A
scanner.port.5518=Dock-5-handheld-B
scanner.port.5519=Dock-6-handheld-A
scanner.port.5520=Dock-6-handheld-B
scanner.port.5521=Dock-7-handheld-A
scanner.port.5522=Dock-7-handheld-B
scanner.port.5523=Dock-8-handheld-A
scanner.port.5524=Dock-8-handheld-B
```

## Damage rate summary

Damage rates are calculated from inspected units divided by received units for the claim review cohort. Percentages are rounded to one decimal place in the dashboard export.

| Inspection cohort | Damage rate | Sample size | Notes |
|---|---:|---:|---|
| DR-SEA-01 | 1.6% | 250 | sleeve scuffs |
| DR-SEA-02 | 2.1% | 240 | corner crush |
| DR-SEA-03 | 2.7% | 260 | sleeve scuffs |
| DR-SEA-04 | 3.2% | 255 | carton puncture |
| DR-SEA-05 | 3.9% | 245 | corner crush |
| DR-SEA-06 | 4.3% | 250 | sleeve scuffs |
| DR-SEA-07 | 4.8% | 250 | carton puncture |
| DR-SEA-08 | 5.2% | 240 | corner crush |
| DR-SEA-09 | 5.7% | 260 | sleeve scuffs |
| DR-SEA-10 | 6.1% | 255 | carton puncture |
| DR-SEA-11 | 6.6% | 245 | corner crush |
| DR-SEA-12 | 7.0% | 250 | sleeve scuffs |
| DR-SEA-13 | 7.5% | 240 | carton puncture |
| DR-SEA-14 | 8.1% | 260 | corner crush |
| DR-SEA-15 | 8.6% | 255 | sleeve scuffs |
| DR-SEA-16 | 9.0% | 245 | carton puncture |

## Repository layout

```text
ops/warehouse-claims/
  README.md
  claims/sea-ledger.csv
  claims/sea-attachments.ndjson
  carrier/parcel-trace.csv
  inventory/sku-master-rvr.csv
  inventory/lot-registry-24a.csv
  finance/valuation-lines.csv
  scanners/edge-ports.ini
  quality/damage-rate-summary.csv
```

## Data handling notes

All tables in this reference are static extracts for reconciliation and audit comparison. Claim identifiers, tracking identifiers, SKU aliases, lot numbers, count variances, valuation amounts, scanner ports, and damage percentages are retained in their source display formats to avoid ambiguity across warehouse, carrier, and finance systems.
