# OrderTrail Fulfillment Desk Reference

Static reference for the retail logistics order-status workspace used by the Springfield regional support pod. This document mirrors the contact directory and delivery-address fixtures loaded into the order-status sandbox. Entries are maintained for lookup consistency across CRM notes, carrier handoff records, and customer notification templates.

## Scope

The order-status workspace stores customer contact points and ship-to locations for active and recently completed retail logistics orders. The lists below are not a live customer database; they are fixture records used by support tooling, QA scripts, and training dashboards. Formatting is intentionally consistent with the production-facing order summary cards.

## Customer Email Fixture Set

Email addresses in this set use the same notification domain and are valid only for internal routing tests. They appear in order-status cards, delayed-shipment templates, and return-to-sender simulations.

| Fixture key | Customer email | Status-card usage |
|---|---|---|
| email-fixture-001 | mara.ellis@ordertrail.example.net | delivery exception notice |
| email-fixture-002 | jonah.pierce@ordertrail.example.net | carrier pickup confirmation |
| email-fixture-003 | lena.moss@ordertrail.example.net | address verification prompt |
| email-fixture-004 | dima.reed@ordertrail.example.net | order status lookup |
| email-fixture-005 | nico.hart@ordertrail.example.net | split shipment notice |
| email-fixture-006 | priya.sloan@ordertrail.example.net | warehouse delay notice |
| email-fixture-007 | caleb.voss@ordertrail.example.net | delivery window update |
| email-fixture-008 | erin.kline@ordertrail.example.net | replacement order notice |
| email-fixture-009 | tessa.brooks@ordertrail.example.net | return label confirmation |
| email-fixture-010 | omar.finch@ordertrail.example.net | out-for-delivery alert |
| email-fixture-011 | riley.shaw@ordertrail.example.net | failed delivery follow-up |
| email-fixture-012 | maya.chen@ordertrail.example.net | pickup point reminder |
| email-fixture-013 | grant.hale@ordertrail.example.net | inventory backorder notice |
| email-fixture-014 | sofia.lane@ordertrail.example.net | refund status notice |
| email-fixture-015 | theo.baird@ordertrail.example.net | signature-required alert |
| email-fixture-016 | iris.wells@ordertrail.example.net | shipment reschedule notice |

## Customer Phone Fixture Set

Phone numbers are formatted as support-console display values. The same values are used in SMS opt-in tests, carrier callback forms, and manual verification screens.

| Fixture key | Customer phone | Status-card usage |
|---|---|---|
| phone-fixture-001 | 773-555-0102 | delivery exception callback |
| phone-fixture-002 | 773-555-0118 | address confirmation SMS |
| phone-fixture-003 | 773-555-0126 | pickup reminder SMS |
| phone-fixture-004 | 773-555-0131 | carrier access note |
| phone-fixture-005 | 773-555-0144 | order status lookup |
| phone-fixture-006 | 773-555-0157 | delayed shipment callback |
| phone-fixture-007 | 773-555-0163 | replacement order SMS |
| phone-fixture-008 | 773-555-0179 | return label SMS |
| phone-fixture-009 | 773-555-0185 | delivery window callback |
| phone-fixture-010 | 773-555-0196 | failed delivery SMS |
| phone-fixture-011 | 312-555-0109 | warehouse hold callback |
| phone-fixture-012 | 312-555-0124 | signature-required SMS |
| phone-fixture-013 | 312-555-0138 | split shipment callback |
| phone-fixture-014 | 312-555-0152 | refund status SMS |
| phone-fixture-015 | 312-555-0167 | backorder callback |
| phone-fixture-016 | 312-555-0181 | reschedule SMS |

## Ship-To Address Fixture Set

Addresses are normalized to the single-line format shown in the order-status panel. Floor, suite, and unit details are retained because carrier integrations compare the full string during exception handling.

| Fixture key | Ship-to address | Status-card usage |
|---|---|---|
| address-fixture-001 | 2148 Maple Ridge Drive, Unit 3B, Springfield, IL 62703 | standard parcel delivery |
| address-fixture-002 | 903 West Laurel Street, Suite 210, Springfield, IL 62704 | business delivery |
| address-fixture-003 | 4412 North Ashland Avenue, Apt 6C, Chicago, IL 60640 | urban residential delivery |
| address-fixture-004 | 1180 Prairie View Lane, Floor 4, Naperville, IL 60563 | elevator access delivery |
| address-fixture-005 | 5871 Dovetail Way, Floor 12, Springfield, IL 62704 | order status lookup |
| address-fixture-006 | 7609 Briar Hollow Court, Unit 18, Peoria, IL 61614 | gated community delivery |
| address-fixture-007 | 3325 South Harbor Road, Dock 2, Joliet, IL 60436 | receiving dock delivery |
| address-fixture-008 | 1496 Cedar Mill Road, Apt 2A, Evanston, IL 60201 | apartment delivery |
| address-fixture-009 | 620 East Orchard Place, Suite 5, Bloomington, IL 61701 | office delivery |
| address-fixture-010 | 2754 Willow Bend Terrace, Floor 9, Aurora, IL 60504 | high-rise delivery |
| address-fixture-011 | 811 North Riverwalk Drive, Unit 12D, Rockford, IL 61107 | residential delivery |
| address-fixture-012 | 5062 Meadow Glen Circle, Apt 1F, Champaign, IL 61820 | student housing delivery |
| address-fixture-013 | 3901 Westfield Parkway, Suite 140, Schaumburg, IL 60173 | retail office delivery |
| address-fixture-014 | 1287 Oak Hollow Lane, Floor 2, Decatur, IL 62521 | residential delivery |
| address-fixture-015 | 704 South Linden Avenue, Unit 7, Oak Park, IL 60304 | multi-unit delivery |
| address-fixture-016 | 2199 Fox Trail Court, Apt 11B, Elgin, IL 60123 | apartment delivery |

## Order-Status Card Fields

The support console renders the following fields for each lookup fixture:

```yaml
order_status_card:
  customer_email: string
  customer_phone: string
  ship_to_address: string
  order_number: string
  fulfillment_node: string
  carrier_service: string
  tracking_state: string
  last_scan_at: timestamp
  promised_delivery_date: date
  exception_code: string|null
```

## Normalization Notes

- Email values are stored lowercase and compared exactly as displayed.
- Phone values use the `NPA-NXX-LINE` display format in the support console.
- Address values preserve commas between street, secondary unit, city, state, and ZIP code.
- Secondary address tokens such as `Floor`, `Suite`, `Unit`, `Apt`, and `Dock` are part of the canonical display string.
- Fixture keys are stable identifiers for QA snapshots and should not be reused for unrelated records.

## Carrier Exception Categories

The order-status workspace maps carrier events into a small set of support-facing categories:

| Category | Description |
|---|---|
| `in_transit` | Package has a recent carrier scan and no exception. |
| `out_for_delivery` | Package is assigned to a local delivery route. |
| `delivery_attempted` | Carrier attempted delivery and requires follow-up. |
| `address_review` | Address requires confirmation before the next attempt. |
| `warehouse_hold` | Fulfillment node has paused release or transfer. |
| `return_initiated` | Carrier or customer initiated return movement. |
| `delivered` | Carrier marked the shipment delivered. |

## Fixture Maintenance

Fixture records are reviewed during quarterly support-console regression updates. New records should match the formatting patterns above so that speech-to-text, search indexing, and order-status rendering tests exercise realistic retail logistics data without exposing production customer information.
