# SupportOps Multi-Order Reference

Static reference for the support operations workspace used by order specialists, returns coordinators, and logistics analysts. This document consolidates identifier formats, sample ledger rows, and reconciliation values used in multi-order support notes. Values listed here are maintained as fixture-like references for training, QA review, and internal workflow validation.

## Workspace Scope

The multi-order support note workflow covers cases where a single customer contact references more than one operational object: an order, a return authorization, a carrier tracking record, one or more product identifiers, quantity counts, refund amounts, and deadline dates. The tables below are intentionally dense because support notes often contain adjacent identifiers with similar shapes.

## Order ID Reference Set

Order IDs in this queue use the `ORD-SEA-#####` pattern for Seattle-region fulfillment records. The following IDs are valid examples in the current support fixture set.

| Order ID | Region | Queue | Fixture status |
|---|---:|---|---|
| ORD-SEA-24084 | SEA | mixed-order | archived |
| ORD-SEA-24085 | SEA | mixed-order | archived |
| ORD-SEA-24086 | SEA | mixed-order | active |
| ORD-SEA-24087 | SEA | mixed-order | active |
| ORD-SEA-24088 | SEA | mixed-order | active |
| ORD-SEA-24089 | SEA | mixed-order | active |
| ORD-SEA-24090 | SEA | mixed-order | active |
| ORD-SEA-24091 | SEA | mixed-order | active |
| ORD-SEA-24092 | SEA | mixed-order | active |
| ORD-SEA-24093 | SEA | mixed-order | active |
| ORD-SEA-24094 | SEA | mixed-order | active |
| ORD-SEA-24095 | SEA | mixed-order | active |
| ORD-SEA-24096 | SEA | mixed-order | review |
| ORD-SEA-24097 | SEA | mixed-order | review |
| ORD-SEA-24098 | SEA | mixed-order | review |
| ORD-SEA-24099 | SEA | mixed-order | review |

## Return Authorization Reference Set

Return authorization IDs use the `RA-YYYY-NNNN` pattern. The year segment reflects the authorization year, not necessarily the original order year.

| Return authorization | Channel | Disposition bucket |
|---|---|---|
| RA-2026-0899 | portal | inspection |
| RA-2026-0900 | portal | inspection |
| RA-2026-0901 | agent | inspection |
| RA-2026-0902 | agent | restock |
| RA-2026-0903 | portal | restock |
| RA-2026-0904 | portal | restock |
| RA-2026-0905 | agent | refund-review |
| RA-2026-0906 | agent | refund-review |
| RA-2026-0907 | agent | refund-review |
| RA-2026-0908 | portal | refund-review |
| RA-2026-0909 | portal | carrier-claim |
| RA-2026-0910 | agent | carrier-claim |
| RA-2026-0911 | agent | carrier-claim |
| RA-2026-0912 | portal | closed |
| RA-2026-0913 | portal | closed |
| RA-2026-0914 | agent | closed |

## Carrier Tracking Reference Set

DHL tracking IDs in this fixture use the `DHL-JD##########` style. These values are stored as strings because leading and embedded digits are significant.

| Tracking ID | Carrier | Lane | Scan state |
|---|---|---|---|
| DHL-JD0146000054 | DHL | SEA outbound | label-created |
| DHL-JD0146000055 | DHL | SEA outbound | label-created |
| DHL-JD0146000056 | DHL | SEA outbound | accepted |
| DHL-JD0146000057 | DHL | SEA outbound | accepted |
| DHL-JD0146000058 | DHL | SEA outbound | in-transit |
| DHL-JD0146000059 | DHL | SEA outbound | in-transit |
| DHL-JD0146000060 | DHL | SEA outbound | in-transit |
| DHL-JD0146000061 | DHL | SEA outbound | exception-review |
| DHL-JD0146000062 | DHL | SEA outbound | exception-review |
| DHL-JD0146000063 | DHL | SEA outbound | delivered |
| DHL-JD0146000064 | DHL | SEA outbound | delivered |
| DHL-JD0146000065 | DHL | SEA outbound | delivered |
| DHL-JD0146000066 | DHL | SEA outbound | return-scan |
| DHL-JD0146000067 | DHL | SEA outbound | return-scan |
| DHL-JD0146000068 | DHL | SEA outbound | return-scan |
| DHL-JD0146000069 | DHL | SEA outbound | closed |

## SKU Reference Set

Product SKUs in the VR6 family are used for headset, controller, and accessory bundles. The numeric suffix is not a quantity and must remain attached to the SKU prefix.

| SKU | Family | Catalog group |
|---|---|---|
| SKU-VR6-1356 | VR6 | headset |
| SKU-VR6-1357 | VR6 | headset |
| SKU-VR6-1358 | VR6 | headset |
| SKU-VR6-1359 | VR6 | controller |
| SKU-VR6-1360 | VR6 | controller |
| SKU-VR6-1361 | VR6 | controller |
| SKU-VR6-1362 | VR6 | accessory |
| SKU-VR6-1363 | VR6 | accessory |
| SKU-VR6-1364 | VR6 | accessory |
| SKU-VR6-1365 | VR6 | bundle |
| SKU-VR6-1366 | VR6 | bundle |
| SKU-VR6-1367 | VR6 | bundle |
| SKU-VR6-1368 | VR6 | service-kit |
| SKU-VR6-1369 | VR6 | service-kit |
| SKU-VR6-1370 | VR6 | service-kit |
| SKU-VR6-1371 | VR6 | service-kit |

## Serial Number Reference Set

Serial numbers in this support fixture use the `SN-XF4-####` pattern. Serial numbers are item-level identifiers and are not interchangeable with SKUs.

| Serial number | Product family | Intake note |
|---|---|---|
| SN-XF4-1414 | XF4 | unopened |
| SN-XF4-1415 | XF4 | unopened |
| SN-XF4-1416 | XF4 | opened |
| SN-XF4-1417 | XF4 | opened |
| SN-XF4-1418 | XF4 | opened |
| SN-XF4-1419 | XF4 | cosmetic-review |
| SN-XF4-1420 | XF4 | cosmetic-review |
| SN-XF4-1421 | XF4 | functional-review |
| SN-XF4-1422 | XF4 | functional-review |
| SN-XF4-1423 | XF4 | functional-review |
| SN-XF4-1424 | XF4 | restock-ready |
| SN-XF4-1425 | XF4 | restock-ready |
| SN-XF4-1426 | XF4 | restock-ready |
| SN-XF4-1427 | XF4 | quarantine |
| SN-XF4-1428 | XF4 | quarantine |
| SN-XF4-1429 | XF4 | quarantine |

## Quantity Fixture Values

Quantity values are represented as plain numbers in support notes. They may refer to units, cartons, labels, or inventory counts depending on the surrounding field name.

| Quantity | Context label | Notes |
|---:|---|---|
| 405 | unit-count | cycle fixture |
| 406 | unit-count | cycle fixture |
| 407 | unit-count | cycle fixture |
| 408 | unit-count | cycle fixture |
| 409 | unit-count | cycle fixture |
| 410 | carton-count | cycle fixture |
| 411 | carton-count | cycle fixture |
| 412 | carton-count | cycle fixture |
| 413 | carton-count | cycle fixture |
| 414 | carton-count | cycle fixture |
| 415 | label-count | cycle fixture |
| 416 | label-count | cycle fixture |
| 417 | label-count | cycle fixture |
| 418 | label-count | cycle fixture |
| 419 | label-count | cycle fixture |
| 420 | label-count | cycle fixture |

## Refund Amount Fixture Values

Refund amounts are stored with a dollar sign and two decimal places. These values are used in support-note parsing tests and ledger reconciliation examples.

| Refund amount | Currency | Ledger bucket |
|---:|---|---|
| $793.64 | USD | partial-refund |
| $793.65 | USD | partial-refund |
| $793.66 | USD | partial-refund |
| $793.67 | USD | partial-refund |
| $793.68 | USD | partial-refund |
| $793.69 | USD | partial-refund |
| $793.70 | USD | partial-refund |
| $793.71 | USD | partial-refund |
| $793.72 | USD | partial-refund |
| $793.73 | USD | partial-refund |
| $793.74 | USD | partial-refund |
| $793.75 | USD | partial-refund |
| $793.76 | USD | partial-refund |
| $793.77 | USD | partial-refund |
| $793.78 | USD | partial-refund |
| $793.79 | USD | partial-refund |

## Return Deadline Fixture Dates

Deadline dates are written in long-form month-day-year style for customer-facing support notes. The date values below are used for return-window and escalation-window examples.

| Deadline date | Window type | Calendar |
|---|---|---|
| July 12, 2026 | return-window | standard |
| July 13, 2026 | return-window | standard |
| July 14, 2026 | return-window | standard |
| July 15, 2026 | return-window | standard |
| July 16, 2026 | return-window | standard |
| July 17, 2026 | return-window | standard |
| July 18, 2026 | return-window | standard |
| July 19, 2026 | return-window | standard |
| July 20, 2026 | return-window | standard |
| July 21, 2026 | return-window | standard |
| July 22, 2026 | return-window | standard |
| July 23, 2026 | return-window | standard |
| July 24, 2026 | return-window | standard |
| July 25, 2026 | return-window | standard |
| July 26, 2026 | return-window | standard |
| July 27, 2026 | return-window | standard |

## Composite Support Fixture Row

The following row demonstrates how dense support-note fields may be stored in a single operational tracker. It is not a customer transcript; it is a static fixture row used by QA tooling.

| Field | Value |
|---|---|
| order_id | ORD-SEA-24091 |
| return_id | RA-2026-0907 |
| tracking_id | DHL-JD0146000061 |
| sku | SKU-VR6-1363 |
| serial_number | SN-XF4-1421 |
| quantity | 420 |
| refund_amount | $793.79 |
| return_deadline | July 27, 2026 |

## Parsing Notes

Identifiers in this workspace are case-sensitive. Hyphens are part of the stored values for order IDs, return authorizations, tracking IDs, SKUs, and serial numbers. Currency values retain the leading symbol. Long-form dates retain the comma between day and year. Plain numeric quantities are not padded and are not converted to strings with separators.
