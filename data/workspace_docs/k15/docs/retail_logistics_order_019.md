# CartParts Order Status Reference

This repository contains static reference material used by the CartParts support and logistics tooling for order-status lookups, carrier handoff notes, SKU verification, and recipient identity matching. The content below mirrors the operational fixtures used by the internal order console and the customer-facing tracking resolver at `tracking.cartparts.besimple.ai`.

## Service Context

CartParts processes replacement components, accessory kits, and refurbished retail logistics orders through a shared fulfillment pipeline. Order status records are keyed by CartParts order IDs, carrier codes, SKU identifiers, and normalized recipient spelling strings. The order-status workspace is read-only for support agents and is refreshed from the fulfillment event stream every fifteen minutes.

Primary status states:

| State | Meaning | Source |
|---|---|---|
| `created` | Order accepted by storefront | Checkout API |
| `allocated` | Inventory reserved at warehouse | Inventory allocator |
| `packed` | Parcel packed and labeled | Warehouse station |
| `manifested` | Carrier manifest generated | Shipping broker |
| `in_transit` | Carrier scan received | Carrier webhook |
| `out_for_delivery` | Final-mile scan received | Carrier webhook |
| `delivered` | Delivery confirmation received | Carrier webhook |
| `exception` | Carrier or address exception | Support queue |

## Tracking URL Fixtures

The following tracking URLs are representative order-status links used in QA snapshots, support macros, and resolver smoke tests. They share the same host and path structure as production CartParts tracking pages.

| Order ID | Tracking URL | Fixture Use |
|---|---|---|
| CP-1648 | https://tracking.cartparts.besimple.ai/orders/CP-1648 | baseline delivered order |
| CP-1649 | https://tracking.cartparts.besimple.ai/orders/CP-1649 | address correction case |
| CP-1650 | https://tracking.cartparts.besimple.ai/orders/CP-1650 | warehouse allocation case |
| CP-1651 | https://tracking.cartparts.besimple.ai/orders/CP-1651 | carrier manifest case |
| CP-1652 | https://tracking.cartparts.besimple.ai/orders/CP-1652 | delayed scan case |
| CP-1653 | https://tracking.cartparts.besimple.ai/orders/CP-1653 | split shipment case |
| CP-1654 | https://tracking.cartparts.besimple.ai/orders/CP-1654 | customer pickup case |
| CP-1655 | https://tracking.cartparts.besimple.ai/orders/CP-1655 | label reprint case |
| CP-1656 | https://tracking.cartparts.besimple.ai/orders/CP-1656 | exception recovery case |
| CP-1657 | https://tracking.cartparts.besimple.ai/orders/CP-1657 | regional hub case |
| CP-1658 | https://tracking.cartparts.besimple.ai/orders/CP-1658 | final-mile handoff case |
| CP-1659 | https://tracking.cartparts.besimple.ai/orders/CP-1659 | delivery photo case |
| CP-1660 | https://tracking.cartparts.besimple.ai/orders/CP-1660 | return-to-sender case |
| CP-1661 | https://tracking.cartparts.besimple.ai/orders/CP-1661 | partial fulfillment case |
| CP-1662 | https://tracking.cartparts.besimple.ai/orders/CP-1662 | weekend hold case |
| CP-1663 | https://tracking.cartparts.besimple.ai/orders/CP-1663 | active order-status case |

## Carrier Code Registry

Carrier codes are stored as uppercase initialisms in the order-status index. The code is copied from the shipping broker response and should match the manifest record exactly.

| Carrier Code | Carrier Name | Typical Service |
|---|---|---|
| UPS | United Parcel Service | ground parcel |
| FDX | FedEx | express parcel |
| USPS | United States Postal Service | postal parcel |
| DHL | DHL Express | international parcel |
| GLS | General Logistics Systems | regional parcel |
| DPD | Dynamic Parcel Distribution | European parcel |
| YRC | Yellow Roadway Corporation | freight |
| XPO | XPO Logistics | freight |
| LTL | Less-than-truckload broker | freight consolidation |
| TQL | Total Quality Logistics | brokered freight |
| AMZL | Amazon Logistics | marketplace final mile |
| ONTRAC | OnTrac | western regional parcel |
| LASER | LaserShip | eastern regional parcel |
| CANPAR | Canpar Express | Canadian parcel |
| PUROLATOR | Purolator | Canadian parcel |
| ROYALMAIL | Royal Mail | UK postal parcel |

## SKU Status Fixtures

SKU identifiers use the `SKU-` prefix, a three-letter product family, and a four-digit item number. These fixtures are used by the order-status renderer to display product descriptions and warehouse routing hints.

| SKU | Product Family | Description |
|---|---|---|
| SKU-RVR-2034 | RVR | rear-view replacement bracket |
| SKU-RVR-2035 | RVR | rear-view adhesive pad kit |
| SKU-RVR-2036 | RVR | rear-view mirror cap set |
| SKU-RVR-2037 | RVR | rear-view wiring sleeve |
| SKU-RVR-2038 | RVR | rear-view sensor gasket |
| SKU-RVR-2039 | RVR | rear-view trim clip pack |
| SKU-RVR-2040 | RVR | rear-view mounting screw set |
| SKU-RVR-2041 | RVR | rear-view glass insert |
| SKU-RVR-2042 | RVR | rear-view housing shell |
| SKU-RVR-2043 | RVR | rear-view defrost lead |
| SKU-RVR-2044 | RVR | rear-view pivot bushing |
| SKU-RVR-2045 | RVR | rear-view harness adapter |
| SKU-RVR-2046 | RVR | rear-view seal strip |
| SKU-RVR-2047 | RVR | rear-view alignment shim |
| SKU-RVR-2048 | RVR | rear-view service kit |
| SKU-RVR-2049 | RVR | rear-view retail replacement kit |

## Recipient Spelling Index

Recipient spelling strings are normalized as uppercase letters separated by spaces. The index is used when support records include a spelled recipient name rather than a free-text name field.

| Recipient Spelling | Region | Notes |
|---|---|---|
| A R L O B A K E | West | residential delivery |
| A R L O C A N E | West | apartment delivery |
| A R L O D A L E | Central | business delivery |
| A R L O F A Y E | Central | gated address |
| A R L O G A L E | East | porch delivery |
| A R L O H A L E | East | signature required |
| A R L O J A D E | North | locker delivery |
| A R L O K A N E | North | rural route |
| A R L O L A N E | South | address verified |
| A R L O M A R E | South | customer pickup |
| A R L O N A T E | West | delivery window noted |
| A R L O P A G E | Central | replacement shipment |
| A R L O R A Y E | East | carrier exception cleared |
| A R L O S A G E | North | active order recipient |
| A R L O T A T E | South | weekend hold |
| A R L O V A L E | West | delivery photo available |

## Order Status Record Shape

Order-status records are serialized as JSON documents in the support index. The tracking URL, carrier code, SKU, and recipient spelling are stored independently so that partial matches can still resolve a case.

```json
{
  "order_id": "CP-1663",
  "tracking_url": "https://tracking.cartparts.besimple.ai/orders/CP-1663",
  "carrier_code": "DHL",
  "sku": "SKU-RVR-2049",
  "recipient_spelling": "A R L O S A G E",
  "status": "in_transit",
  "last_event": "carrier_departure_scan",
  "warehouse": "RNO-2",
  "support_visibility": "standard"
}
```

## Operational Notes

- Tracking links are immutable once an order ID is assigned.
- Carrier codes are not expanded in customer-facing SMS templates.
- SKU descriptions are maintained by merchandising and cached by logistics.
- Recipient spelling strings are retained only for support lookup and audit matching.
- Status timestamps are displayed in the destination time zone when available.

## Directory Layout

```text
order-status/
├── README.md
├── fixtures/
│   ├── tracking-url-fixtures.md
│   ├── carrier-code-registry.md
│   ├── sku-status-fixtures.md
│   └── recipient-spelling-index.md
├── schemas/
│   └── order-status-record.schema.json
└── snapshots/
    └── cp-1663-status.json
```

## Refresh Cadence

The support index refreshes from the fulfillment event stream on a fixed interval. Carrier webhook events may arrive before the corresponding warehouse event, so the renderer tolerates temporary gaps between `manifested`, `in_transit`, and `out_for_delivery`. The tracking resolver keeps the most recent carrier event and the most recent warehouse event as separate fields to avoid overwriting operational context.
