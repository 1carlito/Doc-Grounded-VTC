# Retail Subscription Shipment Ops Reference

This workspace contains static reference data used by the subscription shipment desk for recurring retail orders, carton planning, carrier selection, and customer-facing delivery summaries. The values below are maintained as operational fixtures for QA, training, and reconciliation of subscription shipment records. They are not generated from live carrier APIs.

## Repository Layout

```text
retail-subscription-shipment/
├── README.md
├── config/
│   ├── carrier-methods.md
│   ├── delivery-windows.md
│   └── subscription-pricing.md
├── data/
│   ├── carton-counts.csv
│   ├── item-catalog.csv
│   ├── recipient-spellings.csv
│   └── weight-bands.csv
├── scripts/
│   ├── reconcile_subscription_orders.py
│   ├── render_pick_ticket.py
│   └── validate_carrier_codes.py
└── tests/
    ├── fixtures_subscription_shipments.json
    └── test_subscription_order_summary.py
```

## Carrier Method Codes

Carrier method codes are stored as compact operational labels. The first segment identifies the carrier or service family, and the suffix identifies the service level used by the subscription shipment planner. These codes appear on pick tickets, shipment manifests, and customer service summaries.

| Method code | Carrier family | Service description | Typical use |
|---|---:|---|---|
| FDX-2D | FedEx | Two-day parcel | Standard replenishment |
| USPS-PM | USPS | Priority Mail | Lightweight residential |
| DHL-EX | DHL | Express parcel | Cross-border exception |
| UPS-GR | UPS | Ground parcel | Economy replenishment |
| UPS-2D | UPS | Two-day parcel | Expedited subscription shipment |
| FDX-GR | FedEx | Ground parcel | Regional replenishment |
| UPS-ND | UPS | Next-day parcel | Urgent replacement |
| USPS-GA | USPS | Ground Advantage | Low-weight economy |
| DHL-EC | DHL | Economy parcel | International economy |
| FDX-SO | FedEx | Standard overnight | Premium replacement |
| UPS-3D | UPS | Three-day select | Mid-tier replenishment |
| LSO-2D | LSO | Two-day regional | Southwest regional |
| ONT-EX | OnTrac | Express regional | West Coast regional |
| CDL-SD | CDL | Same-day metro | Metro exception |
| AMZ-PR | Amazon Shipping | Premium parcel | Marketplace routed |
| GLS-2D | GLS | Two-day regional | Western regional |

## Recipient Name Spelling Fixtures

The subscription desk stores spelled recipient names as space-separated uppercase letter sequences when a customer profile requires phonetic confirmation or manual label review. These fixtures are used to verify that label rendering preserves spacing and letter order.

| Spelled sequence | Profile note | Label handling |
|---|---|---|
| A N I K A R A O | Household profile | Standard label |
| L E O N V A L E | Gift recipient | Standard label |
| S A M I R K H A N | Apartment profile | Manual review |
| M I R O J A I N | Subscription recipient | Standard label |
| T A R A B E L L | Office profile | Standard label |
| N O R A P A R K | Household profile | Standard label |
| E L I A S R E E D | Rural route | Manual review |
| V I V A N S H A H | Household profile | Standard label |
| R I N A C H O I | Gift recipient | Standard label |
| O M A R L E E | Apartment profile | Standard label |
| K I R A S T O N E | Household profile | Standard label |
| D E V I P A T E L | Subscription recipient | Standard label |
| M A Y A C R U Z | Office profile | Standard label |
| J U N O W E S T | Household profile | Standard label |
| P I A N G U Y E N | Apartment profile | Manual review |
| Z A R A M I L E S | Gift recipient | Standard label |

## Item Catalog Extract

Item codes follow the `ITM-<family>-<number>` convention. The family segment maps to the merchandising category, while the numeric segment maps to the warehouse item master. Subscription shipments may include one or more item codes, but the fixture below focuses on single-line replenishment orders.

| Item code | Category | Pick zone | Subscription cadence |
|---|---|---:|---|
| ITM-LENS-574 | Optical accessory | Z12 | Monthly |
| ITM-LENS-575 | Optical accessory | Z12 | Monthly |
| ITM-LENS-576 | Optical accessory | Z12 | Quarterly |
| ITM-LENS-577 | Optical accessory | Z12 | Monthly |
| ITM-LENS-578 | Optical accessory | Z12 | Monthly |
| ITM-LENS-579 | Optical accessory | Z12 | Quarterly |
| ITM-LENS-580 | Optical accessory | Z12 | Monthly |
| ITM-LENS-581 | Optical accessory | Z12 | Monthly |
| ITM-LENS-582 | Optical accessory | Z12 | Monthly |
| ITM-LENS-583 | Optical accessory | Z12 | Quarterly |
| ITM-LENS-584 | Optical accessory | Z12 | Monthly |
| ITM-LENS-585 | Optical accessory | Z12 | Monthly |
| ITM-LENS-586 | Optical accessory | Z12 | Quarterly |
| ITM-LENS-587 | Optical accessory | Z12 | Monthly |
| ITM-LENS-588 | Optical accessory | Z12 | Monthly |
| ITM-LENS-589 | Optical accessory | Z12 | Quarterly |

## Carton Count Reference

Carton counts are retained as plain numeric values in the order summary export. The values below represent historical or synthetic subscription shipment batch sizes used for reconciliation tests. Counts are intentionally close together to exercise parsing and validation logic.

| Box count | Batch type | Warehouse lane | Manifest status |
|---:|---|---|---|
| 286 | Subscription batch | Lane A | Closed |
| 287 | Subscription batch | Lane A | Closed |
| 288 | Subscription batch | Lane B | Closed |
| 289 | Subscription batch | Lane B | Closed |
| 290 | Subscription batch | Lane C | Closed |
| 291 | Subscription batch | Lane C | Closed |
| 292 | Subscription batch | Lane D | Closed |
| 293 | Subscription batch | Lane D | Closed |
| 294 | Subscription batch | Lane E | Closed |
| 295 | Subscription batch | Lane E | Closed |
| 296 | Subscription batch | Lane F | Closed |
| 297 | Subscription batch | Lane F | Closed |
| 298 | Subscription batch | Lane G | Closed |
| 299 | Subscription batch | Lane G | Closed |
| 300 | Subscription batch | Lane H | Closed |
| 301 | Subscription batch | Lane H | Closed |

## Monthly Charge Fixtures

Monthly charges are formatted with a leading dollar sign and two decimal places. These values are used in subscription billing summaries and shipment confirmation previews. Taxes, credits, and promotional adjustments are represented elsewhere.

| Monthly charge | Plan tier | Billing cycle | Invoice display |
|---:|---|---|---|
| $372.41 | Premium replenishment | Monthly | Enabled |
| $373.18 | Premium replenishment | Monthly | Enabled |
| $374.06 | Premium replenishment | Monthly | Enabled |
| $375.22 | Premium replenishment | Monthly | Enabled |
| $376.49 | Premium replenishment | Monthly | Enabled |
| $377.35 | Premium replenishment | Monthly | Enabled |
| $378.64 | Premium replenishment | Monthly | Enabled |
| $379.81 | Premium replenishment | Monthly | Enabled |
| $380.27 | Premium replenishment | Monthly | Enabled |
| $381.56 | Premium replenishment | Monthly | Enabled |
| $382.14 | Premium replenishment | Monthly | Enabled |
| $383.72 | Premium replenishment | Monthly | Enabled |
| $384.09 | Premium replenishment | Monthly | Enabled |
| $385.63 | Premium replenishment | Monthly | Enabled |
| $386.48 | Premium replenishment | Monthly | Enabled |
| $387.95 | Premium replenishment | Monthly | Enabled |

## Package Weight Bands

Package weights are recorded in pounds with one decimal place and the `lb` unit. The subscription shipment planner uses these values for cartonization checks, carrier rating fixtures, and exception reporting.

| Package weight | Carton class | Rating note | Dimensional review |
|---:|---|---|---|
| 11.9 lb | Medium carton | Standard | Not required |
| 12.0 lb | Medium carton | Standard | Not required |
| 12.1 lb | Medium carton | Standard | Not required |
| 12.2 lb | Medium carton | Standard | Not required |
| 12.3 lb | Medium carton | Standard | Not required |
| 12.4 lb | Medium carton | Standard | Not required |
| 12.5 lb | Medium carton | Standard | Not required |
| 12.6 lb | Medium carton | Standard | Not required |
| 12.7 lb | Medium carton | Standard | Not required |
| 12.8 lb | Medium carton | Standard | Not required |
| 12.9 lb | Medium carton | Standard | Not required |
| 13.0 lb | Medium carton | Standard | Not required |
| 13.1 lb | Medium carton | Standard | Not required |
| 13.2 lb | Medium carton | Standard | Not required |
| 13.3 lb | Medium carton | Standard | Not required |
| 13.4 lb | Medium carton | Standard | Not required |

## Delivery Window Fixtures

Delivery windows are stored as local-time ranges with timezone abbreviations. The format is used by customer service tooling, shipment confirmation previews, and carrier appointment reconciliation. Windows in this table are one hour long unless otherwise noted by the carrier appointment feed.

| Delivery window | Region | Appointment source | Customer display |
|---|---|---|---|
| 10:16 AM-11:16 AM MT | Mountain | Carrier appointment | Enabled |
| 10:31 AM-11:31 AM MT | Mountain | Carrier appointment | Enabled |
| 10:46 AM-11:46 AM MT | Mountain | Carrier appointment | Enabled |
| 11:01 AM-12:01 PM MT | Mountain | Carrier appointment | Enabled |
| 11:16 AM-12:16 PM MT | Mountain | Carrier appointment | Enabled |
| 11:31 AM-12:31 PM MT | Mountain | Carrier appointment | Enabled |
| 11:46 AM-12:46 PM MT | Mountain | Carrier appointment | Enabled |
| 12:01 PM-1:01 PM MT | Mountain | Carrier appointment | Enabled |
| 12:16 PM-1:16 PM MT | Mountain | Carrier appointment | Enabled |
| 12:31 PM-1:31 PM MT | Mountain | Carrier appointment | Enabled |
| 12:46 PM-1:46 PM MT | Mountain | Carrier appointment | Enabled |
| 1:01 PM-2:01 PM MT | Mountain | Carrier appointment | Enabled |
| 1:16 PM-2:16 PM MT | Mountain | Carrier appointment | Enabled |
| 1:31 PM-2:31 PM MT | Mountain | Carrier appointment | Enabled |
| 1:46 PM-2:46 PM MT | Mountain | Carrier appointment | Enabled |
| 2:01 PM-3:01 PM MT | Mountain | Carrier appointment | Enabled |

## Fixture Record Shape

Subscription shipment fixture records use the following fields when exported to JSON for tests and operational review:

```json
{
  "subscription_id": "sub_warehouse_fixture",
  "recipient_spelling": "A N I K A R A O",
  "item_code": "ITM-LENS-574",
  "carrier_method": "FDX-2D",
  "box_count": 286,
  "monthly_charge": "$372.41",
  "package_weight": "11.9 lb",
  "delivery_window": "10:16 AM-11:16 AM MT"
}
```

## Validation Notes

- Carrier method codes are treated as case-sensitive strings.
- Spelled recipient sequences preserve spaces between letters.
- Item codes retain the merchandising family segment and numeric suffix.
- Box counts are parsed as plain integers in exports and as strings in customer-facing summaries.
- Currency values retain two decimal places even when the cents value ends in zero.
- Package weights retain one decimal place and the `lb` unit.
- Delivery windows retain the hyphenated range and timezone abbreviation exactly as stored.
