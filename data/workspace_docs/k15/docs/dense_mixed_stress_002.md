# Support Ops Order Reference Pack

Static reference for the support operations workspace used by order support, returns intake, warehouse scanning, and refund reconciliation. This document is maintained as a local artifact in the support repository and mirrors identifiers commonly present in case notes, shipment traces, RMA queues, SKU lookups, device logs, and finance adjustment exports.

## Scope

The workspace is organized around multi-order support notes where a single customer contact may reference an order, a return authorization, a carrier tracking number, one or more product identifiers, a quantity, a refund amount, and a scanner or station address. The tables below provide representative identifiers used in fixtures, QA review, and static lookup examples.

## Order ID Fixture Set

Order identifiers use the `ORD-###-##X` pattern. These values appear in support-note fixtures, order timeline snapshots, and escalation examples.

| Order ID | Queue | Region | Fixture status |
|---|---|---|---|
| ORD-118-20A | standard | west | archived |
| ORD-204-91C | priority | central | active |
| ORD-317-08F | standard | east | archived |
| ORD-426-73D | fraud-review | west | active |
| ORD-539-62H | standard | north | active |
| ORD-641-15K | priority | east | archived |
| ORD-752-39M | standard | central | active |
| ORD-893-44B | priority | west | active |
| ORD-904-27P | standard | south | archived |
| ORD-116-58Q | returns-linked | east | active |
| ORD-227-84R | standard | west | archived |
| ORD-338-06T | priority | central | active |
| ORD-449-71V | standard | north | archived |
| ORD-560-33W | returns-linked | south | active |
| ORD-671-95X | standard | east | archived |
| ORD-782-12Z | priority | west | active |

## Return Authorization Fixture Set

Return merchandise authorization identifiers use the `RMA-CC-####` pattern, where the middle segment is a regional or country routing code. These are used in returns intake examples and refund matching tests.

| Return ID | Intake lane | Disposition | Notes bucket |
|---|---|---|---|
| RMA-CA-1042 | counter | inspect | ceramic |
| RMA-NY-2187 | mail-in | restock | apparel |
| RMA-TX-3305 | counter | inspect | electronics |
| RMA-WA-4491 | mail-in | recycle | packaging |
| RMA-CA-5528 | counter | restock | drinkware |
| RMA-FL-6634 | mail-in | inspect | seasonal |
| RMA-CA-7710 | counter | refund-review | drinkware |
| RMA-OR-8846 | mail-in | restock | accessories |
| RMA-NV-9903 | counter | inspect | home |
| RMA-AZ-1209 | mail-in | recycle | clearance |
| RMA-CA-2366 | counter | restock | ceramic |
| RMA-IL-3478 | mail-in | inspect | kitchen |
| RMA-GA-4580 | counter | refund-review | apparel |
| RMA-MA-5692 | mail-in | restock | office |
| RMA-CO-6804 | counter | inspect | outdoor |
| RMA-CA-7916 | mail-in | recycle | drinkware |

## Carrier Tracking Fixture Set

Tracking identifiers in this workspace follow a UPS-like `1Z` format and are stored as opaque strings. They are not normalized or split during parsing.

| Tracking ID | Carrier profile | Last scan type | Fixture group |
|---|---|---|---|
| 1Z9Y8X030394227104 | ups-ground | origin | alpha |
| 1Z9Y8X030394227215 | ups-ground | hub | alpha |
| 1Z9Y8X030394227326 | ups-ground | destination | beta |
| 1Z9Y8X030394227437 | ups-ground | exception | beta |
| 1Z9Y8X030394227548 | ups-ground | delivered | gamma |
| 1Z9Y8X030394227659 | ups-ground | origin | gamma |
| 1Z9Y8X030394227760 | ups-ground | hub | delta |
| 1Z9Y8X030394227871 | ups-ground | destination | delta |
| 1Z9Y8X030394227931 | ups-ground | exception | epsilon |
| 1Z9Y8X030394228042 | ups-ground | delivered | epsilon |
| 1Z9Y8X030394228153 | ups-ground | origin | zeta |
| 1Z9Y8X030394228264 | ups-ground | hub | zeta |
| 1Z9Y8X030394228375 | ups-ground | destination | eta |
| 1Z9Y8X030394228486 | ups-ground | exception | eta |
| 1Z9Y8X030394228597 | ups-ground | delivered | theta |
| 1Z9Y8X030394228608 | ups-ground | origin | theta |

## SKU Fixture Set

Product codes use the `SKU-CAT-###` convention. The category segment is a short merchandising code and the numeric segment is assigned by catalog operations.

| SKU | Category | Catalog family | Handling class |
|---|---|---|---|
| SKU-MUG-118 | mug | ceramic basics | fragile |
| SKU-MUG-207 | mug | travel lids | standard |
| SKU-TEE-319 | tee | cotton core | standard |
| SKU-MUG-482 | mug | ceramic seasonal | fragile |
| SKU-BAG-540 | bag | canvas carry | standard |
| SKU-MUG-615 | mug | stoneware matte | fragile |
| SKU-CAP-726 | cap | embroidered | standard |
| SKU-MUG-837 | mug | insulated steel | standard |
| SKU-PIN-948 | pin | enamel | small |
| SKU-MUG-159 | mug | promotional | fragile |
| SKU-NBK-260 | notebook | paper goods | standard |
| SKU-MUG-371 | mug | oversized | fragile |
| SKU-SOX-493 | socks | knit basics | standard |
| SKU-MUG-584 | mug | color-change | fragile |
| SKU-KEY-695 | keychain | metal goods | small |
| SKU-MUG-806 | mug | gift boxed | fragile |

## Serial Number Fixture Set

Serial numbers use the `SN-XXX-###` pattern for serialized product or device references. The middle segment may contain repeated letters and digits from vendor batches.

| Serial Number | Batch | Source | Warranty flag |
|---|---|---|---|
| SN-2AA-104 | B24-A | vendor | yes |
| SN-4BC-215 | B24-B | vendor | no |
| SN-7DD-326 | B24-C | warehouse | yes |
| SN-9NN-377 | B24-D | warehouse | yes |
| SN-1EF-438 | B24-E | vendor | no |
| SN-3GH-549 | B24-F | warehouse | yes |
| SN-5JK-650 | B24-G | vendor | no |
| SN-8LM-761 | B24-H | warehouse | yes |
| SN-6PQ-872 | B24-I | vendor | no |
| SN-0RS-983 | B24-J | warehouse | yes |
| SN-2TU-194 | B24-K | vendor | no |
| SN-4VW-305 | B24-L | warehouse | yes |
| SN-7XY-416 | B24-M | vendor | no |
| SN-9ZA-527 | B24-N | warehouse | yes |
| SN-1NB-638 | B24-O | vendor | no |
| SN-3NC-749 | B24-P | warehouse | yes |

## Quantity Fixture Set

Plain numeric quantities are stored without separators in support-note extraction fixtures. These values are used for bulk order, inventory adjustment, and reconciliation examples.

| Quantity | Context | Unit type | Review band |
|---:|---|---|---|
| 118 | carton count | units | low |
| 207 | pick batch | units | medium |
| 319 | inventory delta | units | medium |
| 324 | support note | units | medium |
| 436 | receiving count | units | high |
| 548 | cycle count | units | high |
| 659 | allocation hold | units | high |
| 760 | transfer batch | units | high |
| 871 | replenishment | units | high |
| 982 | exception pool | units | high |
| 143 | carton count | units | low |
| 254 | pick batch | units | medium |
| 365 | inventory delta | units | medium |
| 476 | receiving count | units | high |
| 587 | cycle count | units | high |
| 698 | allocation hold | units | high |

## Refund Amount Fixture Set

Currency amounts are represented with a leading dollar sign and two decimal places. These examples are used in refund reconciliation, adjustment exports, and support-note parsing tests.

| Refund Amount | Ledger bucket | Reason code | Export group |
|---:|---|---|---|
| $118.04 | customer refund | damaged | A |
| $207.15 | customer refund | late delivery | A |
| $319.26 | adjustment | missing item | B |
| $395.33 | customer refund | return approved | B |
| $426.37 | adjustment | price match | C |
| $548.48 | customer refund | duplicate charge | C |
| $659.59 | adjustment | tax correction | D |
| $760.60 | customer refund | carrier loss | D |
| $871.71 | adjustment | goodwill | E |
| $982.82 | customer refund | warranty | E |
| $143.93 | adjustment | coupon error | F |
| $254.14 | customer refund | damaged | F |
| $365.25 | adjustment | missing item | G |
| $476.36 | customer refund | return approved | G |
| $587.47 | adjustment | price match | H |
| $698.58 | customer refund | duplicate charge | H |

## Scanner IP Fixture Set

Scanner addresses are private IPv4 addresses assigned to warehouse handhelds, dock stations, and returns counters. The `10.38.58.0/24` range is reserved for the returns floor in the static network map.

| Scanner IP | Device label | Zone | Log stream |
|---|---|---|---|
| 10.38.58.61 | scan-rtn-01 | returns | handheld |
| 10.38.58.62 | scan-rtn-02 | returns | handheld |
| 10.38.58.63 | scan-rtn-03 | returns | handheld |
| 10.38.58.64 | scan-rtn-04 | returns | handheld |
| 10.38.58.65 | scan-rtn-05 | returns | handheld |
| 10.38.58.66 | scan-rtn-06 | returns | handheld |
| 10.38.58.67 | scan-rtn-07 | returns | handheld |
| 10.38.58.68 | scan-rtn-08 | returns | handheld |
| 10.38.58.69 | scan-rtn-09 | returns | handheld |
| 10.38.58.70 | scan-rtn-10 | returns | dock |
| 10.38.58.71 | scan-rtn-11 | returns | dock |
| 10.38.58.72 | scan-rtn-12 | returns | dock |
| 10.38.58.73 | scan-rtn-13 | returns | dock |
| 10.38.58.74 | scan-rtn-14 | returns | dock |
| 10.38.58.75 | scan-rtn-15 | returns | dock |
| 10.38.58.78 | scan-rtn-18 | returns | counter |

## Static Note Schema

Support-note fixtures in this repository are represented as flat records. Identifiers remain strings unless the field is explicitly numeric.

```yaml
support_note_fixture:
  order_id: string
  return_id: string
  tracking_id: string
  sku: string
  serial_number: string
  quantity: integer
  refund_amount: currency_string
  scanner_ip: ipv4_string
```

## Repository Layout

```text
support-ops-reference/
  README.md
  fixtures/
    orders.csv
    returns.csv
    tracking.csv
    products.csv
    serials.csv
    quantities.csv
    refunds.csv
    scanners.csv
  schemas/
    support_note_fixture.yaml
    extraction_contract.json
  exports/
    refund_reconciliation_sample.csv
    warehouse_scan_sample.csv
```

## Data Handling Notes

Identifiers in these fixtures are intentionally similar to production formats but are maintained as static reference values. Order IDs, return IDs, tracking IDs, SKUs, serial numbers, currency strings, and IP addresses are treated as exact-match tokens by downstream extraction tests. Plain quantities are parsed as integers only after token capture, while refund amounts retain the currency symbol in raw transcript-aligned fields.
