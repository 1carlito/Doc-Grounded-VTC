# Fairtrail Subscription Shipment Ops Reference

This workspace contains static operating references for recurring retail logistics orders handled by Fairtrail. The subscription shipment flow covers customer contact records, ship-to normalization, billing subscription links, carton counts, carrier service codes, recipient spelling notes, delivery windows, and fulfillment exception terminology used by support and warehouse teams.

## Repository Layout

```text
fairtrail-subscription-ops/
├── README.md
├── config/
│   ├── carrier-service-codes.md
│   ├── delivery-windows.md
│   └── exception-taxonomy.md
├── data/
│   ├── subscriber-contact-roster.md
│   ├── ship-to-address-book.md
│   ├── subscription-links.md
│   └── carton-count-ledger.md
└── runbooks/
    ├── recurring-box-release.md
    ├── address-hold-review.md
    └── exception-reconciliation.md
```

## Subscriber Contact Roster

The following phone numbers are maintained for subscription shipment support callbacks, delivery coordination, and account verification. Numbers are formatted consistently for CRM import and carrier note synchronization.

| Contact key | Phone number | Usage note |
|---|---:|---|
| SUB-PHN-201 | 617-555-0102 | Boston metro subscription callback |
| SUB-PHN-202 | 617-555-0184 | Alternate household contact |
| SUB-PHN-203 | 413-555-0116 | Western Massachusetts delivery note |
| SUB-PHN-204 | 413-555-0198 | Address confirmation queue |
| SUB-PHN-205 | 508-555-0133 | Coastal route exception contact |
| SUB-PHN-206 | 508-555-0179 | Weekend delivery coordination |
| SUB-PHN-207 | 678-555-0147 | Subscriber phone on recurring box profile |
| SUB-PHN-208 | 678-555-0191 | Secondary mobile on billing profile |
| SUB-PHN-209 | 781-555-0125 | Gift subscription sender contact |
| SUB-PHN-210 | 781-555-0168 | Apartment access callback |
| SUB-PHN-211 | 857-555-0109 | SMS notification enrollment |
| SUB-PHN-212 | 857-555-0182 | Failed delivery follow-up |
| SUB-PHN-213 | 978-555-0144 | Rural route confirmation |
| SUB-PHN-214 | 978-555-0196 | Cold-pack delivery alert |
| SUB-PHN-215 | 339-555-0117 | Subscription pause verification |
| SUB-PHN-216 | 339-555-0163 | Carrier escalation contact |

## Ship-To Address Book

Ship-to addresses are stored as single-line postal strings for label generation. Unit identifiers are preserved exactly as entered after validation against the address normalization service.

| Address key | Postal address | Label status |
|---|---|---|
| ADDR-441 | 6728 Ivyford Street, Unit L2, Amherst, MA 01002 | validated |
| ADDR-442 | 6730 Ivyford Street, Unit L3, Amherst, MA 01002 | validated |
| ADDR-443 | 6732 Ivyford Street, Unit K4, Amherst, MA 01002 | validated |
| ADDR-444 | 6734 Ivyford Street, Unit L1, Amherst, MA 01002 | validated |
| ADDR-445 | 6736 Ivyford Street, Unit L4, Amherst, MA 01002 | validated |
| ADDR-446 | 6738 Ivyford Street, Unit M4, Amherst, MA 01002 | validated |
| ADDR-447 | 6740 Ivyford Street, Unit L5, Amherst, MA 01002 | validated |
| ADDR-448 | 6742 Ivyford Street, Unit J4, Amherst, MA 01002 | validated |
| ADDR-449 | 6736 Iveyford Street, Unit L4, Amherst, MA 01002 | spelling review |
| ADDR-450 | 6736 Ivy Ford Street, Unit L4, Amherst, MA 01002 | street-token review |
| ADDR-451 | 6736 Ivyford Street, Apt L4, Amherst, MA 01002 | unit alias |
| ADDR-452 | 6736 Ivyford Street, Unit 14, Amherst, MA 01002 | unit ambiguity |
| ADDR-453 | 6736 Ivyford Street, Unit L4, Amherst, MA 01003 | ZIP review |
| ADDR-454 | 6736 Ivyford Avenue, Unit L4, Amherst, MA 01002 | street-type review |
| ADDR-455 | 6736 Ivyford Street, Unit L4, Hadley, MA 01035 | city review |
| ADDR-456 | 6736 Ivyford Street, Unit L4B, Amherst, MA 01002 | unit suffix review |

## Billing Subscription Links

Subscription URLs are used by support tooling to inspect current box cadence, payment state, and shipment release eligibility. Links below share the same billing host and subscription path convention.

| Subscription key | URL | State |
|---|---|---|
| BOX-431 | https://billing.fairtrail.example.net/subscriptions/box-431/current | active |
| BOX-432 | https://billing.fairtrail.example.net/subscriptions/box-432/current | active |
| BOX-433 | https://billing.fairtrail.example.net/subscriptions/box-433/current | paused |
| BOX-434 | https://billing.fairtrail.example.net/subscriptions/box-434/current | active |
| BOX-435 | https://billing.fairtrail.example.net/subscriptions/box-435/current | payment-review |
| BOX-436 | https://billing.fairtrail.example.net/subscriptions/box-436/current | active |
| BOX-437 | https://billing.fairtrail.example.net/subscriptions/box-437/current | active |
| BOX-438 | https://billing.fairtrail.example.net/subscriptions/box-438/current | active |
| BOX-439 | https://billing.fairtrail.example.net/subscriptions/box-439/current | address-hold |
| BOX-440 | https://billing.fairtrail.example.net/subscriptions/box-440/current | active |
| BOX-441 | https://billing.fairtrail.example.net/subscriptions/box-441/current | active |
| BOX-442 | https://billing.fairtrail.example.net/subscriptions/box-442/current | paused |
| BOX-443 | https://billing.fairtrail.example.net/subscriptions/box-443/current | active |
| BOX-444 | https://billing.fairtrail.example.net/subscriptions/box-444/current | active |
| BOX-445 | https://billing.fairtrail.example.net/subscriptions/box-445/current | renewal-review |
| BOX-446 | https://billing.fairtrail.example.net/subscriptions/box-446/current | active |

## Carton Count Ledger

Carton counts represent the number of subscription boxes released in a batch or assigned to a route segment. Counts are stored as plain numeric values for warehouse dashboards.

| Batch code | Box count | Context |
|---|---:|---|
| CTN-A31 | 31 | north dock staging |
| CTN-A32 | 32 | north dock staging |
| CTN-A33 | 33 | cold-pack insert run |
| CTN-A34 | 34 | dry goods replenishment |
| CTN-A35 | 35 | label reprint group |
| CTN-A36 | 36 | carrier manifest subset |
| CTN-A37 | 37 | route split review |
| CTN-A38 | 38 | subscription shipment batch |
| CTN-A39 | 39 | overflow pallet |
| CTN-A40 | 40 | evening release wave |
| CTN-A41 | 41 | delayed pick completion |
| CTN-A42 | 42 | gift-box add-on group |
| CTN-A43 | 43 | address-hold cleared group |
| CTN-A44 | 44 | regional sort lane |
| CTN-A45 | 45 | final scan reconciliation |
| CTN-A46 | 46 | next-day staging |

## Carrier Service Codes

Carrier service codes are stored as short acronyms or initialisms. These values appear on labels, manifests, and shipment audit exports.

| Service code | Description | Typical use |
|---|---|---|
| GND | Ground residential | standard subscription boxes |
| HDG | Home delivery ground | residential-only lanes |
| 2DA | Two-day air | expedited subscription shipment |
| NDA | Next-day air | urgent replacement box |
| SDA | Saturday delivery air | weekend delivery commitment |
| ECO | Economy parcel | low-priority dry goods |
| EXP | Express parcel | premium delivery tier |
| LTL | Less-than-truckload | bulk replenishment |
| FTL | Full truckload | warehouse transfer |
| CPU | Customer pickup | local pickup exception |
| DDU | Destination delivery unit | postal injection |
| DDP | Delivered duty paid | cross-border prepaid |
| INT | International parcel | non-domestic subscription |
| RMA | Return merchandise authorization | return label flow |
| HAZ | Hazardous material | restricted insert handling |
| SIG | Signature required | high-value shipment |

## Recipient Name Spelling Notes

Recipient spelling sequences are retained for accounts where the printed name has been corrected manually. Spaces between letters are intentional and preserved for support search.

| Name key | Spelled sequence | Note |
|---|---|---|
| NAME-701 | Y A N I S A G E | recipient spelling on active profile |
| NAME-702 | Y A N I S A G A | prior typo variant |
| NAME-703 | Y A N I S A G I | phonetic variant |
| NAME-704 | Y A N I S S A G E | doubled-letter variant |
| NAME-705 | Y A N E S A G E | vowel variant |
| NAME-706 | Y A N I S A J E | consonant variant |
| NAME-707 | Y A N I S A G H E | inserted-letter variant |
| NAME-708 | Y A N I S A G E E | trailing-letter variant |
| NAME-709 | Y A N I S A G | truncated variant |
| NAME-710 | Y A N I S A G E R | suffix variant |
| NAME-711 | Y A N I S A K E | hard-consonant variant |
| NAME-712 | Y A N I Z A G E | voiced-consonant variant |
| NAME-713 | Y A N I S A C E | soft-consonant variant |
| NAME-714 | Y A N I S A G U E | inserted-vowel variant |
| NAME-715 | Y A N I S A G O | final-vowel variant |
| NAME-716 | Y A N I S A G Y | final-letter variant |

## Delivery Window Registry

Delivery windows are recorded in local carrier time with timezone suffixes. The registry supports customer-facing notifications and internal route planning.

| Window key | Delivery window | Route note |
|---|---|---|
| WIN-901 | 3:39-4:39 PM PT | early afternoon route |
| WIN-902 | 3:49-4:49 PM PT | early afternoon route |
| WIN-903 | 3:59-4:59 PM PT | pre-commute route |
| WIN-904 | 4:09-5:09 PM PT | subscription delivery window |
| WIN-905 | 4:19-5:19 PM PT | residential route |
| WIN-906 | 4:29-5:29 PM PT | residential route |
| WIN-907 | 4:39-5:39 PM PT | late afternoon route |
| WIN-908 | 4:49-5:49 PM PT | late afternoon route |
| WIN-909 | 4:59-5:59 PM PT | evening transition |
| WIN-910 | 5:09-6:09 PM PT | evening route |
| WIN-911 | 5:19-6:19 PM PT | evening route |
| WIN-912 | 5:29-6:29 PM PT | evening route |
| WIN-913 | 5:39-6:39 PM PT | late delivery route |
| WIN-914 | 5:49-6:49 PM PT | late delivery route |
| WIN-915 | 5:59-6:59 PM PT | final residential route |
| WIN-916 | 6:09-7:09 PM PT | final residential route |

## Fulfillment Exception Taxonomy

Exception terms are normalized for warehouse scans, carrier events, and support case tagging. Terms are lowercase unless they contain a proper noun or system code.

| Exception code | Domain term | Definition |
|---|---|---|
| EXC-301 | address validation hold | label blocked by address review |
| EXC-302 | carrier manifest mismatch | manifest count differs from scan count |
| EXC-303 | cold-pack depletion | temperature insert unavailable |
| EXC-304 | damaged carton intercept | carton removed before carrier handoff |
| EXC-305 | duplicate label suppression | duplicate label prevented from printing |
| EXC-306 | inventory short pick | item unavailable during pick wave |
| EXC-307 | last-mile exception scan | carrier event after final-mile handoff |
| EXC-308 | late trailer arrival | inbound trailer missed processing cutoff |
| EXC-309 | misroute recovery scan | parcel redirected after sort error |
| EXC-310 | payment authorization hold | billing state blocks release |
| EXC-311 | route capacity overflow | route segment exceeds planned capacity |
| EXC-312 | subscription cadence conflict | shipment date conflicts with cadence rule |
| EXC-313 | temperature excursion alert | cold-chain threshold exceeded |
| EXC-314 | unit access failure | carrier unable to access unit or building |
| EXC-315 | warehouse scan gap | expected internal scan missing |
| EXC-316 | weather service disruption | carrier service affected by weather |

## Static Data Maintenance

All tables in this reference are treated as source-controlled operational fixtures. Updates are reviewed with logistics operations, billing support, and warehouse systems owners before release. The same canonical strings are reused by downstream CSV exports, label rendering tests, and support search fixtures to avoid drift between documentation and tooling.
