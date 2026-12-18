# Warehouse Claim Review Ledger

Static reference for the warehouse claims review workspace used by receiving, inventory control, carrier recovery, and finance reconciliation. The ledger records claim identifiers, parcel tracking references, SKU and lot evidence, count variances, claim valuation, inspection dates, and observed damage-rate bands. Entries are maintained as pre-existing operational artifacts for audit lookup and cross-system matching.

## Claim Reference Register

Claim references use the `WHC-<CATEGORY>-NN` format. The category segment aligns with the primary exception reason assigned during receiving review. The numeric suffix is unique within the category for the active review cycle.

| Claim reference | Category | Review lane | Status |
|---|---:|---|---|
| WHC-DAMAGE-03 | Damage | inbound dock | archived |
| WHC-DAMAGE-04 | Damage | inbound dock | closed |
| WHC-DAMAGE-05 | Damage | returns cage | closed |
| WHC-DAMAGE-06 | Damage | inbound dock | finance hold |
| WHC-DAMAGE-07 | Damage | overflow bay | closed |
| WHC-DAMAGE-08 | Damage | inbound dock | carrier review |
| WHC-DAMAGE-09 | Damage | inbound dock | evidence review |
| WHC-DAMAGE-10 | Damage | returns cage | open |
| WHC-DAMAGE-11 | Damage | inbound dock | open |
| WHC-DAMAGE-12 | Damage | overflow bay | pending photos |
| WHC-DAMAGE-13 | Damage | inbound dock | closed |
| WHC-DAMAGE-14 | Damage | inbound dock | finance review |
| WHC-DAMAGE-15 | Damage | returns cage | open |
| WHC-DAMAGE-16 | Damage | inbound dock | carrier review |
| WHC-DAMAGE-17 | Damage | overflow bay | open |
| WHC-DAMAGE-18 | Damage | inbound dock | archived |

## Parcel Tracking Crosswalk

Tracking identifiers are stored as four hyphen-separated numeric groups. The crosswalk is used to reconcile carrier scans, dock intake photos, and claim packets.

| Tracking ID | Carrier feed | Intake door | Evidence packet |
|---|---|---:|---|
| 9274-8901-2240-1179 | parcel-east | 12 | packet-A17 |
| 9274-8901-2240-1180 | parcel-east | 12 | packet-A18 |
| 9274-8901-2240-1181 | parcel-east | 14 | packet-A19 |
| 9274-8901-2240-1182 | parcel-east | 14 | packet-A20 |
| 9274-8901-2240-1183 | parcel-east | 15 | packet-A21 |
| 9274-8901-2240-1184 | parcel-east | 15 | packet-A22 |
| 9274-8901-2240-1185 | parcel-east | 16 | packet-A23 |
| 9274-8901-2240-1186 | parcel-east | 16 | packet-A24 |
| 9274-8901-2240-1187 | parcel-east | 17 | packet-A25 |
| 9274-8901-2240-1188 | parcel-east | 17 | packet-A26 |
| 9274-8901-2240-1189 | parcel-east | 18 | packet-A27 |
| 9274-8901-2240-1190 | parcel-east | 18 | packet-A28 |
| 9274-8901-2240-1191 | parcel-east | 19 | packet-A29 |
| 9274-8901-2240-1192 | parcel-east | 19 | packet-A30 |
| 9274-8901-2240-1193 | parcel-east | 20 | packet-A31 |
| 9274-8901-2240-1194 | parcel-east | 20 | packet-A32 |

## SKU Evidence Index

Product codes follow the `SKU-<family><variant>-NNNN` convention. The family and variant segments are assigned by merchandising and mirrored in the warehouse management system.

| SKU | Product family | Pack profile | Review note |
|---|---|---|---|
| SKU-PB2-1181 | PB2 | case pack | carton scuff |
| SKU-PB2-1182 | PB2 | case pack | label crease |
| SKU-PB2-1183 | PB2 | inner pack | corner crush |
| SKU-PB2-1184 | PB2 | case pack | seal split |
| SKU-PB2-1185 | PB2 | case pack | wet mark |
| SKU-PB2-1186 | PB2 | inner pack | dented sleeve |
| SKU-PB2-1187 | PB2 | case pack | torn wrap |
| SKU-PB2-1188 | PB2 | case pack | pallet rub |
| SKU-PB2-1189 | PB2 | inner pack | crushed edge |
| SKU-PB2-1190 | PB2 | case pack | loose insert |
| SKU-PB2-1191 | PB2 | case pack | puncture mark |
| SKU-PB2-1192 | PB2 | inner pack | missing divider |
| SKU-PB2-1193 | PB2 | case pack | warped tray |
| SKU-PB2-1194 | PB2 | case pack | torn label |
| SKU-PB2-1195 | PB2 | inner pack | cracked shell |
| SKU-PB2-1196 | PB2 | case pack | compression mark |

## Lot Number Register

Lot numbers use the `LOT-<plant><line>-NNNN` format. Lot evidence is retained with receiving photos, pallet tags, and cycle-count adjustments.

| Lot number | Plant line | Pallet group | Hold code |
|---|---|---|---|
| LOT-RP7-1239 | RP7 | PG-41 | none |
| LOT-RP7-1240 | RP7 | PG-41 | none |
| LOT-RP7-1241 | RP7 | PG-42 | inspect |
| LOT-RP7-1242 | RP7 | PG-42 | none |
| LOT-RP7-1243 | RP7 | PG-43 | inspect |
| LOT-RP7-1244 | RP7 | PG-43 | none |
| LOT-RP7-1245 | RP7 | PG-44 | quarantine |
| LOT-RP7-1246 | RP7 | PG-44 | inspect |
| LOT-RP7-1247 | RP7 | PG-45 | inspect |
| LOT-RP7-1248 | RP7 | PG-45 | none |
| LOT-RP7-1249 | RP7 | PG-46 | none |
| LOT-RP7-1250 | RP7 | PG-46 | inspect |
| LOT-RP7-1251 | RP7 | PG-47 | none |
| LOT-RP7-1252 | RP7 | PG-47 | quarantine |
| LOT-RP7-1253 | RP7 | PG-48 | inspect |
| LOT-RP7-1254 | RP7 | PG-48 | none |

## Count Variance Scale

Missing-count values are recorded as plain integers in the claim worksheet. The same scale is used for shortage, concealed damage, and unit-level reconciliation.

| Missing count | Variance band | Inventory action | Finance treatment |
|---:|---|---|---|
| 0 | none | no adjustment | no reserve |
| 1 | minor | cycle note | low reserve |
| 2 | minor | cycle note | low reserve |
| 3 | moderate | bin recount | standard reserve |
| 4 | moderate | bin recount | standard reserve |
| 5 | moderate | bin recount | standard reserve |
| 6 | elevated | supervisor review | standard reserve |
| 7 | elevated | supervisor review | high reserve |
| 8 | elevated | supervisor review | high reserve |
| 9 | high | inventory hold | high reserve |
| 10 | high | inventory hold | high reserve |
| 11 | high | inventory hold | exception reserve |
| 12 | severe | quarantine review | exception reserve |
| 13 | severe | quarantine review | exception reserve |
| 14 | severe | quarantine review | exception reserve |
| 15 | severe | quarantine review | exception reserve |

## Claim Amount Bands

Claim amounts are stored as currency strings with two decimal places. Finance uses these values for reserve estimates, carrier recovery, and month-end accrual support.

| Claim amount | Reserve tier | Recovery queue | Notes |
|---:|---|---|---|
| $3194.41 | tier 3 | carrier-east | prior estimate |
| $3195.16 | tier 3 | carrier-east | prior estimate |
| $3195.91 | tier 3 | carrier-east | prior estimate |
| $3196.66 | tier 3 | carrier-east | prior estimate |
| $3197.41 | tier 3 | carrier-east | prior estimate |
| $3198.16 | tier 3 | carrier-east | prior estimate |
| $3198.91 | tier 3 | carrier-east | prior estimate |
| $3199.66 | tier 3 | carrier-east | prior estimate |
| $3200.41 | tier 3 | carrier-east | current band |
| $3201.16 | tier 3 | carrier-east | current band |
| $3201.91 | tier 3 | carrier-east | current band |
| $3202.66 | tier 3 | carrier-east | current band |
| $3203.41 | tier 3 | carrier-east | current band |
| $3204.16 | tier 3 | carrier-east | current band |
| $3204.91 | tier 3 | carrier-east | current band |
| $3205.66 | tier 3 | carrier-east | current band |

## Inspection Calendar

Inspection dates are written in long-form month-day-year format. The calendar below reflects the receiving quality review window for the July 2026 claim cycle.

| Inspection date | Shift | Inspector pool | Dock zone |
|---|---|---|---|
| July 3, 2026 | day | QA-A | north |
| July 4, 2026 | day | QA-A | north |
| July 5, 2026 | swing | QA-B | north |
| July 6, 2026 | swing | QA-B | east |
| July 7, 2026 | day | QA-C | east |
| July 8, 2026 | day | QA-C | east |
| July 9, 2026 | swing | QA-A | south |
| July 10, 2026 | swing | QA-A | south |
| July 11, 2026 | day | QA-B | south |
| July 12, 2026 | day | QA-B | west |
| July 13, 2026 | swing | QA-C | west |
| July 14, 2026 | swing | QA-C | west |
| July 15, 2026 | day | QA-A | north |
| July 16, 2026 | day | QA-A | north |
| July 17, 2026 | swing | QA-B | east |
| July 18, 2026 | swing | QA-B | east |

## Damage Rate Reference

Damage rates are recorded as percentages with one decimal place. The rate is calculated from damaged units divided by inspected units for the claim evidence set.

| Damage rate | Severity band | Review disposition | Sampling note |
|---:|---|---|---|
| 8.4% | elevated | carrier review | expanded sample |
| 8.5% | elevated | carrier review | expanded sample |
| 8.6% | elevated | carrier review | expanded sample |
| 8.7% | elevated | carrier review | expanded sample |
| 8.8% | elevated | carrier review | expanded sample |
| 8.9% | elevated | carrier review | expanded sample |
| 9.0% | high | finance review | full sample |
| 9.1% | high | finance review | full sample |
| 9.2% | high | finance review | full sample |
| 9.3% | high | finance review | full sample |
| 9.4% | high | finance review | full sample |
| 9.5% | high | finance review | full sample |
| 9.6% | high | finance review | full sample |
| 9.7% | high | finance review | full sample |
| 9.8% | high | finance review | full sample |
| 9.9% | high | finance review | full sample |

## Review Packet Layout

Claim packets are stored by cycle and include intake photos, carrier scan exports, inventory variance worksheets, and finance reserve snapshots. The ledger values above are copied into the packet manifest without transformation.

```text
warehouse-claims/
  2026-07-cycle/
    claim-register.csv
    tracking-crosswalk.csv
    sku-evidence-index.csv
    lot-number-register.csv
    count-variance-scale.csv
    claim-amount-bands.csv
    inspection-calendar.csv
    damage-rate-reference.csv
    packet-manifest.yml
```

## Field Handling Notes

- Claim references remain immutable after carrier submission.
- Tracking identifiers are compared as strings to preserve leading groups and separators.
- SKU and lot values are matched independently because a single SKU can appear across multiple lots.
- Missing-count values are not padded and are exported as plain numeric text.
- Currency values retain the dollar sign and two decimal places in finance extracts.
- Inspection dates are stored in display format for reviewer readability.
- Damage rates retain one decimal place for consistency with the quality dashboard.
