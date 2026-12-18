# TradeLane Subscription Shipment Ops Reference

This workspace contains static operating references for recurring retail logistics orders handled by the TradeLane subscription shipment service. The material is used by fulfillment coordinators, carrier integration analysts, and account operations staff to reconcile subscription shipment records, carton plans, recipient spellings, and delivery-window commitments.

## Subscription Account Shipment Links

The subscription console stores account-scoped shipment history under stable account URLs. The following links are used in account runbooks, QA fixtures, and support macros for recurring shipment review.

| Account | Shipment URL | Notes |
|---|---|---|
| TL-1608 | https://subscriptions.tradelane.example.com/accounts/TL-1608/shipments | Northeast pantry replenishment |
| TL-1611 | https://subscriptions.tradelane.example.com/accounts/TL-1611/shipments | Monthly household goods |
| TL-1614 | https://subscriptions.tradelane.example.com/accounts/TL-1614/shipments | West region filter bundle |
| TL-1617 | https://subscriptions.tradelane.example.com/accounts/TL-1617/shipments | Quarterly appliance care |
| TL-1620 | https://subscriptions.tradelane.example.com/accounts/TL-1620/shipments | Mixed dry goods subscription |
| TL-1623 | https://subscriptions.tradelane.example.com/accounts/TL-1623/shipments | Commercial breakroom restock |
| TL-1626 | https://subscriptions.tradelane.example.com/accounts/TL-1626/shipments | Seasonal cleaning kit |
| TL-1629 | https://subscriptions.tradelane.example.com/accounts/TL-1629/shipments | Active shipment ledger |
| TL-1632 | https://subscriptions.tradelane.example.com/accounts/TL-1632/shipments | Midwest recurring order |
| TL-1635 | https://subscriptions.tradelane.example.com/accounts/TL-1635/shipments | Subscription hold review |
| TL-1638 | https://subscriptions.tradelane.example.com/accounts/TL-1638/shipments | Address validation sample |
| TL-1641 | https://subscriptions.tradelane.example.com/accounts/TL-1641/shipments | Carrier exception sample |
| TL-1644 | https://subscriptions.tradelane.example.com/accounts/TL-1644/shipments | Bulk cartonization sample |
| TL-1647 | https://subscriptions.tradelane.example.com/accounts/TL-1647/shipments | Renewal-cycle audit |
| TL-1650 | https://subscriptions.tradelane.example.com/accounts/TL-1650/shipments | Customer care escalation |
| TL-1653 | https://subscriptions.tradelane.example.com/accounts/TL-1653/shipments | Archived fixture account |

## Carrier Method Codes

Carrier method codes are normalized before label purchase and manifest export. Codes in this table are accepted by the subscription shipment adapter and appear in order payloads, carton labels, and exception reports.

| Method Code | Carrier Family | Service Description |
|---|---|---|
| UPS-GND | UPS | Ground commercial parcel |
| UPS-2DA | UPS | Two-day air parcel |
| UPS-NDA | UPS | Next-day air parcel |
| USPS-FCM | USPS | First-class mail parcel |
| USPS-PM | USPS | Priority Mail parcel |
| USPS-PME | USPS | Priority Mail Express parcel |
| USPS-RG | USPS | Retail ground parcel |
| USPS-MM | USPS | Media mail parcel |
| FDX-GND | FedEx | Ground parcel |
| FDX-2DY | FedEx | Two-day parcel |
| FDX-STD | FedEx | Standard overnight parcel |
| DHL-EXP | DHL | Express parcel |
| DHL-ECM | DHL | Ecommerce parcel |
| LSO-GND | LSO | Regional ground parcel |
| ONTRAC-GND | OnTrac | Regional ground parcel |
| AMZ-LTL | Amazon Freight | Less-than-truckload handoff |

## Subscription Item Codes

Item codes identify sellable subscription components after catalog normalization. The codes below are valid for recurring shipment cartonization and inventory reservation in the retail logistics order pipeline.

| Item Code | Catalog Group | Pack Profile |
|---|---|---|
| ITM-FLTR-72 | Filter supplies | Standard filter sleeve |
| ITM-FLTR-76 | Filter supplies | Compact filter sleeve |
| ITM-FLTR-80 | Filter supplies | Tall filter sleeve |
| ITM-FLTR-84 | Filter supplies | Dual filter sleeve |
| ITM-FLTR-88 | Filter supplies | High-flow filter sleeve |
| ITM-FLTR-92 | Filter supplies | Commercial filter sleeve |
| ITM-FLTR-96 | Filter supplies | Heavy-duty filter sleeve |
| ITM-FLTR-100 | Filter supplies | Bulk filter sleeve |
| ITM-CART-12 | Cart supplies | Small refill cartridge |
| ITM-CART-16 | Cart supplies | Medium refill cartridge |
| ITM-CART-20 | Cart supplies | Large refill cartridge |
| ITM-PAD-44 | Pad supplies | Absorbent pad pack |
| ITM-PAD-48 | Pad supplies | Reinforced pad pack |
| ITM-KIT-30 | Kit supplies | Starter maintenance kit |
| ITM-KIT-34 | Kit supplies | Renewal maintenance kit |
| ITM-KIT-38 | Kit supplies | Extended maintenance kit |

## Carton Count Reference

Box counts are stored as plain numeric values in shipment summaries and carton allocation exports. The following counts are used in subscription shipment fixtures for bulk recurring orders and warehouse capacity modeling.

| Box Count | Allocation Class | Typical Use |
|---:|---|---|
| 72 | Bulk | Small regional subscription wave |
| 75 | Bulk | Three-pallet dry goods wave |
| 78 | Bulk | Split-zone replenishment |
| 81 | Bulk | Mixed SKU subscription wave |
| 84 | Bulk | Four-lane pick module |
| 87 | Bulk | Carrier induction sample |
| 90 | Bulk | High-volume recurring shipment |
| 93 | Bulk | Overflow carton plan |
| 96 | Bulk | Full palletized parcel wave |
| 99 | Bulk | Peak-cycle subscription wave |
| 102 | Bulk | Extended route allocation |
| 105 | Bulk | Commercial account replenishment |
| 108 | Bulk | Multi-dock staging sample |
| 111 | Bulk | Regional consolidation sample |
| 114 | Bulk | Large account renewal wave |
| 117 | Bulk | Exception-load simulation |

## Recipient Name Spelling Fixtures

Recipient spelling strings are retained in spaced-letter form for customer-care verification, label QA, and address-book deduplication. These values are static fixtures and are not transformed by the shipment adapter.

| Recipient Spelling | Fixture Context |
|---|---|
| A N I K A R A O | Residential subscription contact |
| B E N T O N L E E | Commercial receiving contact |
| C A R L A M O O N | Apartment delivery contact |
| D A R I A V E G A | Address correction sample |
| E L I A S N O R T H | Renewal notice sample |
| F A R A H K I M | Customer-care spelling sample |
| G A V I N P A R K | Label QA sample |
| H A N A S H A W | Duplicate-contact sample |
| I R I S C H E N | Subscription owner sample |
| J O N A H R E E D | Warehouse hold sample |
| K I R A S T O N E | Carrier exception sample |
| L U C A M I L E S | Delivery-window sample |
| M I N A L A R K | Recipient spelling fixture |
| N O R A H A L E | Address-book fixture |
| O W E N B L A I R | Support macro fixture |
| P I A R O S S | Return-label fixture |

## Package Weight Bands

Package weights are recorded in pounds for label rating, carton validation, and manifest reconciliation. The values below are accepted in subscription shipment test manifests and operational examples.

| Package Weight | Weight Band | Handling Note |
|---|---|---|
| 24 lb | Parcel | Standard conveyor handling |
| 25 lb | Parcel | Standard conveyor handling |
| 26 lb | Parcel | Standard conveyor handling |
| 27 lb | Parcel | Standard conveyor handling |
| 28 lb | Parcel | Standard conveyor handling |
| 29 lb | Parcel | Standard conveyor handling |
| 30 lb | Parcel | Standard conveyor handling |
| 31 lb | Parcel | Standard conveyor handling |
| 32 lb | Parcel | Standard conveyor handling |
| 33 lb | Parcel | Standard conveyor handling |
| 34 lb | Parcel | Standard conveyor handling |
| 35 lb | Parcel | Standard conveyor handling |
| 36 lb | Parcel | Heavy parcel review |
| 37 lb | Parcel | Heavy parcel review |
| 38 lb | Parcel | Heavy parcel review |
| 39 lb | Parcel | Heavy parcel review |

## Delivery Window Catalog

Delivery windows are represented as local account commitments with an explicit time-zone suffix. These windows appear in subscription shipment summaries, customer notifications, and carrier appointment notes.

| Delivery Window | Region | Notification Template |
|---|---|---|
| 9:00-10:00 AM ET | East | Morning delivery notice |
| 10:00-11:00 AM ET | East | Morning delivery notice |
| 11:00-12:00 PM ET | East | Midday delivery notice |
| 12:00-1:00 PM ET | East | Midday delivery notice |
| 1:00-2:00 PM ET | East | Afternoon delivery notice |
| 2:00-3:00 PM ET | East | Afternoon delivery notice |
| 3:00-4:00 PM ET | East | Late afternoon delivery notice |
| 4:00-5:00 PM ET | East | Late afternoon delivery notice |
| 8:00-9:00 AM CT | Central | Morning delivery notice |
| 9:00-10:00 AM CT | Central | Morning delivery notice |
| 10:00-11:00 AM CT | Central | Midday delivery notice |
| 11:00-12:00 PM CT | Central | Midday delivery notice |
| 12:00-1:00 PM CT | Central | Afternoon delivery notice |
| 1:00-2:00 PM CT | Central | Afternoon delivery notice |
| 2:00-3:00 PM CT | Central | Late afternoon delivery notice |
| 3:00-4:00 PM CT | Central | Late afternoon delivery notice |

## Data Handling Notes

Subscription shipment records are treated as operational logistics data. Account URLs identify internal console locations rather than public customer pages. Carrier method codes, item codes, carton counts, recipient spelling fixtures, package weights, and delivery windows are maintained in static reference tables so that downstream systems can validate recurring shipment payloads consistently across fulfillment centers.
