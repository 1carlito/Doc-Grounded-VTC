# Retail Warranty Claims Reference

Repository area: `ops/retail-logistics/warranty-claims`

This document is a static reference for warranty claim intake, device identification, model catalog matching, and dimensional attributes used by the retail logistics order platform. It is maintained for support operations, warehouse triage, and reverse-logistics reconciliation. The values below are used by claim forms, return merchandise authorization exports, and the warranty adjudication queue.

## Claim Status Codes

Warranty status codes are stored as short operational labels in the claims ledger and downstream event stream. These codes are not customer-facing descriptions; they are compact workflow states used by the warranty service, fulfillment dashboard, and exception reporting jobs.

| Status code | Ledger meaning | Typical owner |
|---|---|---|
| WTY-OPEN | Claim created and awaiting initial validation | Intake desk |
| WTY-HOLD | Claim paused for missing order or customer data | Support operations |
| WTY-REVIEW | Claim routed for warranty eligibility review | Warranty analyst |
| WTY-APPROVED | Claim approved for replacement, repair, or credit | Warranty analyst |
| WTY-DENIED | Claim denied under policy or coverage rules | Warranty analyst |
| WTY-PARTS | Claim waiting on replacement component availability | Parts desk |
| WTY-RETURN | Return shipment expected from customer | Reverse logistics |
| WTY-RECEIVED | Returned unit received at inspection dock | Warehouse receiving |
| WTY-INSPECT | Unit assigned to inspection bench | Repair operations |
| WTY-REPAIR | Repair work order opened | Repair operations |
| WTY-REPLACE | Replacement order staged | Fulfillment |
| WTY-CREDIT | Credit memo pending finance posting | Finance operations |
| WTY-CLOSED | Claim completed with final disposition | Claims service |
| WTY-ESCALATE | Claim escalated for policy exception | Support lead |
| WTY-FRAUD | Claim flagged for fraud review | Risk operations |
| WTY-VOID | Claim voided before adjudication | Claims service |

Status transitions are validated by the warranty workflow engine before events are published to the order timeline. Historical reports may contain older terminal states, but active queues should use only the codes listed in this table.

## Device Serial Registry

Device serials identify individual units received through retail channels. The serial format in this workspace uses a product family prefix, a component class, and a three-digit unit sequence. Serial values are matched against purchase records, shipment manifests, and inspection bench scans.

| Device serial | Product family | Intake note |
|---|---|---|
| DEV-MOTOR-391 | Motorized display stand | Legacy retail bundle |
| DEV-MOTOR-392 | Motorized display stand | Standard warranty intake |
| DEV-MOTOR-398 | Motorized display stand | Regional warehouse sample |
| DEV-MOTOR-401 | Motorized display stand | Current retail channel |
| DEV-MOTOR-403 | Motorized display stand | Current retail channel |
| DEV-MOTOR-405 | Motorized display stand | Current retail channel |
| DEV-MOTOR-407 | Motorized display stand | Current retail channel |
| DEV-MOTOR-409 | Motorized display stand | Current retail channel |
| DEV-MOTOR-411 | Motorized display stand | Current retail channel |
| DEV-MOTOR-414 | Motorized display stand | Current retail channel |
| DEV-MOTOR-416 | Motorized display stand | Current retail channel |
| DEV-MOTOR-418 | Motorized display stand | Current retail channel |
| DEV-MOTOR-421 | Motorized display stand | Current retail channel |
| DEV-MOTOR-423 | Motorized display stand | Current retail channel |
| DEV-MOTOR-426 | Motorized display stand | Current retail channel |
| DEV-MOTOR-429 | Motorized display stand | Current retail channel |

Serials in this table are representative of the active warranty lookup set for motorized display stand units. The claims service treats the serial as the unit-level identifier and does not infer model, screen size, or coverage period from the serial alone.

## Model Number Catalog

Model numbers are catalog-level identifiers used for warranty policy lookup, replacement compatibility, and retail order matching. The model number is distinct from the device serial and may apply to many units sold through different stores or fulfillment centers.

| Model number | Catalog line | Warranty policy group |
|---|---|---|
| MDL-HX-441 | HX adjustable display series | HX standard |
| MDL-HX-448 | HX adjustable display series | HX standard |
| MDL-HX-452 | HX adjustable display series | HX standard |
| MDL-HX-456 | HX adjustable display series | HX standard |
| MDL-HX-459 | HX adjustable display series | HX standard |
| MDL-HX-462 | HX adjustable display series | HX standard |
| MDL-HX-465 | HX adjustable display series | HX standard |
| MDL-HX-468 | HX adjustable display series | HX standard |
| MDL-HX-471 | HX adjustable display series | HX standard |
| MDL-HX-474 | HX adjustable display series | HX standard |
| MDL-HX-477 | HX adjustable display series | HX standard |
| MDL-HX-481 | HX adjustable display series | HX extended |
| MDL-HX-484 | HX adjustable display series | HX extended |
| MDL-HX-487 | HX adjustable display series | HX extended |
| MDL-HX-491 | HX adjustable display series | HX extended |
| MDL-HX-494 | HX adjustable display series | HX extended |

The catalog service normalizes model numbers before policy evaluation. Warranty claim exports preserve the original model number string from the order record when available, while inspection records may include a scanned model number from the product label.

## Screen Size Reference

Screen size values are stored as display measurements for products that include or mount a screen. The value is used for compatibility checks, replacement packaging, and freight class estimation. Measurements are represented as customer-readable strings in the warranty intake interface.

| Screen size | Packaging class | Notes |
|---|---|---|
| 19 inches | Compact display carton | Small-format retail unit |
| 21 inches | Compact display carton | Small-format retail unit |
| 22 inches | Compact display carton | Small-format retail unit |
| 23 inches | Standard display carton | Standard retail unit |
| 24 inches | Standard display carton | Standard retail unit |
| 25 inches | Standard display carton | Standard retail unit |
| 26 inches | Standard display carton | Standard retail unit |
| 27 inches | Standard display carton | Standard retail unit |
| 28 inches | Standard display carton | Standard retail unit |
| 29 inches | Standard display carton | Standard retail unit |
| 30 inches | Oversize display carton | Oversize retail unit |
| 31 inches | Oversize display carton | Oversize retail unit |
| 32 inches | Oversize display carton | Oversize retail unit |
| 34 inches | Oversize display carton | Oversize retail unit |
| 35 inches | Oversize display carton | Oversize retail unit |
| 36 inches | Oversize display carton | Oversize retail unit |

Screen size is not a substitute for model number validation. Some models share the same display measurement but require different brackets, power adapters, or replacement packaging inserts.

## Warranty Claim Data Contract

The warranty claim payload combines order, customer, product, and inspection fields. The following abbreviated example shows the static shape used by internal fixtures and documentation.

```json
{
  "claim_id": "WCLM-2026-01482",
  "status_code": "WTY-REVIEW",
  "order_channel": "retail_store",
  "device_serial": "DEV-MOTOR-407",
  "model_number": "MDL-HX-465",
  "screen_size": "27 inches",
  "coverage_source": "purchase_record",
  "return_required": true,
  "inspection_required": true
}
```

## Operational Notes

Warranty intake records are reconciled nightly against retail order history and shipment manifests. If a claim contains a recognized status code, device serial, model number, and screen size, the adjudication service can route it without manual catalog enrichment. Claims missing any of those fields remain eligible for intake but may be assigned to a review queue until the product identity is confirmed.

Reverse-logistics teams use the same identifiers when receiving returned units. The receiving scan should preserve the device serial exactly as printed on the unit label, while the model number should match the catalog record associated with the original order. Packaging class is derived from the screen size reference and may affect carrier selection for replacement shipments.
