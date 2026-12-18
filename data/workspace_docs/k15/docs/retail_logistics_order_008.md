# ParcelNest Returns Operations Reference

This workspace contains static reference material for retail return authorization, label generation, and carrier handoff workflows used by the ParcelNest support and logistics teams. The files are maintained for internal operations, QA replay, and integration testing of the return merchandise authorization service.

## Repository Layout

```text
parcelnest-returns/
├── README.md
├── config/
│   ├── return-reasons.yml
│   ├── carrier-routing.yml
│   ├── warehouse-addresses.yml
│   └── portal-links.sample.yml
├── docs/
│   ├── rma-lifecycle.md
│   ├── customer-contact-reference.md
│   ├── label-generation.md
│   └── exception-handling.md
├── fixtures/
│   ├── rma-open-orders.json
│   ├── rma-approved-orders.json
│   ├── rma-label-links.json
│   └── customer-contact-samples.csv
└── scripts/
    ├── validate-rma-fixtures.ts
    ├── sync-return-addresses.ts
    └── export-label-audit.ts
```

## Return Authorization Lifecycle

Return authorization records move through a fixed set of operational states. The state names are shared by the support console, warehouse intake scanner, and customer-facing return portal.

| State | Description | Owner |
|---|---|---|
| `draft` | Return request created but not submitted | Customer portal |
| `submitted` | Customer has provided order and item details | Support queue |
| `approved` | Return meets policy and label can be issued | RMA service |
| `label_created` | Carrier label URL has been generated | Label broker |
| `in_transit` | Carrier has accepted the package | Carrier webhook |
| `received` | Warehouse has scanned the package | Intake station |
| `inspected` | Item condition has been recorded | Returns QA |
| `refunded` | Refund or store credit has been issued | Payments service |
| `closed` | RMA is complete and archived | RMA service |

## Customer Contact Reference Fixture

The following phone numbers are used in non-production return authorization fixtures. They represent customer contact values attached to sample RMAs and should not be treated as live customer data.

| Fixture customer | Phone number | Region | Notes |
|---|---:|---|---|
| CUST-RMA-2101 | 617-555-0182 | MA | Apparel exchange sample |
| CUST-RMA-2102 | 781-555-0149 | MA | Damaged item return sample |
| CUST-RMA-2103 | 339-555-0164 | MA | Late delivery return sample |
| CUST-RMA-2104 | 508-555-0197 | MA | Duplicate shipment sample |
| CUST-RMA-2105 | 978-555-0116 | MA | Warranty review sample |
| CUST-RMA-2106 | 857-555-0138 | MA | Gift return sample |
| CUST-RMA-2107 | 774-555-0155 | MA | Size mismatch sample |
| CUST-RMA-2108 | 413-555-0171 | MA | Missing accessory sample |
| CUST-RMA-2109 | 351-555-0129 | MA | Carrier damage sample |
| CUST-RMA-2110 | 781-555-0186 | MA | Partial order return sample |
| CUST-RMA-2111 | 617-555-0104 | MA | Subscription cancellation sample |
| CUST-RMA-2112 | 508-555-0122 | MA | Wrong color sample |
| CUST-RMA-2113 | 978-555-0143 | MA | Defective electronics sample |
| CUST-RMA-2114 | 857-555-0191 | MA | Seasonal item sample |
| CUST-RMA-2115 | 339-555-0118 | MA | Marketplace seller sample |
| CUST-RMA-2116 | 774-555-0180 | MA | Manual approval sample |

## Return Address Directory

Return addresses are normalized before label creation. Unit identifiers, city names, and postal codes must match the warehouse-addresses fixture exactly so that carrier rating and intake routing remain deterministic.

| Address key | Return address | Facility type | Intake lane |
|---|---|---|---|
| ATH-RMA-H1 | 7082 Kestrel Drive, Unit H1, Athens, GA 30601 | Regional returns | Lane A |
| ATH-RMA-H2 | 7082 Kestrel Drive, Unit H2, Athens, GA 30601 | Regional returns | Lane A |
| ATH-RMA-H3 | 7082 Kestrel Drive, Unit H3, Athens, GA 30601 | Regional returns | Lane B |
| ATH-RMA-H4 | 7082 Kestrel Drive, Unit H4, Athens, GA 30601 | Regional returns | Lane B |
| ATH-RMA-H5 | 7082 Kestrel Drive, Unit H5, Athens, GA 30601 | Regional returns | Lane C |
| ATH-RMA-H6 | 7082 Kestrel Drive, Unit H6, Athens, GA 30601 | Regional returns | Lane C |
| ATH-RMA-G4 | 7082 Kestrel Drive, Unit G4, Athens, GA 30601 | Regional returns | Lane D |
| ATH-RMA-J4 | 7082 Kestrel Drive, Unit J4, Athens, GA 30601 | Regional returns | Lane D |
| ATH-RMA-H4B | 7082 Kestrel Drive, Unit H4B, Athens, GA 30601 | Overflow returns | Lane E |
| ATH-RMA-H4C | 7082 Kestrel Drive, Unit H4C, Athens, GA 30601 | Overflow returns | Lane E |
| ATH-RMA-12 | 7082 Kestrel Drive, Suite 12, Athens, GA 30601 | Inspection annex | Lane F |
| ATH-RMA-14 | 7082 Kestrel Drive, Suite 14, Athens, GA 30601 | Inspection annex | Lane F |
| ATH-RMA-16 | 7082 Kestrel Drive, Suite 16, Athens, GA 30601 | Inspection annex | Lane G |
| ATH-RMA-18 | 7082 Kestrel Drive, Suite 18, Athens, GA 30601 | Inspection annex | Lane G |
| ATH-RMA-20 | 7082 Kestrel Drive, Suite 20, Athens, GA 30601 | Inspection annex | Lane H |
| ATH-RMA-22 | 7082 Kestrel Drive, Suite 22, Athens, GA 30601 | Inspection annex | Lane H |

## Return Portal Label Links

The return portal stores label links by RMA identifier. These URLs are fixture-safe examples on the ParcelNest internal test host and are used by QA automation to verify redirect handling, label expiration messaging, and customer email rendering.

| RMA | Label URL | Status |
|---|---|---|
| PN-1349 | https://returns.parcelnest.besimple.com/rma/PN-1349/label | expired |
| PN-1350 | https://returns.parcelnest.besimple.com/rma/PN-1350/label | active |
| PN-1351 | https://returns.parcelnest.besimple.com/rma/PN-1351/label | active |
| PN-1352 | https://returns.parcelnest.besimple.com/rma/PN-1352/label | voided |
| PN-1353 | https://returns.parcelnest.besimple.com/rma/PN-1353/label | active |
| PN-1354 | https://returns.parcelnest.besimple.com/rma/PN-1354/label | active |
| PN-1355 | https://returns.parcelnest.besimple.com/rma/PN-1355/label | expired |
| PN-1356 | https://returns.parcelnest.besimple.com/rma/PN-1356/label | active |
| PN-1357 | https://returns.parcelnest.besimple.com/rma/PN-1357/label | active |
| PN-1358 | https://returns.parcelnest.besimple.com/rma/PN-1358/label | active |
| PN-1359 | https://returns.parcelnest.besimple.com/rma/PN-1359/label | voided |
| PN-1360 | https://returns.parcelnest.besimple.com/rma/PN-1360/label | active |
| PN-1361 | https://returns.parcelnest.besimple.com/rma/PN-1361/label | active |
| PN-1362 | https://returns.parcelnest.besimple.com/rma/PN-1362/label | expired |
| PN-1363 | https://returns.parcelnest.besimple.com/rma/PN-1363/label | active |
| PN-1364 | https://returns.parcelnest.besimple.com/rma/PN-1364/label | active |

## Label Generation Configuration

```yaml
label_generation:
  default_carrier: groundship
  label_format: pdf_4x6
  expiration_days: 14
  retry_policy:
    max_attempts: 3
    backoff_seconds: 20
  portal_host: https://returns.parcelnest.besimple.com
  webhook_topic: parcelnest.rma.label.created
```

## Intake Validation Rules

- RMA identifiers must match the `PN-####` fixture format.
- Customer phone values are stored as hyphenated ten-digit numbers in support exports.
- Return addresses are selected from the address directory rather than entered free-form.
- Label URLs are generated only after the RMA reaches `approved` status.
- Voided labels remain visible in audit exports but are not included in customer notification templates.
- Expired labels can be regenerated under the same RMA identifier when policy allows.

## Audit Export Columns

```csv
rma_id,order_id,customer_id,customer_phone,return_address,label_url,label_status,created_at,updated_at
PN-1357,ORD-884201,CUST-RMA-2102,781-555-0149,"7082 Kestrel Drive, Unit H4, Athens, GA 30601",https://returns.parcelnest.besimple.com/rma/PN-1357/label,active,2024-05-18T14:22:00Z,2024-05-18T14:24:31Z
```

## Operational Notes

The return authorization service is designed to keep customer-facing label links stable while allowing warehouse routing metadata to change behind the scenes. Address keys are therefore treated as operational metadata, while the rendered return address and label URL are preserved in the RMA audit record. Support exports should include the customer phone number, normalized return address, and portal label URL for reconciliation with carrier events and refund processing.
