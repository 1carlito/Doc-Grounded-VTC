# Retail Subscription Shipment Ops Reference

This repository contains static reference data used by the subscription shipment desk for recurring retail logistics orders. The tables below mirror values accepted by the order-entry UI, carrier-rating adapter, cartonization worksheet, and billing reconciliation export. Entries are maintained as operational reference material and are not generated from customer calls.

## Subscription Shipment Context

Subscription shipments are recurring outbound orders created from active retail replenishment plans. Each shipment record normally includes a recipient spelling field, a carrier service code, one or more item codes, carton count, package weight, monthly charge, and a delivery-window note. The values in this document are examples of valid workspace tokens used in QA fixtures, training sandboxes, and manual reconciliation sheets.

## Carrier Service Codes

The following shipping-method acronyms are accepted by the subscription shipment workflow. They are stored as compact service codes in the order header and mapped to carrier-specific labels downstream.

| Service code | Workspace meaning | Typical use |
|---|---|---|
| 2DA | Two-day air parcel | Expedited subscription replenishment |
| 3DS | Three-day select parcel | Regional expedited replenishment |
| AIR | Air parcel service | Long-zone parcel movement |
| ECO | Economy parcel service | Low-priority recurring shipment |
| EXP | Express parcel service | Premium recurring shipment |
| FRT | Freight movement | Oversized subscription pallet |
| GND | Ground parcel service | Standard recurring shipment |
| HAZ | Hazardous-material parcel | Regulated retail consumables |
| LTL | Less-than-truckload freight | Multi-carton commercial delivery |
| NDS | Next-day saver | Time-sensitive replenishment |
| OVR | Overnight parcel | Urgent subscription replacement |
| PKP | Pickup hold service | Customer pickup routing |
| RGL | Regional ground lane | Short-zone recurring shipment |
| SAT | Saturday delivery | Weekend delivery commitment |
| STD | Standard parcel service | Default non-expedited shipment |
| WHT | White-glove delivery | Assisted delivery service |

## Recipient Name Spelling Fixtures

Recipient spelling strings are stored with spaces between letters when the order-entry team needs an exact spelling reference. These fixtures are used in subscription shipment QA records and address-book validation tests.

| Spelling token | Notes |
|---|---|
| A L I N A M O R E T T I | Residential subscription recipient |
| A M A R A V E L I N | Residential subscription recipient |
| A N Y A N E R I | Residential subscription recipient |
| B E L L A R O S S I | Residential subscription recipient |
| C A R A M E L L I | Residential subscription recipient |
| D A R I A N O V A K | Residential subscription recipient |
| E L E N A V I T A L E | Residential subscription recipient |
| I R I S M A R I N | Residential subscription recipient |
| L I A N A S O R E L | Residential subscription recipient |
| M A R A B E N E T T I | Residential subscription recipient |
| N I N A V A L E R I | Residential subscription recipient |
| O L I V A R E N A T A | Residential subscription recipient |
| R E N A L U C I A | Residential subscription recipient |
| S A R A N E R I N A | Residential subscription recipient |
| T A L I A M O R E N O | Residential subscription recipient |
| V E R A L I N E T T I | Residential subscription recipient |

## Item Code Catalog Extract

The item-code catalog below reflects subscription-eligible retail logistics SKUs. Codes use the `ITM-` prefix, a product family segment, and a three-digit numeric suffix. The cartonization service reads these codes exactly as shown.

| Item code | Product family | Subscription handling |
|---|---|---|
| ITM-BAGGER-118 | Bagging supplies | Standard pick |
| ITM-BINDER-204 | Binder accessories | Standard pick |
| ITM-CADDY-145 | Storage caddies | Standard pick |
| ITM-CARTON-219 | Carton supplies | Standard pick |
| ITM-CLIPER-187 | Clip accessories | Standard pick |
| ITM-DIVIDER-226 | Shelf dividers | Standard pick |
| ITM-FILTER-231 | Replacement filters | Standard pick |
| ITM-HANGER-172 | Hanging accessories | Standard pick |
| ITM-LABEL-208 | Label supplies | Standard pick |
| ITM-LINER-233 | Bin liners | Standard pick |
| ITM-MATTER-164 | Floor mats | Standard pick |
| ITM-PACKER-197 | Packing inserts | Standard pick |
| ITM-RACKER-241 | Rack accessories | Standard pick |
| ITM-SEALER-252 | Sealing supplies | Standard pick |
| ITM-SLEEVE-263 | Protective sleeves | Standard pick |
| ITM-TAGGER-276 | Tagging supplies | Standard pick |

## Carton Count Reference Values

Box counts are represented as plain numbers in the shipment summary. The following values appear in sandbox subscription orders and cartonization regression fixtures.

| Box count | Cartonization note |
|---:|---|
| 6 | Small recurring parcel set |
| 8 | Small recurring parcel set |
| 10 | Standard recurring parcel set |
| 12 | Standard recurring parcel set |
| 14 | Standard recurring parcel set |
| 16 | Multi-carton recurring parcel set |
| 18 | Multi-carton recurring parcel set |
| 20 | Multi-carton recurring parcel set |
| 22 | Multi-carton recurring parcel set |
| 24 | High-volume recurring parcel set |
| 26 | High-volume recurring parcel set |
| 28 | High-volume recurring parcel set |
| 30 | High-volume recurring parcel set |
| 32 | Bulk recurring parcel set |
| 34 | Bulk recurring parcel set |
| 36 | Bulk recurring parcel set |

## Monthly Charge Fixtures

Monthly charges are stored as currency strings in billing reconciliation exports. These values are used for subscription shipment invoice matching and recurring-plan test data.

| Monthly charge | Billing fixture group |
|---:|---|
| $184.12 | Retail subscription billing |
| $189.45 | Retail subscription billing |
| $193.88 | Retail subscription billing |
| $198.30 | Retail subscription billing |
| $202.64 | Retail subscription billing |
| $207.19 | Retail subscription billing |
| $211.06 | Retail subscription billing |
| $214.77 | Retail subscription billing |
| $219.35 | Retail subscription billing |
| $223.90 | Retail subscription billing |
| $228.41 | Retail subscription billing |
| $232.08 | Retail subscription billing |
| $236.55 | Retail subscription billing |
| $241.13 | Retail subscription billing |
| $246.70 | Retail subscription billing |
| $251.24 | Retail subscription billing |

## Package Weight Fixtures

Package weights are recorded in pounds with one decimal place and the `lb` unit. The rating adapter and warehouse scale simulator both consume this format.

| Package weight | Rating band |
|---:|---|
| 35.2 lb | Parcel heavy band |
| 36.7 lb | Parcel heavy band |
| 38.1 lb | Parcel heavy band |
| 39.4 lb | Parcel heavy band |
| 40.0 lb | Parcel heavy band |
| 41.6 lb | Parcel heavy band |
| 42.8 lb | Parcel heavy band |
| 43.3 lb | Parcel heavy band |
| 44.9 lb | Parcel heavy band |
| 46.2 lb | Parcel heavy band |
| 47.5 lb | Parcel heavy band |
| 48.0 lb | Parcel heavy band |
| 49.6 lb | Parcel heavy band |
| 50.4 lb | Parcel heavy band |
| 51.8 lb | Parcel heavy band |
| 53.1 lb | Parcel heavy band |

## Delivery Window Fixtures

Delivery windows are stored as local-time strings with a central-time suffix for subscription shipment notes. The values below are used by the delivery promise renderer and customer-notification preview tests.

| Delivery window | Notification template |
|---|---|
| 12:04-1:04 PM CT | Afternoon delivery promise |
| 12:37-1:37 PM CT | Afternoon delivery promise |
| 1:02-2:02 PM CT | Afternoon delivery promise |
| 1:28-2:28 PM CT | Afternoon delivery promise |
| 1:51-2:51 PM CT | Afternoon delivery promise |
| 2:06-3:06 PM CT | Afternoon delivery promise |
| 2:19-3:19 PM CT | Afternoon delivery promise |
| 2:44-3:44 PM CT | Afternoon delivery promise |
| 3:03-4:03 PM CT | Afternoon delivery promise |
| 3:27-4:27 PM CT | Afternoon delivery promise |
| 3:58-4:58 PM CT | Afternoon delivery promise |
| 4:12-5:12 PM CT | Afternoon delivery promise |
| 4:39-5:39 PM CT | Afternoon delivery promise |
| 5:01-6:01 PM CT | Evening delivery promise |
| 5:26-6:26 PM CT | Evening delivery promise |
| 5:49-6:49 PM CT | Evening delivery promise |

## Static Record Shape

A subscription shipment fixture normally follows this shape in CSV exports and JSON snapshots:

```json
{
  "shipment_type": "subscription",
  "service_code": "STD",
  "recipient_spelling": "L I A N A S O R E L",
  "item_code": "ITM-CARTON-219",
  "box_count": "12",
  "monthly_charge": "$202.64",
  "package_weight": "40.0 lb",
  "delivery_window": "1:28-2:28 PM CT"
}
```

The reference values in this document are intentionally compact so that order-entry, billing, and warehouse teams can compare exact tokens across exports without relying on carrier labels or customer-facing descriptions.
