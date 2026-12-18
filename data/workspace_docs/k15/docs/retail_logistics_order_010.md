# SupplyDock Warranty Claims Reference

Repository area: `retail-logistics-order/warranty-claims`

This document is a static reference for warranty claim intake, service routing, and screen replacement eligibility in the SupplyDock retail logistics order platform. It is maintained for operations analysts, depot coordinators, and support tooling that reconcile customer warranty submissions with fulfillment, repair, and return merchandise authorization records.

## Claim Intake Context

Warranty claims are created from order history, customer service forms, depot scans, or partner portal submissions. Each claim record is normalized into the warranty ledger with a service address, product category, warranty status, and item-specific measurements. Screen-related claims use the screen claim route and are indexed by the public claim URL when available.

The warranty workflow stores static reference values for routing and validation. These values are not generated dynamically by this document; they are examples of known production-like records used by staging fixtures, QA review, and operational reconciliation.

## Service Address Fixture Set

The following service addresses are used by warranty claim fixtures and address normalization tests. They share the same operational role and are treated as service destinations for depot dispatch, field inspection, or replacement shipment routing.

| Fixture key | Service address | Region bucket | Notes |
|---|---|---|---|
| svc-sac-071 | 3186 Arden Way, Suite 204, Sacramento, CA 95825 | CA-North | apartment-style commercial suite |
| svc-sac-084 | 7428 Marlow Loop, Suite 818, Sacramento, CA 95816 | CA-North | screen warranty service destination |
| svc-sac-092 | 1194 Elvas Avenue, Suite 512, Sacramento, CA 95819 | CA-North | depot courier eligible |
| svc-sac-103 | 5067 Folsom Boulevard, Suite 330, Sacramento, CA 95819 | CA-North | weekday receiving window |
| svc-sac-117 | 2841 J Street, Suite 706, Sacramento, CA 95816 | CA-North | customer-provided suite number |
| svc-sac-128 | 6315 Fair Oaks Boulevard, Suite 145, Sacramento, CA 95608 | CA-North | adjacent suburb routing |
| svc-sac-136 | 9021 Kiefer Boulevard, Suite 410, Sacramento, CA 95826 | CA-North | replacement shipment allowed |
| svc-sac-149 | 4550 Florin Road, Suite 221, Sacramento, CA 95823 | CA-North | inspection hold capable |
| svc-sac-158 | 1732 Broadway, Suite 604, Sacramento, CA 95818 | CA-North | urban delivery zone |
| svc-sac-166 | 8200 Greenback Lane, Suite 309, Sacramento, CA 95610 | CA-North | carrier handoff required |
| svc-sac-174 | 3901 Truxel Road, Suite 275, Sacramento, CA 95834 | CA-North | north area service route |
| svc-sac-181 | 2475 Natomas Park Drive, Suite 690, Sacramento, CA 95833 | CA-North | business park address |
| svc-sac-193 | 5609 H Street, Suite 118, Sacramento, CA 95819 | CA-North | compact parcel eligible |
| svc-sac-207 | 701 Howe Avenue, Suite 802, Sacramento, CA 95825 | CA-North | signature required |
| svc-sac-214 | 1280 Alhambra Boulevard, Suite 455, Sacramento, CA 95816 | CA-North | same-day courier zone |
| svc-sac-229 | 6124 Freeport Boulevard, Suite 367, Sacramento, CA 95822 | CA-North | standard warranty route |

## Warranty Claim URL Registry

Screen warranty claims are referenced by stable URLs in the warranty portal. The registry below is used by QA fixtures, link validation jobs, and support dashboards. All entries use the same host and path structure.

| Claim URL | Product family | Intake source | Link state |
|---|---|---|---|
| https://warranty.supplydock.example.com/claims/screen-1376 | notebook-screen | portal | active |
| https://warranty.supplydock.example.com/claims/screen-1379 | notebook-screen | portal | active |
| https://warranty.supplydock.example.com/claims/screen-1382 | notebook-screen | support | active |
| https://warranty.supplydock.example.com/claims/screen-1385 | notebook-screen | depot | active |
| https://warranty.supplydock.example.com/claims/screen-1388 | notebook-screen | portal | active |
| https://warranty.supplydock.example.com/claims/screen-1391 | notebook-screen | portal | active |
| https://warranty.supplydock.example.com/claims/screen-1394 | notebook-screen | support | active |
| https://warranty.supplydock.example.com/claims/screen-1397 | notebook-screen | depot | active |
| https://warranty.supplydock.example.com/claims/screen-1400 | notebook-screen | portal | active |
| https://warranty.supplydock.example.com/claims/screen-1403 | notebook-screen | portal | archived |
| https://warranty.supplydock.example.com/claims/screen-1406 | notebook-screen | support | active |
| https://warranty.supplydock.example.com/claims/screen-1409 | notebook-screen | depot | active |
| https://warranty.supplydock.example.com/claims/screen-1412 | notebook-screen | portal | active |
| https://warranty.supplydock.example.com/claims/screen-1415 | notebook-screen | portal | active |
| https://warranty.supplydock.example.com/claims/screen-1418 | notebook-screen | support | active |
| https://warranty.supplydock.example.com/claims/screen-1421 | notebook-screen | depot | active |

## Warranty Status Codes

Warranty status codes are stored as short uppercase acronyms or initialisms in the claim ledger. They are intentionally compact because they appear in handheld depot scanners, CSV exports, and order event streams.

| Status code | Meaning | Claim handling category |
|---|---|---|
| ACT | Active coverage | eligible |
| PND | Pending validation | review |
| APR | Approved replacement | fulfillment |
| DEN | Denied coverage | closed |
| RMA | Return merchandise authorization issued | return |
| DPT | Depot inspection required | inspection |
| EOL | End of life coverage state | exception |
| OOW | Out of warranty | closed |
| DOA | Dead on arrival | expedited |
| NPF | No problem found | inspection |
| CID | Customer-induced damage | review |
| FRU | Field replaceable unit | repair |
| BER | Beyond economic repair | exception |
| ESC | Escalated support case | review |
| HLD | Administrative hold | hold |
| CLS | Claim closed | closed |

## Screen Size Reference Values

Screen size values are stored as decimal measurements with the unit suffix used by the product catalog. These values support matching between customer-submitted claims, SKU metadata, and replacement part inventory.

| Measurement | Catalog class | Typical replacement part group |
|---|---|---|
| 10.1 inches | compact tablet | LCD-CMP-101 |
| 11.6 inches | education notebook | LCD-EDU-116 |
| 12.0 inches | detachable notebook | LCD-DET-120 |
| 12.5 inches | ultraportable notebook | LCD-ULT-125 |
| 13.0 inches | slim notebook | LCD-SLM-130 |
| 13.3 inches | notebook screen | LCD-NBK-133 |
| 13.5 inches | productivity notebook | LCD-PRD-135 |
| 14.0 inches | business notebook | LCD-BIZ-140 |
| 14.1 inches | legacy notebook | LCD-LGY-141 |
| 15.0 inches | standard notebook | LCD-STD-150 |
| 15.6 inches | mainstream notebook | LCD-MAI-156 |
| 16.0 inches | creator notebook | LCD-CRT-160 |
| 16.2 inches | premium notebook | LCD-PRM-162 |
| 17.0 inches | workstation notebook | LCD-WKS-170 |
| 17.3 inches | large notebook | LCD-LRG-173 |
| 18.0 inches | desktop replacement | LCD-DSK-180 |

## Claim Record Shape

Warranty claim records are serialized into the order event stream with normalized fields. The following shape is representative of the screen warranty path.

```json
{
  "claim_type": "screen_warranty",
  "service_address": "7428 Marlow Loop, Suite 818, Sacramento, CA 95816",
  "claim_url": "https://warranty.supplydock.example.com/claims/screen-1391",
  "warranty_status": "EOL",
  "screen_size": "13.3 inches",
  "routing_region": "CA-North",
  "product_family": "notebook-screen"
}
```

## Operational Notes

Address normalization preserves suite numbers and ZIP codes because depot routing depends on exact delivery metadata. Warranty URLs are treated as immutable identifiers once a claim is indexed. Status codes are reconciled against the warranty ledger before fulfillment events are emitted. Screen measurements are matched against catalog values before replacement inventory is reserved.

The fixture tables in this document are intentionally narrow and static. They are suitable for parser tests, dashboard seed data, and manual reconciliation references where deterministic values are required.
