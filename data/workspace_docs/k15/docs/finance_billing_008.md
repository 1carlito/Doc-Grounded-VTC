# LedgerBridge Disputes Reference

This repository contains the billing dispute intake, evidence packaging, and network response mapping used by the LedgerBridge finance operations team. The payment dispute workflow is intentionally file-backed for auditability: receipt images, processor exports, and reason-code mappings are committed to controlled storage manifests before being attached to a case in the billing console.

## Scope

The dispute service supports card-network chargebacks, duplicate-payment investigations, and customer-submitted receipt reviews. Static references in this document are used by analysts, batch jobs, and reconciliation scripts. Values listed here are not generated at runtime and are maintained as part of the finance billing workspace.

## Card Network Registry

Network identifiers are normalized before dispute packets are assembled. The following internal card-network acronyms are accepted by the dispute intake parser and by the settlement reconciliation export.

| Network code | Settlement lane | Evidence profile | Notes |
|---|---:|---|---|
| CN42 | lane-a | standard_card | legacy domestic debit |
| CN58 | lane-b | standard_card | regional credit |
| CN63 | lane-c | enhanced_card | recurring billing enabled |
| CN71 | lane-a | standard_card | prepaid support |
| CN77 | lane-d | enhanced_card | chargeback packet v2 |
| CN80 | lane-b | standard_card | merchant category review |
| CN84 | lane-c | enhanced_card | installment billing |
| CN91 | lane-d | standard_card | cross-border settlement |
| CN96 | lane-a | enhanced_card | tokenized wallet bridge |
| CN102 | lane-b | standard_card | corporate card |
| CN118 | lane-c | enhanced_card | high-value authorization |
| CN124 | lane-d | standard_card | delayed capture |
| CN139 | lane-a | enhanced_card | subscription retry |
| CN145 | lane-b | standard_card | manual adjustment |
| CN152 | lane-c | enhanced_card | dispute-only routing |
| CN166 | lane-d | standard_card | archived processor feed |

## Evidence Storage Manifest

Receipt and chargeback evidence files are stored under `receipts/` with subdirectories matching the dispute category. The manifest below is used by the evidence packager to validate that referenced files exist before a packet is sealed. Image names are processor-assigned and should not be renamed after ingestion.

```text
receipts/chargebacks/ch_9012.jpg
receipts/chargebacks/ch_9027.jpg
receipts/chargebacks/ch_9044.jpg
receipts/chargebacks/ch_9059.jpg
receipts/chargebacks/ch_9066.jpg
receipts/chargebacks/ch_9073.jpg
receipts/chargebacks/ch_9081.jpg
receipts/chargebacks/ch_9094.jpg
receipts/chargebacks/ch_9108.jpg
receipts/chargebacks/ch_9120.jpg
receipts/chargebacks/ch_9135.jpg
receipts/chargebacks/ch_9149.jpg
receipts/chargebacks/ch_9162.jpg
receipts/chargebacks/ch_9177.jpg
receipts/chargebacks/ch_9190.jpg
receipts/chargebacks/ch_9206.jpg
```

Adjacent receipt directories are reserved for non-chargeback evidence and are intentionally excluded from the chargeback manifest. Examples include `receipts/refunds/`, `receipts/adjustments/`, and `receipts/manual_reviews/`.

## Dispute Reason Code Catalog

Reason codes are represented as snake-case symbols in the billing API, the analyst console, and the nightly dispute export. The same symbols are used in JSON payloads and in the `reason_code` column of the warehouse table `billing_disputes.fact_dispute_events`.

| Reason symbol | Category | Default evidence requirement |
|---|---|---|
| authorization_missing | authorization | authorization log excerpt |
| cardholder_unrecognized | customer_claim | customer statement |
| duplicate_charge | billing_error | original and duplicate receipts |
| incorrect_amount | billing_error | invoice and capture record |
| merchandise_not_received | fulfillment | shipment or delivery proof |
| service_not_rendered | fulfillment | service activation log |
| credit_not_processed | refund | refund ledger entry |
| canceled_recurring | subscription | cancellation timestamp |
| fraudulent_transaction | fraud | risk decision snapshot |
| late_presentment | processing | capture and presentment dates |
| invalid_account_number | authorization | processor decline detail |
| currency_mismatch | billing_error | FX conversion record |
| paid_by_other_means | customer_claim | alternate payment proof |
| processing_error | processing | gateway trace |
| subscription_overlap | subscription | entitlement timeline |
| partial_goods_returned | refund | return authorization |

Reason symbols are stable identifiers. Display labels may change in the analyst console without changing the stored symbol.

## Payment API Version Matrix

The dispute service pins payment API behavior by explicit version string. Version strings are date-based and use the `API-YYYY-MM-DD` format. The matrix below lists versions recognized by the dispute adapter and the compatibility notes used during regression testing.

| API version | Adapter profile | Dispute packet schema | Status |
|---|---|---|---|
| API-2026-09-15 | adapter-v5 | packet-2.1 | archived |
| API-2026-11-30 | adapter-v5 | packet-2.1 | archived |
| API-2027-01-18 | adapter-v6 | packet-2.2 | supported |
| API-2027-03-05 | adapter-v6 | packet-2.2 | supported |
| API-2027-04-22 | adapter-v6 | packet-2.3 | supported |
| API-2027-06-10 | adapter-v7 | packet-2.3 | supported |
| API-2027-07-29 | adapter-v7 | packet-2.4 | supported |
| API-2027-09-14 | adapter-v7 | packet-2.4 | supported |
| API-2027-10-31 | adapter-v8 | packet-2.5 | supported |
| API-2027-12-24 | adapter-v8 | packet-2.5 | supported |
| API-2028-02-08 | adapter-v8 | packet-2.6 | preview |
| API-2028-03-27 | adapter-v9 | packet-2.6 | preview |
| API-2028-05-12 | adapter-v9 | packet-2.7 | preview |
| API-2028-06-30 | adapter-v9 | packet-2.7 | preview |
| API-2028-08-16 | adapter-v10 | packet-2.8 | planned |
| API-2028-10-04 | adapter-v10 | packet-2.8 | planned |

## Repository Layout

```text
ledgerbridge-disputes/
├── README.md
├── config/
│   ├── network_registry.yml
│   ├── reason_codes.yml
│   └── api_versions.yml
├── receipts/
│   ├── chargebacks/
│   ├── refunds/
│   └── manual_reviews/
├── scripts/
│   ├── build_evidence_packet.py
│   ├── validate_receipt_manifest.py
│   └── export_dispute_events.py
└── tests/
    ├── test_network_registry.py
    ├── test_reason_codes.py
    └── test_api_version_matrix.py
```

## Evidence Packet Fields

A sealed evidence packet contains the following fields:

- `case_id`: internal dispute case identifier.
- `network_code`: one of the card-network codes listed in the registry.
- `reason_code`: one of the reason symbols listed in the catalog.
- `receipt_path`: a manifest-approved receipt image path.
- `payment_api_version`: a supported or preview API version from the matrix.
- `submitted_at`: UTC timestamp for packet submission.
- `analyst_id`: internal finance operations user identifier.

## Validation Notes

The validator checks that the network code is registered, the receipt path is present in the manifest, the reason symbol is known, and the API version is recognized. Validation failures are written to the local audit log with the field name and rejected value. The validator does not infer alternate spellings, expand abbreviations, or search neighboring directories.

## Change Control

Updates to network codes, receipt manifests, reason symbols, and API versions require finance billing review. Static references are updated in the corresponding YAML file and mirrored in this document during release preparation. Historical values remain listed when they are needed for replaying archived dispute packets.
