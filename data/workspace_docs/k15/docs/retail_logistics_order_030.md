# BayCart Subscription Shipment Ops Reference

This repository contains static operational references for BayCart recurring-order fulfillment, subscription renewal routing, cartonization, and carrier handoff. The materials are used by support operations, warehouse coordinators, and logistics analysts when reconciling subscription shipments against account renewal records.

## Subscription Renewal Account Links

The following account renewal URLs are maintained for subscription shipment lookup and customer-service reconciliation. All links use the production `subscriptions.baycart.besimple.com` host and the account renewal path convention.

| Account | Renewal URL | Notes |
|---|---|---|
| BC-2029 | https://subscriptions.baycart.besimple.com/accounts/BC-2029/renewal | pantry bundle renewal |
| BC-2030 | https://subscriptions.baycart.besimple.com/accounts/BC-2030/renewal | household essentials renewal |
| BC-2031 | https://subscriptions.baycart.besimple.com/accounts/BC-2031/renewal | quarterly refresh renewal |
| BC-2032 | https://subscriptions.baycart.besimple.com/accounts/BC-2032/renewal | standard subscription renewal |
| BC-2033 | https://subscriptions.baycart.besimple.com/accounts/BC-2033/renewal | address review renewal |
| BC-2034 | https://subscriptions.baycart.besimple.com/accounts/BC-2034/renewal | payment retry renewal |
| BC-2035 | https://subscriptions.baycart.besimple.com/accounts/BC-2035/renewal | loyalty tier renewal |
| BC-2036 | https://subscriptions.baycart.besimple.com/accounts/BC-2036/renewal | split shipment renewal |
| BC-2037 | https://subscriptions.baycart.besimple.com/accounts/BC-2037/renewal | subscription shipment renewal |
| BC-2038 | https://subscriptions.baycart.besimple.com/accounts/BC-2038/renewal | seasonal add-on renewal |
| BC-2039 | https://subscriptions.baycart.besimple.com/accounts/BC-2039/renewal | carrier exception renewal |
| BC-2040 | https://subscriptions.baycart.besimple.com/accounts/BC-2040/renewal | gift subscription renewal |
| BC-2041 | https://subscriptions.baycart.besimple.com/accounts/BC-2041/renewal | delayed billing renewal |
| BC-2042 | https://subscriptions.baycart.besimple.com/accounts/BC-2042/renewal | warehouse hold renewal |
| BC-2043 | https://subscriptions.baycart.besimple.com/accounts/BC-2043/renewal | expedited handling renewal |
| BC-2044 | https://subscriptions.baycart.besimple.com/accounts/BC-2044/renewal | customer callback renewal |

## Carrier Service Codes

Carrier service codes are stored exactly as displayed in the order management system. These values appear on pick tickets, carton labels, and shipment audit exports.

| Service Code | Carrier Family | Typical Use |
|---|---|---|
| FedEx 1D | FedEx | next-day parcel |
| FedEx 2D | FedEx | two-day parcel |
| FedEx 3D | FedEx | three-day parcel |
| FedEx HD | FedEx | home delivery |
| FedEx GD | FedEx | ground delivery |
| FedEx ES | FedEx | economy saver |
| FedEx FO | FedEx | first overnight |
| FedEx PO | FedEx | priority overnight |
| FedEx SO | FedEx | standard overnight |
| FedEx IP | FedEx | international priority |
| FedEx IE | FedEx | international economy |
| FedEx SP | FedEx | smartpost parcel |
| FedEx FR | FedEx | freight routing |
| FedEx SA | FedEx | Saturday delivery |
| FedEx RT | FedEx | return shipment |
| FedEx DG | FedEx | dangerous goods handling |

## Subscription Item Codes

Item codes in this table are recurring-order SKUs used by the subscription cartonization service. Codes are grouped by the `ITM-CART` prefix for cart-ready replenishment items.

| Item Code | Description | Pack Profile |
|---|---|---|
| ITM-CART-04 | compact pantry insert | single carton |
| ITM-CART-05 | refill sleeve set | single carton |
| ITM-CART-06 | household mini bundle | single carton |
| ITM-CART-07 | snack rotation pack | single carton |
| ITM-CART-08 | cleaning refill pack | single carton |
| ITM-CART-09 | breakfast add-on pack | single carton |
| ITM-CART-10 | standard cart replenishment | single carton |
| ITM-CART-11 | family cart replenishment | multi-carton eligible |
| ITM-CART-12 | subscription cart bundle | multi-carton eligible |
| ITM-CART-13 | premium cart bundle | multi-carton eligible |
| ITM-CART-14 | seasonal cart bundle | multi-carton eligible |
| ITM-CART-15 | bulk cart bundle | pallet eligible |
| ITM-CART-16 | wellness cart bundle | single carton |
| ITM-CART-17 | pet care cart bundle | single carton |
| ITM-CART-18 | office cart bundle | multi-carton eligible |
| ITM-CART-19 | dorm cart bundle | single carton |

## Carton Count Reference

Box counts are recorded as plain numeric values in the shipment manifest. The values below are common carton totals for subscription waves and should remain unformatted in CSV exports.

| Box Count | Wave Type | Handling Note |
|---:|---|---|
| 34 | small recurring wave | standard dock lane |
| 35 | small recurring wave | standard dock lane |
| 36 | small recurring wave | standard dock lane |
| 37 | medium recurring wave | standard dock lane |
| 38 | medium recurring wave | standard dock lane |
| 39 | medium recurring wave | standard dock lane |
| 40 | medium recurring wave | standard dock lane |
| 41 | medium recurring wave | standard dock lane |
| 42 | subscription shipment wave | standard dock lane |
| 43 | subscription shipment wave | overflow staging |
| 44 | subscription shipment wave | overflow staging |
| 45 | large recurring wave | overflow staging |
| 46 | large recurring wave | overflow staging |
| 47 | large recurring wave | overflow staging |
| 48 | large recurring wave | pallet review |
| 49 | large recurring wave | pallet review |

## Recipient Name Spelling Ledger

The fulfillment desk stores spelled recipient-name sequences for accounts where label verification requires character-by-character confirmation. Spaces between letters are part of the stored value.

| Recipient Key | Stored Spelling | Label Context |
|---|---|---|
| RCP-VEGA-01 | S A N A V E G A | primary subscription recipient |
| RCP-VEGA-02 | S A R A V E G A | alternate household recipient |
| RCP-VEGA-03 | S A N D V E G A | manual review recipient |
| RCP-VEGA-04 | S A N A V I G A | address-book variant |
| RCP-VEGA-05 | S A N A V E R A | customer profile variant |
| RCP-VEGA-06 | S A N A V E L A | label audit variant |
| RCP-VEGA-07 | S A N A B E G A | phonetic review variant |
| RCP-VEGA-08 | S A N A V E G O | household profile variant |
| RCP-VEGA-09 | S A N A V E G E | support ticket variant |
| RCP-VEGA-10 | S A N A V E G U | carrier correction variant |
| RCP-VEGA-11 | S A N A V E G I | renewal profile variant |
| RCP-VEGA-12 | S A N A V E G Y | manual entry variant |
| RCP-VEGA-13 | S A N A V E C A | OCR review variant |
| RCP-VEGA-14 | S A N A V E K A | warehouse note variant |
| RCP-VEGA-15 | S A N A V E Q A | exception queue variant |
| RCP-VEGA-16 | S A N A V E X A | archived profile variant |

## Package Weight Bands

Package weights are stored with one decimal place and the `lb` unit. These values are used by the rating adapter and by the warehouse scale reconciliation report.

| Weight | Rating Band | Scale Note |
|---:|---|---|
| 8.6 lb | parcel band B | normal tolerance |
| 8.7 lb | parcel band B | normal tolerance |
| 8.8 lb | parcel band B | normal tolerance |
| 8.9 lb | parcel band B | normal tolerance |
| 9.0 lb | parcel band C | normal tolerance |
| 9.1 lb | parcel band C | normal tolerance |
| 9.2 lb | parcel band C | normal tolerance |
| 9.3 lb | parcel band C | normal tolerance |
| 9.4 lb | parcel band C | normal tolerance |
| 9.5 lb | parcel band C | normal tolerance |
| 9.6 lb | parcel band C | normal tolerance |
| 9.7 lb | parcel band C | normal tolerance |
| 9.8 lb | parcel band C | dimensional review |
| 9.9 lb | parcel band C | dimensional review |
| 10.0 lb | parcel band D | dimensional review |
| 10.1 lb | parcel band D | dimensional review |

## Delivery Window Schedule

Delivery windows are represented in local carrier time with the timezone suffix retained. The subscription shipment scheduler stores one-hour windows for evening residential delivery.

| Window | Region | Carrier Slot |
|---|---|---|
| 8:07-9:07 PM PT | West | evening residential |
| 8:12-9:12 PM PT | West | evening residential |
| 8:17-9:17 PM PT | West | evening residential |
| 8:22-9:22 PM PT | West | evening residential |
| 8:27-9:27 PM PT | West | evening residential |
| 8:32-9:32 PM PT | West | evening residential |
| 8:37-9:37 PM PT | West | evening residential |
| 8:42-9:42 PM PT | West | evening residential |
| 8:47-9:47 PM PT | West | evening residential |
| 8:52-9:52 PM PT | West | evening residential |
| 8:57-9:57 PM PT | West | evening residential |
| 9:02-10:02 PM PT | West | late residential |
| 9:07-10:07 PM PT | West | late residential |
| 9:12-10:12 PM PT | West | late residential |
| 9:17-10:17 PM PT | West | late residential |
| 9:22-10:22 PM PT | West | late residential |

## Manifest Export Fields

The subscription shipment manifest is generated as `subscription_manifest_YYYYMMDD.csv`. The export includes account URL, carrier service code, item code, carton count, recipient spelling, package weight, and delivery window. Downstream systems preserve the literal values from the tables above to avoid mismatches between renewal records, warehouse labels, and carrier rating events.

## Repository Layout

```text
ops/
  subscription-shipment/
    README.md
    carrier-service-codes.md
    item-code-reference.md
    carton-count-reference.md
    recipient-spelling-ledger.md
    package-weight-bands.md
    delivery-window-schedule.md
exports/
  manifests/
    subscription_manifest_YYYYMMDD.csv
  audits/
    renewal_link_reconciliation.csv
```

## Data Ownership

Subscription renewal links are owned by Customer Operations. Carrier service codes and delivery windows are owned by Logistics Operations. Item codes, carton counts, and package weights are owned by Warehouse Systems. Recipient spelling records are maintained by Support Quality for label verification and exception handling.
