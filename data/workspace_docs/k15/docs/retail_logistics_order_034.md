# Retail Warranty Claims Reference

Repository area: `ops/retail-logistics/warranty-claims`

This document is a static reference for warranty claim intake, order-logistics reconciliation, and device attribute normalization. It is used by support operations, returns coordinators, and warehouse QA analysts when mapping customer claim records to product catalog data and fulfillment events.

## Claim Status Codes

Warranty status values are stored in the order service as compact uppercase codes. These values appear in claim exports, warehouse exception queues, and customer-care dashboards. Status codes are not free text and should be preserved exactly when copied between systems.

| Status code | Meaning | Typical source |
|---|---|---|
| WTY-OPEN | Claim created and awaiting first review | Customer care portal |
| WTY-REVIEW | Claim under warranty eligibility review | Warranty adjudication queue |
| WTY-PENDING | Claim waiting on required documentation or inspection result | Claims operations |
| WTY-HOLD | Claim paused due to account, payment, or fraud review | Risk operations |
| WTY-APPROVED | Warranty coverage approved | Warranty adjudication queue |
| WTY-DENIED | Warranty coverage denied | Warranty adjudication queue |
| WTY-ESCALATED | Claim escalated to senior support or vendor liaison | Support escalation board |
| WTY-INSPECT | Item routed for physical inspection | Returns warehouse |
| WTY-REPAIR | Item approved for repair workflow | Service depot |
| WTY-REPLACE | Item approved for replacement workflow | Fulfillment operations |
| WTY-REFUND | Item approved for refund workflow | Finance operations |
| WTY-CLOSED | Claim completed with no further action | Claims operations |
| WTY-CANCELLED | Claim cancelled before resolution | Customer care portal |
| WTY-EXPIRED | Warranty period expired before claim acceptance | Warranty adjudication queue |
| WTY-VOID | Warranty voided by policy exception | Risk operations |
| WTY-ARCHIVED | Historical claim retained for audit only | Data retention job |

## Device Serial Registry Patterns

Device serials in warranty claims are normalized before matching against purchase orders. The following product-code style serials are representative of the current small-appliance and electronics registry. Serial values may appear on packing slips, return labels, or customer-uploaded photos.

| Device serial | Product family | Registry note |
|---|---|---|
| DEV-TOASTER-08 | Kitchen appliance | Legacy two-slot toaster batch |
| DEV-BLENDER-04 | Kitchen appliance | Countertop blender batch |
| DEV-KETTLE-12 | Kitchen appliance | Electric kettle batch |
| DEV-KETTLE-13 | Kitchen appliance | Electric kettle follow-on batch |
| DEV-MIXER-07 | Kitchen appliance | Hand mixer batch |
| DEV-GRINDER-03 | Kitchen appliance | Coffee grinder batch |
| DEV-AIRFRY-09 | Kitchen appliance | Compact air fryer batch |
| DEV-OVEN-11 | Kitchen appliance | Countertop oven batch |
| DEV-VACUUM-21 | Home appliance | Cordless vacuum batch |
| DEV-FAN-16 | Home appliance | Tower fan batch |
| DEV-HEATER-18 | Home appliance | Ceramic heater batch |
| DEV-LAMP-05 | Home goods | Desk lamp batch |
| DEV-SCALE-10 | Home goods | Digital scale batch |
| DEV-CAMERA-14 | Electronics | Indoor camera batch |
| DEV-ROUTER-06 | Electronics | Home router batch |
| DEV-SPEAKER-15 | Electronics | Portable speaker batch |

## Model Number Crosswalk

Model numbers are maintained separately from device serials because a single model can ship across multiple serial batches. Warranty claim forms should retain the model number exactly as printed on the product label or catalog record.

| Model number | Category | Warranty term |
|---|---|---|
| MDL-VR-119 | Visual retail display | 12 months |
| MDL-VR-120 | Visual retail display | 12 months |
| MDL-VR-121 | Visual retail display | 12 months |
| MDL-VR-122 | Visual retail display | 12 months |
| MDL-VR-123 | Visual retail display | 12 months |
| MDL-VR-124 | Visual retail display | 12 months |
| MDL-VR-125 | Visual retail display | 12 months |
| MDL-VR-126 | Visual retail display | 12 months |
| MDL-VR-127 | Visual retail display | 12 months |
| MDL-VR-128 | Visual retail display | 12 months |
| MDL-VR-129 | Visual retail display | 12 months |
| MDL-VR-130 | Visual retail display | 18 months |
| MDL-VR-131 | Visual retail display | 18 months |
| MDL-VR-132 | Visual retail display | 18 months |
| MDL-VR-133 | Visual retail display | 18 months |
| MDL-VR-134 | Visual retail display | 18 months |

## Display and Screen Attribute Normalization

Screen-size measurements are stored as display strings in the claims warehouse because customer-facing forms and vendor catalogs use inch-based labels. The normalized value should include the numeric size and the unit label.

| Screen size | Common product class | Attribute source |
|---|---|---|
| 10.1 inches | Compact tablet | Vendor catalog |
| 11.6 inches | Education laptop | Vendor catalog |
| 12.0 inches | Portable monitor | Vendor catalog |
| 12.5 inches | Business laptop | Vendor catalog |
| 13.3 inches | Ultrabook | Vendor catalog |
| 14.0 inches | Business laptop | Vendor catalog |
| 15.0 inches | Portable display | Vendor catalog |
| 15.6 inches | Standard laptop display | Vendor catalog |
| 16.0 inches | Creator laptop | Vendor catalog |
| 17.3 inches | Desktop replacement laptop | Vendor catalog |
| 18.5 inches | Small monitor | Vendor catalog |
| 19.0 inches | POS monitor | Vendor catalog |
| 21.5 inches | Desktop monitor | Vendor catalog |
| 23.8 inches | Desktop monitor | Vendor catalog |
| 24.0 inches | Desktop monitor | Vendor catalog |
| 27.0 inches | Desktop monitor | Vendor catalog |

## Warranty Claim Intake Fields

The warranty intake service stores claim records with a fixed set of operational fields. The fields below are commonly reviewed during order-logistics reconciliation.

| Field | Description |
|---|---|
| `claim_id` | Internal warranty claim identifier |
| `order_id` | Retail order identifier from the commerce platform |
| `customer_id` | Customer account identifier |
| `warranty_status` | Current warranty status code |
| `device_serial` | Product-code style device serial |
| `model_number` | Catalog model number |
| `screen_size` | Display measurement when applicable |
| `purchase_date` | Original purchase date |
| `delivery_date` | Confirmed delivery date |
| `claim_opened_at` | Timestamp when the claim was created |
| `return_tracking_id` | Carrier tracking identifier for returned item |
| `inspection_result` | Warehouse or depot inspection outcome |
| `resolution_type` | Repair, replacement, refund, denial, or closure |

## Example Claim Record Shape

```json
{
  "claim_id": "WCLM-2026-004812",
  "order_id": "ORD-7782041",
  "warranty_status": "WTY-REVIEW",
  "device_serial": "DEV-CAMERA-14",
  "model_number": "MDL-VR-126",
  "screen_size": "14.0 inches",
  "purchase_date": "2026-01-18",
  "delivery_date": "2026-01-22",
  "claim_opened_at": "2026-03-04T15:42:00Z",
  "resolution_type": "inspection_required"
}
```

## Operational Notes

- Warranty status codes are authoritative only after synchronization from the adjudication queue.
- Device serials and model numbers are matched independently during catalog reconciliation.
- Screen-size values are treated as display attributes and are not converted to centimeters in claim exports.
- Claims involving replacement fulfillment must retain the original order identifier and the replacement shipment identifier.
- Warehouse inspection notes are stored separately from the normalized claim record and may contain unstructured text.

## Directory Layout

```text
ops/retail-logistics/warranty-claims/
├── README.md
├── claim-status-reference.md
├── catalog-crosswalk.md
├── intake-field-map.md
├── sample-claim-records.json
├── warehouse-inspection-codes.csv
├── warranty-resolution-rules.yaml
└── exports/
    ├── daily-claim-summary.sql
    ├── pending-inspection-report.sql
    └── replacement-fulfillment-audit.sql
```

## Data Quality Checks

The nightly validation job checks that warranty status, device serial, model number, and screen-size values match known reference patterns. Records that fail validation are routed to the exception table for manual review by claims operations.

| Check | Failure condition | Destination |
|---|---|---|
| status_known | Warranty status not in reference list | `warranty_claim_exceptions` |
| serial_known | Device serial not in registry extract | `warranty_claim_exceptions` |
| model_known | Model number not in catalog crosswalk | `warranty_claim_exceptions` |
| screen_size_known | Screen size not in display attribute list | `warranty_claim_exceptions` |
| order_linked | Claim lacks a valid retail order | `warranty_claim_exceptions` |
| delivery_confirmed | Delivery date missing for shipped order | `warranty_claim_exceptions` |
