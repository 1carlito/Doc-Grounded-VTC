# Support Ops Mixed Order Reference

Static reference for the customer support workspace used by order operations, warehouse returns, carrier tracing, and device intake. Identifiers below are retained for lookup consistency across CRM notes, WMS exports, payment adjustments, and scanner telemetry.

## Order ID Cross-Reference

Order IDs in this queue use the `WEB-CL-####` format for web checkout cases routed through the client loyalty support lane.

| Order ID | Queue | Region | Status |
|---|---|---|---|
| WEB-CL-7702 | loyalty-web | west | open |
| WEB-CL-7703 | loyalty-web | west | pending |
| WEB-CL-7704 | loyalty-web | central | open |
| WEB-CL-7705 | loyalty-web | east | closed |
| WEB-CL-7706 | loyalty-web | west | pending |
| WEB-CL-7707 | loyalty-web | central | open |
| WEB-CL-7708 | loyalty-web | east | review |
| WEB-CL-7709 | loyalty-web | west | closed |
| WEB-CL-7710 | loyalty-web | west | open |
| WEB-CL-7711 | loyalty-web | central | pending |
| WEB-CL-7712 | loyalty-web | east | open |
| WEB-CL-7713 | loyalty-web | west | review |
| WEB-CL-7714 | loyalty-web | central | closed |
| WEB-CL-7715 | loyalty-web | east | pending |
| WEB-CL-7716 | loyalty-web | west | open |
| WEB-CL-7717 | loyalty-web | central | review |

## Return Authorization Register

Return authorizations from warehouse 2 use the `RMA-WH2-###` pattern. The register is mirrored nightly from the returns desk spreadsheet into the support search index.

| Return ID | Dock | Disposition | Linked Lane |
|---|---:|---|---|
| RMA-WH2-433 | 2A | inspect | apparel |
| RMA-WH2-434 | 2B | restock | accessories |
| RMA-WH2-435 | 2C | inspect | electronics |
| RMA-WH2-436 | 2A | quarantine | electronics |
| RMA-WH2-437 | 2B | restock | apparel |
| RMA-WH2-438 | 2C | inspect | accessories |
| RMA-WH2-439 | 2A | vendor-review | electronics |
| RMA-WH2-440 | 2B | restock | apparel |
| RMA-WH2-441 | 2C | inspect | electronics |
| RMA-WH2-442 | 2A | quarantine | accessories |
| RMA-WH2-443 | 2B | restock | apparel |
| RMA-WH2-444 | 2C | inspect | electronics |
| RMA-WH2-445 | 2A | vendor-review | accessories |
| RMA-WH2-446 | 2B | restock | apparel |
| RMA-WH2-447 | 2C | inspect | electronics |
| RMA-WH2-448 | 2A | quarantine | electronics |

## Carrier Tracking Index

Carrier tracking IDs in the Seattle parcel lane use the `1Z-SEA-######` format. These values appear in shipment events, exception reports, and customer-facing delivery history.

| Tracking ID | Carrier Lane | Last Event | Exception Code |
|---|---|---|---|
| 1Z-SEA-440821 | SEA-ground | label-created | none |
| 1Z-SEA-440822 | SEA-ground | origin-scan | none |
| 1Z-SEA-440823 | SEA-air | departed | none |
| 1Z-SEA-440824 | SEA-ground | arrived | weather |
| 1Z-SEA-440825 | SEA-air | out-for-delivery | none |
| 1Z-SEA-440826 | SEA-ground | delivery-attempt | access |
| 1Z-SEA-440827 | SEA-ground | arrived | none |
| 1Z-SEA-440828 | SEA-air | departed | none |
| 1Z-SEA-440829 | SEA-ground | exception | address |
| 1Z-SEA-440830 | SEA-ground | origin-scan | none |
| 1Z-SEA-440831 | SEA-air | arrived | none |
| 1Z-SEA-440832 | SEA-ground | out-for-delivery | none |
| 1Z-SEA-440833 | SEA-ground | delivery-attempt | signature |
| 1Z-SEA-440834 | SEA-air | departed | none |
| 1Z-SEA-440835 | SEA-ground | arrived | weather |
| 1Z-SEA-440836 | SEA-ground | label-created | none |

## SKU Lookup Table

Support notes may include SKU values from the catalog export. The `SKU-JL5-####` family is assigned to the JL5 seasonal kit and replacement component group.

| SKU | Catalog Family | Description | Active |
|---|---|---|---|
| SKU-JL5-1007 | JL5 | compact kit insert | yes |
| SKU-JL5-1008 | JL5 | hinge cover pair | yes |
| SKU-JL5-1009 | JL5 | matte sleeve | yes |
| SKU-JL5-1010 | JL5 | cable organizer | yes |
| SKU-JL5-1011 | JL5 | travel pouch | yes |
| SKU-JL5-1012 | JL5 | replacement latch | yes |
| SKU-JL5-1013 | JL5 | foam spacer set | yes |
| SKU-JL5-1014 | JL5 | retail carton | yes |
| SKU-JL5-1015 | JL5 | service bundle | yes |
| SKU-JL5-1016 | JL5 | accessory tray | yes |
| SKU-JL5-1017 | JL5 | quick guide pack | yes |
| SKU-JL5-1018 | JL5 | warranty card pack | yes |
| SKU-JL5-1019 | JL5 | protective wrap | yes |
| SKU-JL5-1020 | JL5 | label sheet | yes |
| SKU-JL5-1021 | JL5 | divider panel | yes |
| SKU-JL5-1022 | JL5 | outer shipper | yes |

## Serial Number Intake List

Device and component serials in the LZ2 batch use the `SN-LZ2-####` convention. Intake records preserve the serial exactly as printed on the unit label.

| Serial Number | Batch | Intake Station | Condition |
|---|---|---|---|
| SN-LZ2-1065 | LZ2 | bench-1 | sealed |
| SN-LZ2-1066 | LZ2 | bench-2 | opened |
| SN-LZ2-1067 | LZ2 | bench-3 | sealed |
| SN-LZ2-1068 | LZ2 | bench-1 | scuffed |
| SN-LZ2-1069 | LZ2 | bench-2 | sealed |
| SN-LZ2-1070 | LZ2 | bench-3 | opened |
| SN-LZ2-1071 | LZ2 | bench-1 | sealed |
| SN-LZ2-1072 | LZ2 | bench-2 | scuffed |
| SN-LZ2-1073 | LZ2 | bench-3 | opened |
| SN-LZ2-1074 | LZ2 | bench-1 | sealed |
| SN-LZ2-1075 | LZ2 | bench-2 | sealed |
| SN-LZ2-1076 | LZ2 | bench-3 | opened |
| SN-LZ2-1077 | LZ2 | bench-1 | scuffed |
| SN-LZ2-1078 | LZ2 | bench-2 | sealed |
| SN-LZ2-1079 | LZ2 | bench-3 | opened |
| SN-LZ2-1080 | LZ2 | bench-1 | sealed |

## Quantity Buckets

The support dashboard stores item counts as plain numeric quantities. These values are used in bulk adjustment notes, carton reconciliation, and exception summaries.

| Quantity | Bucket | Typical Use |
|---:|---|---|
| 64 | bulk-small | carton reconciliation |
| 65 | bulk-small | carton reconciliation |
| 66 | bulk-small | carton reconciliation |
| 67 | bulk-small | carton reconciliation |
| 68 | bulk-small | carton reconciliation |
| 69 | bulk-small | carton reconciliation |
| 70 | bulk-medium | carton reconciliation |
| 71 | bulk-medium | carton reconciliation |
| 72 | bulk-medium | carton reconciliation |
| 73 | bulk-medium | carton reconciliation |
| 74 | bulk-medium | carton reconciliation |
| 75 | bulk-medium | carton reconciliation |
| 76 | bulk-medium | carton reconciliation |
| 77 | bulk-medium | carton reconciliation |
| 78 | bulk-medium | carton reconciliation |
| 79 | bulk-medium | carton reconciliation |

## Refund Amount Reference

Refund amounts are stored as currency strings in support exports. The values below are common adjustment totals from mixed-order cases after tax and promotional allocation.

| Refund Amount | Adjustment Type | Ledger Code |
|---:|---|---|
| $149.26 | partial-refund | RF-PART |
| $150.26 | partial-refund | RF-PART |
| $151.26 | partial-refund | RF-PART |
| $152.26 | partial-refund | RF-PART |
| $153.26 | partial-refund | RF-PART |
| $154.26 | partial-refund | RF-PART |
| $155.26 | partial-refund | RF-PART |
| $156.26 | partial-refund | RF-PART |
| $157.26 | partial-refund | RF-PART |
| $158.26 | partial-refund | RF-PART |
| $159.26 | partial-refund | RF-PART |
| $160.26 | partial-refund | RF-PART |
| $161.26 | partial-refund | RF-PART |
| $162.26 | partial-refund | RF-PART |
| $163.26 | partial-refund | RF-PART |
| $164.26 | partial-refund | RF-PART |

## Scanner Port Matrix

Warehouse scanner services expose HTTPS and telemetry listeners on fixed ports. The matrix is maintained for firewall rules, device enrollment, and local diagnostics.

| Port | Service | Environment | Notes |
|---:|---|---|---|
| 8435 | scanner-api | staging | TLS listener |
| 8436 | scanner-api | staging | TLS listener |
| 8437 | scanner-api | staging | TLS listener |
| 8438 | scanner-api | staging | TLS listener |
| 8439 | scanner-api | staging | TLS listener |
| 8440 | scanner-api | production | TLS listener |
| 8441 | scanner-api | production | TLS listener |
| 8442 | scanner-api | production | TLS listener |
| 8443 | scanner-api | production | TLS listener |
| 8444 | scanner-api | production | TLS listener |
| 8445 | scanner-api | production | TLS listener |
| 8446 | scanner-api | production | TLS listener |
| 8447 | scanner-api | production | TLS listener |
| 8448 | scanner-api | production | TLS listener |
| 8449 | scanner-api | production | TLS listener |
| 8450 | scanner-api | production | TLS listener |

## Static Note Schema

Mixed-order support notes may reference one or more order IDs, return IDs, tracking IDs, SKUs, serial numbers, quantities, refund amounts, and scanner ports. The canonical storage format is plain text with no automatic normalization. Search indexing treats hyphenated identifiers, currency strings, and numeric ports as exact tokens when enclosed in structured fields.

```yaml
support_note_fields:
  order_id: string
  return_id: string
  tracking_id: string
  sku: string
  serial_number: string
  quantity: integer
  refund_amount: currency
  scanner_port: integer
```

## Retention

Operational references in this document are retained for benchmark fixture stability and internal support search testing. Rows are representative of production-style identifiers but are not authoritative for fulfillment, payment, or carrier action.
