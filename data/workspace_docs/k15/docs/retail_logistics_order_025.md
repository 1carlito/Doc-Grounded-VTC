# Trailmarker Order Status Reference

This workspace contains static reference material used by the retail logistics support desk for order-status lookups, carrier handoff notes, and customer-facing tracking summaries. The records below are representative of the order-status cache exported from the fulfillment coordinator and are retained for reconciliation with warehouse events, carrier scans, and customer service case notes.

## Service Context

Trailmarker routes order events from the storefront, warehouse management system, and carrier webhooks into a single status timeline. Support tooling reads from the order-status cache and renders a tracking link, carrier code, SKU list, and recipient spelling field for each shipment. The cache is not the source of truth for payment or inventory; it is a support-facing snapshot used for delivery status explanations.

Primary status categories:

- `created`: order accepted by storefront and awaiting allocation
- `allocated`: inventory reserved at a fulfillment node
- `packed`: carton sealed and label generated
- `carrier_handoff`: parcel transferred to carrier
- `in_transit`: carrier scan received after handoff
- `out_for_delivery`: final-mile scan received
- `delivered`: delivery confirmation received
- `exception`: carrier or address issue requiring review

## Tracking URL Registry

The following tracking URLs are stored in the order-status cache for recent Trailmarker shipments. Each URL follows the same host and order-token format and is suitable for display in the support console.

| Order token | Tracking URL | Status |
|---|---|---|
| TM-1849 | https://tracking.trailmarker.example.com/orders/TM-1849 | delivered |
| TM-1850 | https://tracking.trailmarker.example.com/orders/TM-1850 | in_transit |
| TM-1851 | https://tracking.trailmarker.example.com/orders/TM-1851 | carrier_handoff |
| TM-1852 | https://tracking.trailmarker.example.com/orders/TM-1852 | delivered |
| TM-1853 | https://tracking.trailmarker.example.com/orders/TM-1853 | exception |
| TM-1854 | https://tracking.trailmarker.example.com/orders/TM-1854 | packed |
| TM-1855 | https://tracking.trailmarker.example.com/orders/TM-1855 | out_for_delivery |
| TM-1856 | https://tracking.trailmarker.example.com/orders/TM-1856 | in_transit |
| TM-1857 | https://tracking.trailmarker.example.com/orders/TM-1857 | delivered |
| TM-1858 | https://tracking.trailmarker.example.com/orders/TM-1858 | allocated |
| TM-1859 | https://tracking.trailmarker.example.com/orders/TM-1859 | carrier_handoff |
| TM-1860 | https://tracking.trailmarker.example.com/orders/TM-1860 | in_transit |
| TM-1861 | https://tracking.trailmarker.example.com/orders/TM-1861 | delivered |
| TM-1862 | https://tracking.trailmarker.example.com/orders/TM-1862 | exception |
| TM-1863 | https://tracking.trailmarker.example.com/orders/TM-1863 | packed |
| TM-1867 | https://tracking.trailmarker.example.com/orders/TM-1867 | in_transit |

## Carrier Code Reference

Carrier codes are normalized before display in the support console. The code column is intentionally short because it is also used in label manifests, webhook routing, and customer notification templates.

| Carrier code | Carrier name | Typical service family |
|---|---|---|
| UPS | United Parcel Service | ground and expedited parcel |
| USPS | United States Postal Service | postal parcel and mailbox delivery |
| FEDEX | Federal Express | ground and express parcel |
| DHL | DHL Express | international express |
| ONTRAC | OnTrac | regional parcel |
| LASERSHIP | LaserShip | regional parcel |
| CANPAR | Canpar Express | Canadian parcel |
| PUROLATOR | Purolator | Canadian parcel |
| ROYALMAIL | Royal Mail | United Kingdom postal parcel |
| EVRI | Evri | United Kingdom parcel |
| DPD | Dynamic Parcel Distribution | European parcel |
| GLS | General Logistics Systems | European parcel |
| ARAMEX | Aramex | international parcel |
| SFEXPRESS | SF Express | Asia-Pacific parcel |
| AUPOST | Australia Post | Australian postal parcel |
| POSTNL | PostNL | Netherlands postal parcel |

## SKU Snapshot

The SKU snapshot lists product codes commonly present in order-status records. Product codes are copied from the catalog export and are not edited in the support console. A single order may contain multiple SKUs, but the status cache stores the primary SKU for quick identification.

| Product code | Catalog description | Fulfillment handling |
|---|---|---|
| SKU-DV2-1580 | Trailmarker daypack graphite | standard carton |
| SKU-DV2-1581 | Trailmarker daypack moss | standard carton |
| SKU-DV2-1582 | Trailmarker daypack clay | standard carton |
| SKU-DV2-1583 | Trailmarker daypack navy | standard carton |
| SKU-DV2-1584 | Trailmarker daypack sand | standard carton |
| SKU-DV2-1585 | Trailmarker daypack black | standard carton |
| SKU-DV2-1586 | Trailmarker daypack rust | standard carton |
| SKU-DV2-1587 | Trailmarker daypack slate | standard carton |
| SKU-DV2-1588 | Trailmarker daypack pine | standard carton |
| SKU-DV2-1589 | Trailmarker daypack ochre | standard carton |
| SKU-DV2-1590 | Trailmarker daypack teal | standard carton |
| SKU-DV2-1591 | Trailmarker daypack plum | standard carton |
| SKU-DV2-1592 | Trailmarker daypack ivory | standard carton |
| SKU-DV2-1593 | Trailmarker daypack ember | standard carton |
| SKU-DV2-1594 | Trailmarker daypack cobalt | standard carton |
| SKU-DV2-1595 | Trailmarker daypack alpine | standard carton |

## Recipient Spelling Field

Recipient spelling values are stored as spaced uppercase character sequences when a support case requires exact name confirmation. These values are used only for identity matching and address review notes; they are not substituted into shipping labels unless the address correction workflow approves the change.

| Case key | Recipient spelling | Address review state |
|---|---|---|
| RS-4401 | A L I N A M A R S H | verified |
| RS-4402 | B R E N T K E L L Y | verified |
| RS-4403 | C O R A V O S S | pending_review |
| RS-4404 | D A R A N I X O N | verified |
| RS-4405 | E L I A S R O W E | verified |
| RS-4406 | F I O N A P A R K | pending_review |
| RS-4407 | G R A N T H A L E | verified |
| RS-4408 | H A N A L E E | verified |
| RS-4409 | I R I S S T O N E | exception |
| RS-4410 | J U N E C A R T E R | verified |
| RS-4411 | K I R A B L A I R | verified |
| RS-4412 | L E O N A M E S | pending_review |
| RS-4413 | M A R A Q U I N N | verified |
| RS-4414 | N O R A V A L E | verified |
| RS-4415 | O W E N P R I C E | verified |
| RS-4416 | P I A S L O A N | exception |

## Order Status Cache Example

```json
{
  "order_token": "TM-1867",
  "tracking_url": "https://tracking.trailmarker.example.com/orders/TM-1867",
  "carrier_code": "USPS",
  "primary_sku": "SKU-DV2-1595",
  "recipient_spelling": "C O R A V O S S",
  "status": "in_transit",
  "last_event": {
    "event_type": "carrier_scan",
    "event_code": "ARRIVAL_AT_UNIT",
    "event_time_utc": "2026-12-06T18:42:11Z"
  }
}
```

## Event Mapping Notes

Carrier webhook events are mapped into Trailmarker status categories by the ingestion service. Postal carriers may emit multiple facility scans before a final-mile event appears. Regional carriers may skip intermediate scans and move directly from handoff to out-for-delivery. The support console displays the most recent normalized status and preserves the raw carrier event in the audit drawer.

Common mappings:

| Raw event family | Normalized status | Display behavior |
|---|---|---|
| label_created | packed | label generated, awaiting pickup |
| pickup_confirmed | carrier_handoff | carrier has possession |
| origin_scan | in_transit | first carrier facility scan |
| facility_arrival | in_transit | parcel moving through network |
| destination_arrival | in_transit | parcel near destination |
| delivery_route | out_for_delivery | final-mile route scan |
| delivery_confirmed | delivered | delivery complete |
| address_issue | exception | address review required |
| weather_delay | exception | carrier delay notice |

## Data Retention

Order-status cache rows are retained for ninety days after delivery confirmation or one hundred twenty days after the most recent exception event. Tracking URLs remain visible in archived support cases, but live carrier polling stops after the retention window. Recipient spelling fields are purged from the searchable index when the associated case is closed and the retention job completes.

## Operational Ownership

- Fulfillment systems own SKU and carton metadata.
- Carrier integrations own webhook ingestion and raw event storage.
- Support operations own recipient spelling notes and address review states.
- Customer notifications consume normalized status, carrier code, and tracking URL fields from the cache.

This document is maintained as a static reference for order-status fixtures and support-console field conventions.
