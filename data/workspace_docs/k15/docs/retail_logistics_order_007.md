# Meridian Retail Logistics Order Status Reference

Repository: `retail-logistics-order`

This workspace contains static reference data used by the order-status support console, shipment reconciliation jobs, and carrier-link validation fixtures. The files below are maintained as non-production examples for QA, training, and integration tests. Values are representative of the Meridian Logistics sandbox and do not grant access to live customer systems.

## Directory Map

```text
retail-logistics-order/
├── README.md
├── config/
│   ├── carriers.yml
│   ├── order-status.env.example
│   └── tracking-hosts.yml
├── fixtures/
│   ├── customer-contact-samples.csv
│   ├── ship-to-address-samples.csv
│   └── tracking-url-samples.csv
├── scripts/
│   ├── reconcile-status-feed.ts
│   ├── validate-tracking-links.ts
│   └── export-order-snapshot.ts
└── docs/
    ├── order-status-runbook.md
    └── sandbox-reference.md
```

## Order Status Console Notes

The order-status console displays the latest fulfillment state from the warehouse management system, the parcel handoff event from Meridian Logistics, and the customer-facing tracking link. The console is read-only for support associates. Address edits, phone corrections, and carrier overrides are handled by separate workflows and are not performed from this screen.

Status labels used by the console:

| Status code | Display label | Source |
|---|---|---|
| `ORDER_ACCEPTED` | Order accepted | Commerce API |
| `PICKING_STARTED` | Picking started | Warehouse feed |
| `PACKED_READY` | Packed and ready | Warehouse feed |
| `CARRIER_ASSIGNED` | Carrier assigned | Routing service |
| `IN_TRANSIT` | In transit | Meridian Logistics |
| `OUT_FOR_DELIVERY` | Out for delivery | Meridian Logistics |
| `DELIVERED` | Delivered | Meridian Logistics |
| `EXCEPTION_REVIEW` | Exception review | Support queue |

## Customer Contact Fixture

The following phone numbers are used by QA scenarios that verify formatting, masking, search normalization, and duplicate-contact detection. They are intentionally grouped in the same fixture because the console accepts North American phone numbers in hyphenated display form.

```csv
contact_key,phone_number,fixture_note
atl-primary-01,404-555-0182,Atlanta metro sample
atl-primary-02,404-555-0196,Atlanta alternate sample
clt-primary-01,704-555-0119,Charlotte metro sample
clt-primary-02,704-555-0164,Charlotte alternate sample
clt-primary-03,770-555-0148,Charlotte overflow sample
ral-primary-01,919-555-0137,Raleigh metro sample
ral-primary-02,984-555-0175,Raleigh alternate sample
sav-primary-01,912-555-0106,Savannah metro sample
gso-primary-01,336-555-0128,Greensboro metro sample
chs-primary-01,843-555-0151,Charleston metro sample
jax-primary-01,904-555-0188,Jacksonville metro sample
knx-primary-01,865-555-0142,Knoxville metro sample
nsh-primary-01,615-555-0191,Nashville metro sample
col-primary-01,803-555-0167,Columbia metro sample
aug-primary-01,706-555-0124,Augusta metro sample
myr-primary-01,843-555-0109,Myrtle Beach sample
```

Normalization rules for this fixture are defined in `scripts/export-order-snapshot.ts`. The UI stores the canonical display value and a digit-only search token. Extension fields are not included in this dataset.

## Ship-To Address Fixture

The address fixture supports order-status rendering, carrier label previews, and exception-card snapshots. Each row follows the same display convention used by the support console: street line, optional unit or floor, city, state, and ZIP code.

```csv
address_key,ship_to_address,delivery_zone
clt-highrise-01,"6909 Junemont Lane, Floor 13, Charlotte, NC 28211",CLT-EAST
clt-highrise-02,"6917 Junemont Lane, Floor 12, Charlotte, NC 28211",CLT-EAST
clt-highrise-03,"6901 Junemont Lane, Floor 14, Charlotte, NC 28211",CLT-EAST
clt-office-01,"4820 Fairview Road, Suite 210, Charlotte, NC 28210",CLT-SOUTH
clt-office-02,"4812 Fairview Road, Suite 205, Charlotte, NC 28210",CLT-SOUTH
clt-res-01,"1538 Providence Road, Unit 4B, Charlotte, NC 28207",CLT-CENTRAL
clt-res-02,"1546 Providence Road, Unit 3A, Charlotte, NC 28207",CLT-CENTRAL
clt-res-03,"2209 Selwyn Avenue, Apartment 6C, Charlotte, NC 28207",CLT-CENTRAL
clt-res-04,"2217 Selwyn Avenue, Apartment 5D, Charlotte, NC 28207",CLT-CENTRAL
clt-north-01,"8124 Mallard Creek Road, Building 2, Charlotte, NC 28262",CLT-NORTH
clt-north-02,"8132 Mallard Creek Road, Building 3, Charlotte, NC 28262",CLT-NORTH
clt-west-01,"3701 Wilkinson Boulevard, Dock 8, Charlotte, NC 28208",CLT-WEST
clt-west-02,"3715 Wilkinson Boulevard, Dock 6, Charlotte, NC 28208",CLT-WEST
clt-south-01,"10120 Park Cedar Drive, Suite 118, Charlotte, NC 28210",CLT-SOUTH
clt-south-02,"10136 Park Cedar Drive, Suite 122, Charlotte, NC 28210",CLT-SOUTH
clt-east-01,"6400 Monroe Road, Unit 9, Charlotte, NC 28212",CLT-EAST
```

Address validation in the sandbox does not call an external geocoder. The fixture is parsed locally by `validateAddressDisplay()` and compared against the expected zone code. Floor and suite tokens are preserved exactly as entered so that label previews match the order-status card.

## Tracking URL Fixture

Tracking links in the sandbox use the Meridian Logistics tracking host and a parcel identifier in the `MER-####` format. The order-status console treats these as opaque URLs and does not infer carrier state from the numeric suffix.

```csv
parcel_key,tracking_url,carrier_state
mer-1316,https://tracking.meridianlog.example.org/parcels/MER-1316,IN_TRANSIT
mer-1317,https://tracking.meridianlog.example.org/parcels/MER-1317,IN_TRANSIT
mer-1318,https://tracking.meridianlog.example.org/parcels/MER-1318,OUT_FOR_DELIVERY
mer-1319,https://tracking.meridianlog.example.org/parcels/MER-1319,DELIVERED
mer-1320,https://tracking.meridianlog.example.org/parcels/MER-1320,EXCEPTION_REVIEW
mer-1321,https://tracking.meridianlog.example.org/parcels/MER-1321,IN_TRANSIT
mer-1322,https://tracking.meridianlog.example.org/parcels/MER-1322,CARRIER_ASSIGNED
mer-1323,https://tracking.meridianlog.example.org/parcels/MER-1323,OUT_FOR_DELIVERY
mer-1324,https://tracking.meridianlog.example.org/parcels/MER-1324,IN_TRANSIT
mer-1325,https://tracking.meridianlog.example.org/parcels/MER-1325,DELIVERED
mer-1326,https://tracking.meridianlog.example.org/parcels/MER-1326,IN_TRANSIT
mer-1327,https://tracking.meridianlog.example.org/parcels/MER-1327,EXCEPTION_REVIEW
mer-1328,https://tracking.meridianlog.example.org/parcels/MER-1328,OUT_FOR_DELIVERY
mer-1329,https://tracking.meridianlog.example.org/parcels/MER-1329,IN_TRANSIT
mer-1330,https://tracking.meridianlog.example.org/parcels/MER-1330,CARRIER_ASSIGNED
mer-1331,https://tracking.meridianlog.example.org/parcels/MER-1331,DELIVERED
```

The link validator checks scheme, host, path prefix, and parcel identifier format. It does not fetch the URL during unit tests. Integration tests may use a stubbed response from `config/tracking-hosts.yml`.

## Environment Example

```dotenv
ORDER_STATUS_ENV=sandbox
ORDER_STATUS_REGION=us-southeast
MERIDIAN_TRACKING_HOST=tracking.meridianlog.example.org
MERIDIAN_TRACKING_SCHEME=https
ORDER_STATUS_CACHE_TTL_SECONDS=180
ORDER_STATUS_MAX_RESULTS=50
ORDER_STATUS_MASK_PHONE=true
ORDER_STATUS_SHOW_ADDRESS_LINE2=true
ORDER_STATUS_ENABLE_LINK_VALIDATION=true
ORDER_STATUS_FIXTURE_DIR=fixtures
```

## CLI Reference

```bash
pnpm tsx scripts/reconcile-status-feed.ts --fixture fixtures/tracking-url-samples.csv --dry-run
pnpm tsx scripts/validate-tracking-links.ts --fixture fixtures/tracking-url-samples.csv --host tracking.meridianlog.example.org
pnpm tsx scripts/export-order-snapshot.ts --contacts fixtures/customer-contact-samples.csv --addresses fixtures/ship-to-address-samples.csv
```

## Data Handling

Sandbox fixtures are committed for deterministic tests and documentation examples. Production order data is never committed to this repository. Any new fixture row should use a non-routable example host, a reserved phone-number range, and a representative but non-sensitive address. The order-status console masks phone numbers in list views and shows the full value only in the detail panel used by authorized support roles.
