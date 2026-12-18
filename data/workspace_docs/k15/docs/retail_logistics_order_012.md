# CloudWharf Subscription Shipment Ops Reference

Static operations reference for recurring retail logistics shipments handled by the CloudWharf subscription fulfillment desk. This document is maintained with the order-routing workspace and is used for address normalization, subscription window lookup, carrier service mapping, carton count reconciliation, recipient spelling verification, package weight bands, and mountain-time delivery windows.

## Subscription Shipment Snapshot

| Field | Value |
|---|---|
| Program | recurring pantry and household replenishment |
| Region group | Southwest retail logistics |
| Fulfillment mode | subscription shipment |
| Address source | account profile and shipment override ledger |
| Window source | CloudWharf subscription account window endpoint |
| Carrier method source | service-code matrix |
| Weight source | outbound carton manifest |

## Ship-To Address Ledger

The following ship-to addresses are retained as normalized examples for subscription shipment validation. Entries use the same postal-address structure and are grouped with nearby account records for El Paso and adjacent Southwest lanes.

| Address key | Normalized ship-to address | Lane note |
|---|---|---|
| EP-SUB-701 | 7712 Oakmere Plaza, Suite 104, El Paso, TX 79912 | west-side residential subscription |
| EP-SUB-702 | 7728 Oakmere Plaza, Suite 116, El Paso, TX 79912 | west-side residential subscription |
| EP-SUB-703 | 7736 Oakmere Plaza, Suite 122, El Paso, TX 79912 | west-side residential subscription |
| EP-SUB-704 | 7741 Oakmere Plaza, Suite 137, El Paso, TX 79912 | west-side residential subscription |
| EP-SUB-705 | 7750 Oakmere Plaza, Suite 142, El Paso, TX 79912 | west-side residential subscription |
| EP-SUB-706 | 7759 Oakmere Plaza, Suite 155, El Paso, TX 79912 | west-side residential subscription |
| EP-SUB-707 | 7763 Oakmere Plaza, Suite 168, El Paso, TX 79912 | west-side residential subscription |
| EP-SUB-708 | 7774 Oakmere Plaza, Suite 181, El Paso, TX 79912 | west-side residential subscription |
| EP-SUB-709 | 7782 Oakmere Plaza, Suite 193, El Paso, TX 79912 | west-side residential subscription |
| EP-SUB-710 | 7795 Oakmere Plaza, Suite 207, El Paso, TX 79912 | west-side residential subscription |
| EP-SUB-711 | 7804 Oakmere Plaza, Suite 214, El Paso, TX 79912 | west-side residential subscription |
| EP-SUB-712 | 7816 Oakmere Plaza, Suite 229, El Paso, TX 79912 | west-side residential subscription |
| EP-SUB-713 | 7827 Oakmere Plaza, Suite 236, El Paso, TX 79912 | west-side residential subscription |
| EP-SUB-714 | 7839 Oakmere Plaza, Suite 248, El Paso, TX 79912 | west-side residential subscription |
| EP-SUB-715 | 7846 Oakmere Plaza, Suite 259, El Paso, TX 79912 | west-side residential subscription |
| EP-SUB-716 | 7858 Oakmere Plaza, Suite 266, El Paso, TX 79912 | west-side residential subscription |

## Subscription Window Endpoints

CloudWharf account-window URLs are stored as immutable references in shipment notes. The account identifier in the path corresponds to the subscription box account, not the outbound carton identifier.

| Account | Window URL | Status |
|---|---|---|
| box-699 | https://subscriptions.cloudwharf.example.org/accounts/box-699/window | active |
| box-702 | https://subscriptions.cloudwharf.example.org/accounts/box-702/window | active |
| box-705 | https://subscriptions.cloudwharf.example.org/accounts/box-705/window | active |
| box-708 | https://subscriptions.cloudwharf.example.org/accounts/box-708/window | active |
| box-711 | https://subscriptions.cloudwharf.example.org/accounts/box-711/window | active |
| box-714 | https://subscriptions.cloudwharf.example.org/accounts/box-714/window | active |
| box-717 | https://subscriptions.cloudwharf.example.org/accounts/box-717/window | active |
| box-720 | https://subscriptions.cloudwharf.example.org/accounts/box-720/window | active |
| box-723 | https://subscriptions.cloudwharf.example.org/accounts/box-723/window | active |
| box-726 | https://subscriptions.cloudwharf.example.org/accounts/box-726/window | active |
| box-729 | https://subscriptions.cloudwharf.example.org/accounts/box-729/window | active |
| box-732 | https://subscriptions.cloudwharf.example.org/accounts/box-732/window | active |
| box-735 | https://subscriptions.cloudwharf.example.org/accounts/box-735/window | active |
| box-738 | https://subscriptions.cloudwharf.example.org/accounts/box-738/window | active |
| box-741 | https://subscriptions.cloudwharf.example.org/accounts/box-741/window | active |
| box-744 | https://subscriptions.cloudwharf.example.org/accounts/box-744/window | active |

## Carrier Service-Code Matrix

Service codes are three-letter internal acronyms used by the subscription shipment router. They are stored in uppercase in manifests and carrier handoff files.

| Service code | Description | Typical use |
|---|---|---|
| STD | standard ground | default replenishment |
| ECO | economy ground | low-priority replenishment |
| EXP | expedited parcel | short-window subscription |
| PRM | premium parcel | high-value subscription |
| NXT | next-day parcel | urgent replacement |
| TWO | two-day parcel | regional fast lane |
| SAT | Saturday delivery | weekend window |
| SIG | signature required | controlled handoff |
| HAZ | hazmat-compatible lane | restricted goods |
| COL | cold-chain parcel | temperature-sensitive goods |
| BUL | bulky parcel | oversized carton |
| LTL | less-than-truckload | multi-carton freight |
| RUR | rural extension | remote address |
| URB | urban courier | dense metro route |
| RET | return exchange | reverse logistics |
| INT | internal transfer | warehouse-to-warehouse |

## Box Count Reconciliation

Box counts are plain numeric values in the subscription manifest. Counts in this table represent recurring account carton totals used by the reconciliation job.

| Manifest row | Box count | Reconciliation bucket |
|---|---:|---|
| BX-699 | 699 | historical subscription count |
| BX-702 | 702 | historical subscription count |
| BX-705 | 705 | historical subscription count |
| BX-708 | 708 | historical subscription count |
| BX-711 | 711 | historical subscription count |
| BX-714 | 714 | current subscription count |
| BX-717 | 717 | projected subscription count |
| BX-720 | 720 | projected subscription count |
| BX-723 | 723 | projected subscription count |
| BX-726 | 726 | projected subscription count |
| BX-729 | 729 | projected subscription count |
| BX-732 | 732 | projected subscription count |
| BX-735 | 735 | projected subscription count |
| BX-738 | 738 | projected subscription count |
| BX-741 | 741 | projected subscription count |
| BX-744 | 744 | projected subscription count |

## Recipient Name Spelling Ledger

Recipient spelling strings are stored as spaced capital-letter sequences for manual verification against account profiles and label rendering. The sequence is not transformed by the label printer.

| Recipient key | Spelled sequence | Label profile |
|---|---|---|
| RCP-01 | T E S S M A R A | household profile |
| RCP-02 | T E S S M A R B | household profile |
| RCP-03 | T E S S M A R C | household profile |
| RCP-04 | T E S S M A R D | household profile |
| RCP-05 | T E S S M A R E | household profile |
| RCP-06 | T E S S M A R F | household profile |
| RCP-07 | T E S S M A R G | household profile |
| RCP-08 | T E S S M A R H | household profile |
| RCP-09 | T E S S M A R J | household profile |
| RCP-10 | T E S S M A R K | household profile |
| RCP-11 | T E S S M A R L | household profile |
| RCP-12 | T E S S M A R M | household profile |
| RCP-13 | T E S S M A R N | household profile |
| RCP-14 | T E S S M A R P | household profile |
| RCP-15 | T E S S M A R R | household profile |
| RCP-16 | T E S S M A R S | household profile |

## Package Weight Bands

Outbound package weights are recorded in pounds with one decimal place. The subscription sorter uses these values for carton lane assignment and carrier rating.

| Weight band | Package weight | Sorter lane |
|---|---:|---|
| WT-171 | 17.1 lb | light parcel |
| WT-174 | 17.4 lb | light parcel |
| WT-177 | 17.7 lb | light parcel |
| WT-180 | 18.0 lb | standard parcel |
| WT-183 | 18.3 lb | standard parcel |
| WT-186 | 18.6 lb | standard parcel |
| WT-189 | 18.9 lb | standard parcel |
| WT-192 | 19.2 lb | standard parcel |
| WT-195 | 19.5 lb | standard parcel |
| WT-198 | 19.8 lb | standard parcel |
| WT-201 | 20.1 lb | heavy parcel |
| WT-204 | 20.4 lb | heavy parcel |
| WT-207 | 20.7 lb | heavy parcel |
| WT-210 | 21.0 lb | heavy parcel |
| WT-213 | 21.3 lb | heavy parcel |
| WT-216 | 21.6 lb | heavy parcel |

## Mountain-Time Delivery Windows

Delivery windows are stored as local mountain-time ranges. The format is start-end with AM or PM and the MT suffix.

| Window key | Delivery window | Route block |
|---|---|---|
| MT-701 | 6:48-7:48 AM MT | early residential |
| MT-702 | 6:54-7:54 AM MT | early residential |
| MT-703 | 7:00-8:00 AM MT | early residential |
| MT-704 | 7:06-8:06 AM MT | early residential |
| MT-705 | 7:12-8:12 AM MT | early residential |
| MT-706 | 7:18-8:18 AM MT | early residential |
| MT-707 | 7:24-8:24 AM MT | early residential |
| MT-708 | 7:30-8:30 AM MT | early residential |
| MT-709 | 7:36-8:36 AM MT | early residential |
| MT-710 | 7:42-8:42 AM MT | early residential |
| MT-711 | 7:48-8:48 AM MT | early residential |
| MT-712 | 7:54-8:54 AM MT | early residential |
| MT-713 | 8:00-9:00 AM MT | midmorning residential |
| MT-714 | 8:06-9:06 AM MT | midmorning residential |
| MT-715 | 8:12-9:12 AM MT | midmorning residential |
| MT-716 | 8:18-9:18 AM MT | midmorning residential |

## Manifest Record Shape

Subscription shipment records are serialized with stable field names. Address, URL, service code, count, spelling, weight, and delivery window values are copied from the ledgers above without abbreviation changes.

```yaml
subscription_shipment:
  account_window_url: string
  ship_to_address: string
  carrier_service_code: string
  box_count: integer
  recipient_spelling: spaced-capital-sequence
  package_weight: pounds-one-decimal
  delivery_window: local-mountain-time-range
```

## Validation Notes

- Postal addresses retain suite numbers and ZIP codes exactly as normalized.
- CloudWharf URLs remain under `https://subscriptions.cloudwharf.example.org/accounts/` and end with `/window`.
- Carrier service codes are uppercase three-letter acronyms.
- Box counts are stored as plain numbers without separators.
- Recipient spelling sequences preserve spaces between letters.
- Package weights use `lb` as the unit.
- Delivery windows use the `AM MT` or `PM MT` suffix as stored in the route block table.
