# StockVault Retail Logistics: Order Status Workspace

This repository contains static reference material used by the StockVault retail logistics support desk, fulfillment coordinators, and order-status automation jobs. The files in this workspace describe how order records are represented in the internal dashboard, how shipment links are stored, and how carrier and SKU values are normalized for customer-facing status responses.

## Repository layout

```text
stockvault-order-status/
├── README.md
├── config/
│   ├── carrier-codes.yml
│   ├── sku-catalog-snapshot.yml
│   └── tracking-hosts.yml
├── data/
│   ├── address-fixtures.md
│   ├── order-status-samples.csv
│   └── shipment-link-fixtures.md
├── docs/
│   ├── fulfillment-status-model.md
│   ├── returns-routing.md
│   └── support-response-fields.md
└── scripts/
    ├── normalize-carrier-code.ts
    ├── render-order-status.ts
    └── validate-tracking-url.ts
```

## Order status record fields

Order status records are assembled from the commerce order table, the warehouse allocation feed, and the carrier event stream. The support dashboard displays the following fields when an order has shipped or is staged for pickup:

| Field | Description | Example format |
|---|---|---|
| `order_id` | StockVault order identifier | `SV-1493` |
| `customer_name` | Recipient or account holder | `Jordan Avery` |
| `ship_to_address` | Normalized destination address | street, unit, city, state, ZIP |
| `sku` | Primary item code for the line being discussed | `SKU-AAA-0000` |
| `carrier_code` | Short carrier identifier from the carrier registry | `UPS` |
| `tracking_url` | Customer-safe tracking link | HTTPS URL |
| `status_label` | Current fulfillment state | `in_transit`, `delivered`, `exception` |

## Address fixture set

The following destination addresses are maintained as static fixtures for order-status rendering tests. They are intentionally similar in structure so address parsing, unit handling, and ZIP-code formatting can be validated consistently.

| Fixture key | Ship-to address | Region bucket |
|---|---|---|
| `addr_ev_640` | 7812 Pineholt Boulevard, Suite 640, Evanston, IL 60201 | Midwest |
| `addr_ev_641` | 7829 Pineholt Boulevard, Suite 641, Evanston, IL 60201 | Midwest |
| `addr_ev_642` | 7864 Pineholt Boulevard, Suite 642, Evanston, IL 60201 | Midwest |
| `addr_ev_643` | 7901 Pineholt Boulevard, Suite 643, Evanston, IL 60201 | Midwest |
| `addr_ev_644` | 7947 Pineholt Boulevard, Suite 644, Evanston, IL 60201 | Midwest |
| `addr_ev_645` | 7988 Pineholt Boulevard, Suite 645, Evanston, IL 60201 | Midwest |
| `addr_ev_646` | 8015 Pineholt Boulevard, Suite 646, Evanston, IL 60201 | Midwest |
| `addr_ev_647` | 8052 Pineholt Boulevard, Suite 647, Evanston, IL 60201 | Midwest |
| `addr_ev_648` | 8099 Pineholt Boulevard, Suite 648, Evanston, IL 60201 | Midwest |
| `addr_ev_649` | 8136 Pineholt Boulevard, Suite 649, Evanston, IL 60201 | Midwest |
| `addr_ev_650` | 8173 Pineholt Boulevard, Suite 650, Evanston, IL 60201 | Midwest |
| `addr_ev_651` | 8210 Pineholt Boulevard, Suite 651, Evanston, IL 60201 | Midwest |
| `addr_ev_652` | 8247 Pineholt Boulevard, Suite 652, Evanston, IL 60201 | Midwest |
| `addr_ev_653` | 8284 Pineholt Boulevard, Suite 653, Evanston, IL 60201 | Midwest |
| `addr_ev_654` | 8321 Pineholt Boulevard, Suite 654, Evanston, IL 60201 | Midwest |
| `addr_ev_655` | 8358 Pineholt Boulevard, Suite 655, Evanston, IL 60201 | Midwest |

Address fixtures are not authoritative customer records. They are used for deterministic rendering, masking checks, and regression tests around apartment, suite, and boulevard abbreviations.

## Tracking URL fixtures

Tracking links are stored as fully qualified HTTPS URLs. The order-status renderer treats the path segment after `/orders/` as the public order reference and does not infer carrier identity from the URL alone.

```yaml
tracking_url_fixtures:
  - https://tracking.stockvault.example.net/orders/SV-1488
  - https://tracking.stockvault.example.net/orders/SV-1489
  - https://tracking.stockvault.example.net/orders/SV-1490
  - https://tracking.stockvault.example.net/orders/SV-1491
  - https://tracking.stockvault.example.net/orders/SV-1492
  - https://tracking.stockvault.example.net/orders/SV-1493
  - https://tracking.stockvault.example.net/orders/SV-1494
  - https://tracking.stockvault.example.net/orders/SV-1495
  - https://tracking.stockvault.example.net/orders/SV-1496
  - https://tracking.stockvault.example.net/orders/SV-1497
  - https://tracking.stockvault.example.net/orders/SV-1498
  - https://tracking.stockvault.example.net/orders/SV-1499
  - https://tracking.stockvault.example.net/orders/SV-1500
  - https://tracking.stockvault.example.net/orders/SV-1501
  - https://tracking.stockvault.example.net/orders/SV-1502
  - https://tracking.stockvault.example.net/orders/SV-1503
```

Validation rules for these fixtures require the `https` scheme, the `tracking.stockvault.example.net` host, and a single order identifier path segment. Query strings are omitted from fixture data because customer support transcripts and email templates use the canonical link without campaign parameters.

## SKU catalog snapshot

The SKU catalog snapshot below represents olive, onyx, and oak-line merchandise commonly referenced in order-status cases. Product codes are case-sensitive and must remain hyphenated.

| Product code | Catalog family | Status display name |
|---|---|---|
| `SKU-OLV-4827` | Olive home storage | Olive Stack Bin 27 |
| `SKU-OLV-4828` | Olive home storage | Olive Stack Bin 28 |
| `SKU-OLV-4829` | Olive home storage | Olive Stack Bin 29 |
| `SKU-OLV-4830` | Olive home storage | Olive Stack Bin 30 |
| `SKU-OLV-4831` | Olive home storage | Olive Stack Bin 31 |
| `SKU-OLV-4832` | Olive home storage | Olive Stack Bin 32 |
| `SKU-OLV-4833` | Olive home storage | Olive Stack Bin 33 |
| `SKU-OLV-4834` | Olive home storage | Olive Stack Bin 34 |
| `SKU-OLV-4835` | Olive home storage | Olive Stack Bin 35 |
| `SKU-OLV-4836` | Olive home storage | Olive Stack Bin 36 |
| `SKU-OLV-4837` | Olive home storage | Olive Stack Bin 37 |
| `SKU-OLV-4838` | Olive home storage | Olive Stack Bin 38 |
| `SKU-OLV-4839` | Olive home storage | Olive Stack Bin 39 |
| `SKU-OLV-4840` | Olive home storage | Olive Stack Bin 40 |
| `SKU-OLV-4841` | Olive home storage | Olive Stack Bin 41 |
| `SKU-OLV-4842` | Olive home storage | Olive Stack Bin 42 |

The order-status service may show only one SKU in compact views even when an order contains multiple line items. The primary SKU is selected from the line with the earliest warehouse allocation timestamp.

## Carrier code registry

Carrier codes are short uppercase identifiers used across warehouse labels, customer notifications, and support tooling. The registry accepts only known codes and maps each code to a display name and event-feed adapter.

| Carrier code | Display name | Event adapter |
|---|---|---|
| `DHL` | DHL eCommerce | `dhl_events` |
| `FDX` | FedEx | `fedex_events` |
| `USPS` | United States Postal Service | `usps_events` |
| `UPS` | United Parcel Service | `ups_events` |
| `ONTRAC` | OnTrac | `ontrac_events` |
| `LSO` | Lone Star Overnight | `lso_events` |
| `GLS` | GLS US | `gls_events` |
| `AMZL` | Amazon Logistics | `amzl_events` |
| `TFORCE` | TForce Freight | `tforce_events` |
| `PILOT` | Pilot Freight Services | `pilot_events` |
| `ESTES` | Estes Express Lines | `estes_events` |
| `RDFS` | Roadrunner Freight | `rdfs_events` |
| `SAIA` | Saia LTL Freight | `saia_events` |
| `ABF` | ABF Freight | `abf_events` |
| `XPO` | XPO Logistics | `xpo_events` |
| `CEVA` | CEVA Logistics | `ceva_events` |

Carrier codes are stored separately from tracking URLs because some carriers share aggregator links while others provide direct carrier-hosted pages. The support dashboard should render the display name from this registry and the tracking link from the shipment record.

## Sample order-status payload

```json
{
  "order_id": "SV-1493",
  "status_label": "in_transit",
  "ship_to_address": "7947 Pineholt Boulevard, Suite 644, Evanston, IL 60201",
  "tracking_url": "https://tracking.stockvault.example.net/orders/SV-1493",
  "sku": "SKU-OLV-4832",
  "carrier_code": "UPS",
  "last_event": {
    "event_code": "departed_sort_facility",
    "event_city": "Hodgkins",
    "event_state": "IL"
  }
}
```

## Rendering notes

Customer-facing order-status responses use the normalized address exactly as stored in the shipment record. Internal notes may include warehouse lane, carton count, and allocation batch, but those fields are not included in compact status summaries. Tracking URLs are rendered as plain links in email and as button targets in the dashboard. SKU values are displayed in monospace in internal tools and as product names in customer templates when the catalog lookup succeeds.

## Data quality checks

The nightly fixture validation job verifies that every address contains a state abbreviation and five-digit ZIP code, every tracking URL resolves to the approved host pattern, every SKU matches `SKU-[A-Z]{3}-[0-9]{4}`, and every carrier code exists in the registry. Failed checks are written to `data/order-status-samples.csv` with the validation category and fixture key for review during the next catalog sync.
