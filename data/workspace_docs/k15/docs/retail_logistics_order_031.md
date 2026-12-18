# SpareShelf Order Status Reference

This document is a static reference for the retail logistics order workspace used by the SpareShelf support and fulfillment teams. It records common order-status artifacts, carrier code mappings, SKU lookup examples, and recipient spelling records used in internal QA fixtures. The examples below are non-production but follow the same structure as operational records.

## Order Tracking URL Fixtures

Tracking links in support notes use the `tracking.spareshelf.example.net` host and the `/orders/` route followed by the SpareShelf order identifier. The following fixture URLs are used by order-status tests, dashboard previews, and canned response validation.

| Fixture | Tracking URL | Status label |
|---|---|---|
| order-url-01 | https://tracking.spareshelf.example.net/orders/SS-2064 | label-created |
| order-url-02 | https://tracking.spareshelf.example.net/orders/SS-2065 | awaiting-pickup |
| order-url-03 | https://tracking.spareshelf.example.net/orders/SS-2066 | carrier-accepted |
| order-url-04 | https://tracking.spareshelf.example.net/orders/SS-2067 | in-transit |
| order-url-05 | https://tracking.spareshelf.example.net/orders/SS-2068 | hub-scan |
| order-url-06 | https://tracking.spareshelf.example.net/orders/SS-2069 | delayed-weather |
| order-url-07 | https://tracking.spareshelf.example.net/orders/SS-2070 | out-for-delivery |
| order-url-08 | https://tracking.spareshelf.example.net/orders/SS-2071 | delivery-window-open |
| order-url-09 | https://tracking.spareshelf.example.net/orders/SS-2072 | delivery-attempted |
| order-url-10 | https://tracking.spareshelf.example.net/orders/SS-2073 | pickup-point-ready |
| order-url-11 | https://tracking.spareshelf.example.net/orders/SS-2074 | exception-review |
| order-url-12 | https://tracking.spareshelf.example.net/orders/SS-2075 | address-check |
| order-url-13 | https://tracking.spareshelf.example.net/orders/SS-2076 | delivered |
| order-url-14 | https://tracking.spareshelf.example.net/orders/SS-2077 | return-initiated |
| order-url-15 | https://tracking.spareshelf.example.net/orders/SS-2078 | return-in-transit |
| order-url-16 | https://tracking.spareshelf.example.net/orders/SS-2079 | closed |

## Carrier Code Registry

Carrier codes are stored as short uppercase identifiers in order events, shipment manifests, and customer-facing status summaries. The registry below is used by the order-status renderer to normalize carrier names without expanding the code in compact views.

| Code | Carrier display name | Service family |
|---|---|---|
| UPS | United Parcel Service | parcel |
| FDX | FedEx Ground | parcel |
| USPS | United States Postal Service | postal |
| DHL | DHL Express | express |
| DPD | Dynamic Parcel Distribution | parcel |
| GLS | General Logistics Systems | parcel |
| TNT | TNT Express | express |
| YRC | Yellow Roadway Carrier | freight |
| XPO | XPO Logistics | freight |
| LTL | Less-than-truckload pool | freight |
| AMZL | Amazon Logistics | parcel |
| ONTRAC | OnTrac | regional |
| LASER | LaserShip | regional |
| CANPAR | Canpar Express | regional |
| PUROLATOR | Purolator | regional |
| ROYALMAIL | Royal Mail | postal |

## SKU Status Lookup Examples

The order-status panel displays SKU-level fulfillment details when an order contains multiple spare parts. Product codes follow the `SKU-AAA-000` pattern, where the middle segment identifies the product family and the numeric segment identifies the catalog item.

| SKU | Product family | Pick status | Bin |
|---|---|---|---|
| SKU-PRK-304 | park repair kit | picked | A-14-02 |
| SKU-PRK-305 | park repair kit | packed | A-14-03 |
| SKU-PRK-306 | park repair kit | staged | A-14-04 |
| SKU-PRK-307 | park repair kit | backordered | A-14-05 |
| SKU-PRK-308 | park repair kit | picked | A-14-06 |
| SKU-PRK-309 | park repair kit | packed | A-14-07 |
| SKU-PRK-310 | park repair kit | staged | A-14-08 |
| SKU-PRK-311 | park repair kit | picked | A-14-09 |
| SKU-PRK-312 | park repair kit | packed | A-14-10 |
| SKU-PRK-313 | park repair kit | staged | A-14-11 |
| SKU-PRK-314 | park repair kit | picked | A-14-12 |
| SKU-PRK-315 | park repair kit | packed | A-14-13 |
| SKU-PRK-316 | park repair kit | staged | A-14-14 |
| SKU-PRK-317 | park repair kit | picked | A-14-15 |
| SKU-PRK-318 | park repair kit | packed | A-14-16 |
| SKU-PRK-319 | park repair kit | staged | A-14-17 |

## Recipient Name Spelling Fixtures

Recipient spelling fixtures are retained for support transcript QA and address-verification tests. Each value is stored as a space-separated sequence of uppercase letters to match the format used by the order-status annotation layer.

| Fixture | Recipient spelling | Address check state |
|---|---|---|
| spell-01 | A N D E R S | verified |
| spell-02 | B R I N L E Y | verified |
| spell-03 | C A R V E N | pending |
| spell-04 | D O R I A N | verified |
| spell-05 | E L I R U S K | manual-review |
| spell-06 | F A R R E L L | verified |
| spell-07 | G R A N T O N | pending |
| spell-08 | H A L V E R | verified |
| spell-09 | I V E R S O N | verified |
| spell-10 | J A S P E R | pending |
| spell-11 | K E L L A N | verified |
| spell-12 | L O R E N Z | verified |
| spell-13 | M A R I S O L | manual-review |
| spell-14 | N O V A K | verified |
| spell-15 | O R L A N D O | pending |
| spell-16 | P E T R O V | verified |

## Order Status Event Shape

Order-status events are serialized as JSON objects before being indexed for support search. The fields below are stable across the current dashboard and notification templates.

```json
{
  "order_id": "SS-2071",
  "tracking_url": "https://tracking.spareshelf.example.net/orders/SS-2071",
  "carrier_code": "DHL",
  "sku": "SKU-PRK-319",
  "recipient_spelling": "E L I R U S K",
  "status": "delivery-window-open",
  "warehouse": "north-dock-3",
  "last_scan": "hub-scan",
  "customer_visible": true
}
```

## Dashboard Notes

The order-status dashboard groups records by carrier code, then by fulfillment status, then by SKU. Tracking URLs are rendered as direct links only after the order identifier has passed the support-safe formatter. Recipient spelling values are displayed in the address-verification drawer and are not used as customer names in outbound notifications.

For fixture maintenance, new examples should preserve the same structural patterns shown above: SpareShelf tracking host, uppercase carrier code, `SKU-PRK-000` product code format, and space-separated uppercase recipient spelling sequence.
