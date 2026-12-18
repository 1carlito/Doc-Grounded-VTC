# Billing Disputes Workspace Reference

This repository contains operational notes, fixture paths, and local tooling references for the finance billing dispute workflow. The workspace is used by support operations, risk review, and billing engineering to reconcile payment disputes, attach claim evidence, and inspect gateway logs. The content below is static reference material for local development and internal review environments.

## Repository Layout

The dispute workspace keeps customer-submitted evidence under `claims/`, normalized dispute metadata under `data/`, and gateway traces under `logs/`. Image evidence is grouped by claim category and box sequence. The following damage-claim receipt and package images are used in regression fixtures and manual review examples:

```text
claims/damage/box_01.png
claims/damage/box_02.png
claims/damage/box_03.png
claims/damage/box_04.png
claims/damage/box_05.png
claims/damage/box_06.png
claims/damage/box_07.png
claims/damage/box_08.png
claims/damage/box_09.png
claims/damage/box_10.png
claims/damage/box_11.png
claims/damage/box_12.png
claims/damage/box_13.png
claims/damage/box_14.png
claims/damage/box_15.png
claims/damage/box_16.png
```

Adjacent directories include `claims/damages/` for legacy imports, `claims/damaged/` for quarantine copies, and `claims/damage_notes/` for reviewer annotations. New evidence manifests should reference the canonical `claims/damage/` path when the file is part of the active dispute packet.

## Dispute Reason Codes

Reason codes are stored as lowercase snake-case symbols in the dispute ledger and are mirrored in the risk rules package. These symbols are intentionally stable because they are used in exports to the payment processor, internal dashboards, and chargeback response templates.

```python
DISPUTE_REASON_CODES = [
    "duplicate_charge",
    "subscription_cancelled",
    "product_not_received",
    "product_not_as_described",
    "card_not_present",
    "fraudulent_transaction",
    "credit_not_processed",
    "incorrect_amount",
    "authorization_revoked",
    "processing_error",
    "late_presentment",
    "recurring_billing_error",
    "service_not_rendered",
    "merchant_descriptor_unknown",
    "refund_not_received",
    "customer_disagrees",
]
```

The `card_not_present` reason is evaluated by the same normalization layer as the other reason codes and is not treated as a display label. UI copy is resolved separately from `data/reason_code_labels.yml`.

## Environment Configuration

Local dispute tooling reads payment and billing configuration from `.env.local`, with `.env.example` documenting the expected keys. Secrets are injected by the deployment platform in shared environments. The following keys are recognized by the billing dispute services:

```dotenv
PAYMENT_API_BASE_URL=https://payments.internal.example
PAYMENT_GATEWAY_KEY=replace-with-local-gateway-key
PAYMENT_GATEWAY_SECRET=replace-with-local-gateway-secret
PAYMENT_WEBHOOK_SECRET=replace-with-local-webhook-secret
PAYMENT_RETRY_LIMIT=3
PAYMENT_CAPTURE_TIMEOUT_MS=12000
PAYMENT_REFUND_TIMEOUT_MS=15000
PAYMENT_DISPUTE_QUEUE=billing-disputes-local
PAYMENT_LEDGER_TOPIC=ledger-events-local
PAYMENT_RISK_PROFILE=standard-review
PAYMENT_SETTLEMENT_REGION=us-east-1
PAYMENT_MERCHANT_ACCOUNT=acct_local_billing
PAYMENT_CHARGEBACK_WINDOW_DAYS=120
PAYMENT_RECEIPT_BUCKET=billing-receipts-local
PAYMENT_AUDIT_LOG_LEVEL=info
PAYMENT_TOKENIZATION_MODE=test
```

`PAYMENT_GATEWAY_KEY` is consumed by the gateway client during dispute lookup and refund verification. The key should correspond to the same merchant account configured by `PAYMENT_MERCHANT_ACCOUNT` to avoid mismatched ledger entries in local replay runs.

## Log Lookup Commands

Gateway and dispute logs are written under `logs/` during local replay. The following command snippets are maintained for common claim, charge, and processor-reference lookups. They are examples of exact shell invocations used in runbooks and incident notes.

```bash
grep -R "CLM-39A" logs/
grep -R "CLM-40A" logs/
grep -R "CLM-41A" logs/
grep -R "CLM-42A" logs/
grep -R "CLM-43A" logs/
grep -R "CLM-44A" logs/
grep -R "CLM-45A" logs/
grep -R "CLM-46A" logs/
grep -R "CLM-47A" logs/
grep -R "CLM-48A" logs/
grep -R "CLM-49A" logs/
grep -R "CLM-50A" logs/
grep -R "CLM-51A" logs/
grep -R "CLM-52A" logs/
grep -R "CLM-53A" logs/
grep -R "CLM-54A" logs/
```

The `logs/` directory is excluded from source control except for `.gitkeep`. Local log files commonly include `gateway.log`, `disputes.log`, `ledger.log`, and `webhooks.log`. Archived processor exports are stored outside the repository in the billing evidence vault.

## Dispute Packet Checklist

A complete payment dispute packet normally contains the following artifacts:

| Artifact | Location | Notes |
|---|---|---|
| Claim metadata | `data/claims.csv` | One row per claim identifier |
| Reason mapping | `data/reason_codes.yml` | Stable snake-case symbols |
| Evidence manifest | `data/evidence_manifest.json` | File paths and checksums |
| Gateway trace | `logs/gateway.log` | Local replay output |
| Ledger trace | `logs/ledger.log` | Settlement and refund events |
| Receipt images | `claims/damage/` | Customer-submitted attachments |

Evidence manifests should include SHA-256 checksums for image files and should not embed binary data. The review UI reads the manifest and resolves image paths relative to the repository root.

## Local Service Notes

The dispute service is designed to run independently from the customer-facing billing portal. It consumes normalized payment events, enriches them with gateway status, and writes review records for operations. The local stack includes a queue emulator, a lightweight ledger database, and a mock gateway adapter.

Common modules:

```text
billing_disputes/
  gateway_client.py
  dispute_classifier.py
  evidence_manifest.py
  ledger_reconciler.py
  reason_codes.py
  review_exporter.py
```

The classifier accepts reason-code symbols from the ledger and maps them to processor-specific categories only at export time. This prevents processor terminology from leaking into internal review notes.

## Data Retention

Local evidence files are retained only for development and test fixtures. Production evidence is governed by the finance retention policy and is stored in the approved evidence vault. Logs generated during local replay may contain synthetic identifiers and should be rotated regularly in shared development machines.

## Naming Conventions

Claim identifiers use the `CLM-00A` style in examples and fixtures. Receipt image names use `box_00.png` sequencing within the claim category directory. Environment variables for payment services use the `PAYMENT_` prefix. Dispute reason codes use lowercase snake case and must remain stable once exported to downstream systems.
