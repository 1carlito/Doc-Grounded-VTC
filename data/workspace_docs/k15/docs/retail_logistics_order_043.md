# Retail Logistics Order Status Reference

This workspace contains static reference material used by the order-status support console, fulfillment event normalizer, and carrier reconciliation jobs. The files are maintained for retail logistics operations and are intended to keep carrier codes, recipient spelling records, SKU identifiers, and shipment calendar values consistent across dashboards and batch exports.

## Repository Layout

```text
retail-logistics-order/
├── README.md
├── config/
│   ├── carrier-codes.md
│   ├── recipient-spellings.md
│   ├── sku-catalog.md
│   └── shipment-calendar.md
├── jobs/
│   ├── normalize-carrier-events.sql
│   ├── reconcile-order-status.sql
│   └── export-support-view.sql
└── docs/
    ├── order-status-runbook.md
    └── fulfillment-glossary.md
```

## Order Status Data Contract

The order-status view joins order header records, fulfillment line items, carrier scan events, and customer-contact metadata. The support console displays the latest normalized status from the `order_status_current` materialized view. Carrier codes are stored as short uppercase identifiers, recipient spelling records are stored as spaced uppercase character sequences, SKU values use the merchandising product-code format, and ship dates are rendered in long-form English date format for agent-facing notes.

### Status Fields

| Field | Source | Notes |
|---|---|---|
| `order_id` | OMS header | Retail order identifier from checkout |
| `line_id` | OMS line item | One row per shippable item |
| `carrier_code` | Fulfillment event | Three-letter or short carrier identifier |
| `recipient_name_spelling` | Contact verification | Spaced uppercase spelling used for support confirmation |
| `sku` | Product catalog | Merchandising SKU for the shipped item |
| `ship_date` | Fulfillment calendar | Long-form date shown in support notes |
| `status_label` | Status normalizer | Agent-facing status summary |

## Carrier Code Registry

Carrier codes in this registry are accepted by the order-status normalizer. Codes are intentionally compact because they are copied into warehouse labels, EDI extracts, and support-console filters. The following values are valid for the current retail logistics workspace.

| Carrier code | Carrier family | Status feed |
|---|---|---|
| UPS | Parcel | `parcel_scan_v2` |
| USPS | Postal | `postal_scan_v1` |
| DHL | Parcel | `parcel_scan_v2` |
| FDX | Parcel | `parcel_scan_v2` |
| ONTRAC | Regional | `regional_scan_v1` |
| LASER | Regional | `regional_scan_v1` |
| AMZL | Marketplace | `marketplace_scan_v3` |
| LSO | Regional | `regional_scan_v1` |
| CDL | Courier | `courier_scan_v1` |
| TFORCE | Freight | `freight_scan_v2` |
| XPO | Freight | `freight_scan_v2` |
| ESTES | Freight | `freight_scan_v2` |
| RRD | Mail innovations | `postal_scan_v1` |
| PITNEY | Mail innovations | `postal_scan_v1` |
| VEHO | Local delivery | `local_scan_v1` |
| ROADIE | Local delivery | `local_scan_v1` |

Carrier-code normalization preserves the submitted code when it matches the registry exactly. Unknown values are routed to the exception queue `carrier_code_unmapped` and are not displayed in the agent filter list until reviewed.

## Recipient Name Spelling Reference

Recipient spelling records are used when a support agent must verify a delivery recipient without relying on free-form name pronunciation. Each value is stored as a spaced uppercase sequence. The sequence is not a phonetic alphabet; it is a literal character-by-character spelling used in order notes and contact verification logs.

| Recipient spelling | Region | Verification source |
|---|---|---|
| A M I R K H A N | US-WEST | checkout_contact |
| L I N A P A R K | US-WEST | checkout_contact |
| M A R A S I N G H | US-CENTRAL | address_book |
| N O O R F A L K | US-EAST | checkout_contact |
| E V A N R O S S | US-EAST | address_book |
| S A R A H L I M | US-CENTRAL | checkout_contact |
| O M A R D A L E | US-WEST | support_update |
| T A R A N E A L | US-EAST | checkout_contact |
| I R I S C H O U | US-WEST | address_book |
| D A N A K E L L | US-CENTRAL | support_update |
| R A V I P A T E L | US-EAST | checkout_contact |
| M I N A S H A H | US-WEST | address_book |
| J O N A H R E E D | US-CENTRAL | checkout_contact |
| K I R A S T O N E | US-EAST | support_update |
| P A U L A V E G A | US-WEST | checkout_contact |
| Z A R A M I L E S | US-CENTRAL | address_book |

The support console stores the selected spelling value in `recipient_name_spelling_snapshot` at the time of the order-status note. Historical snapshots are not rewritten when the contact profile changes.

## SKU Catalog Extract

The SKU catalog below is a compact extract used by the order-status fixture set. Product codes follow the merchandising convention `SKU-<CATEGORY>-<NUMBER>`. Ink, toner, paper, label, and accessory items may share fulfillment lanes, so the order-status view treats the SKU as an opaque product code.

| SKU | Product description | Fulfillment class |
|---|---|---|
| SKU-INK-2601 | Black ink cartridge standard yield | small_parcel |
| SKU-INK-2614 | Cyan ink cartridge standard yield | small_parcel |
| SKU-INK-2622 | Magenta ink cartridge standard yield | small_parcel |
| SKU-INK-2639 | Yellow ink cartridge high yield | small_parcel |
| SKU-INK-2648 | Photo black ink cartridge | small_parcel |
| SKU-INK-2655 | Tri-color ink cartridge twin pack | small_parcel |
| SKU-TNR-4107 | Mono toner cartridge standard yield | small_parcel |
| SKU-TNR-4118 | Mono toner cartridge high yield | small_parcel |
| SKU-PPR-1180 | Multipurpose paper ream | carton |
| SKU-PPR-1195 | Premium photo paper pack | carton |
| SKU-LBL-3302 | Shipping label roll | small_parcel |
| SKU-LBL-3316 | Return label sheet pack | small_parcel |
| SKU-ACC-7204 | Printer cable accessory | small_parcel |
| SKU-ACC-7219 | Desktop printer tray | carton |
| SKU-INK-2667 | Gray ink cartridge specialty | small_parcel |
| SKU-INK-2674 | Matte black ink cartridge | small_parcel |

SKU values are synchronized nightly from merchandising into the fulfillment catalog. The order-status service does not infer category from the middle segment; category-specific handling is owned by the warehouse management system.

## Shipment Calendar Values

The shipment calendar table lists long-form dates used in support fixtures and reconciliation exports. Dates are stored in UTC at the event layer, but the support-facing note uses the local fulfillment-center calendar date rendered as text.

| Ship date | Fulfillment wave | Calendar note |
|---|---|---|
| November 3, 2026 | WAVE-AM-01 | standard outbound |
| November 4, 2026 | WAVE-AM-02 | standard outbound |
| November 5, 2026 | WAVE-PM-01 | standard outbound |
| November 6, 2026 | WAVE-PM-02 | standard outbound |
| November 9, 2026 | WAVE-AM-01 | standard outbound |
| November 10, 2026 | WAVE-AM-02 | standard outbound |
| November 11, 2026 | WAVE-PM-01 | holiday-adjusted staffing |
| November 12, 2026 | WAVE-PM-02 | standard outbound |
| November 13, 2026 | WAVE-AM-01 | standard outbound |
| November 14, 2026 | WAVE-SAT-01 | Saturday outbound |
| November 16, 2026 | WAVE-AM-01 | standard outbound |
| November 17, 2026 | WAVE-AM-02 | standard outbound |
| November 18, 2026 | WAVE-PM-01 | standard outbound |
| November 19, 2026 | WAVE-PM-02 | standard outbound |
| November 20, 2026 | WAVE-AM-01 | standard outbound |
| November 21, 2026 | WAVE-SAT-01 | Saturday outbound |

Calendar values are generated from the fulfillment-center operating calendar and are not derived from carrier pickup scans. If a carrier scan arrives after midnight, the ship date remains the fulfillment wave date unless the warehouse voids and recreates the shipment.

## Normalization Notes

The order-status normalizer applies deterministic matching in the following order: order header, line item, fulfillment package, carrier event, and support note snapshot. Carrier codes must match the registry exactly. Recipient spelling values must match one of the stored spaced sequences. SKU values must match the catalog extract or the full merchandising catalog. Ship dates must match the long-form date renderer used by the support console.

### Example Status Record Shape

```json
{
  "order_id": "ORD-EXAMPLE-10042",
  "line_id": "LINE-2",
  "carrier_code": "UPS",
  "recipient_name_spelling": "L I N A P A R K",
  "sku": "SKU-INK-2614",
  "ship_date": "November 10, 2026",
  "status_label": "In transit"
}
```

## Operational Ownership

The retail logistics data team owns the registry files under `config/`. Fulfillment operations owns the shipment calendar source. Merchandising owns SKU creation and retirement. Support operations owns recipient spelling corrections when a customer-contact record is updated through an authenticated support workflow.

Changes to these reference values are reviewed during the weekly order-status data quality check. Static fixture updates are committed with the corresponding reconciliation report so that support-console behavior, warehouse exports, and carrier-event normalization remain aligned.
