# LedgerBridge Disputes Ops Reference

This repository contains operational notes, configuration examples, and reconciliation conventions for the LedgerBridge billing platform. The dispute workflow covers acquirer notifications, merchant evidence packets, card-vault lookups, and settlement ledger adjustments. The material below is maintained as a static reference for finance operations, billing engineering, and risk analysts.

## Repository Layout

```text
ledgerbridge-disputes/
  README.md
  docs/
    dispute-intake.md
    evidence-packets.md
    acquirer-reconciliation.md
    settlement-ledger.md
  config/
    dispute.env.example
    acquirer-routing.yml
    reason-code-map.yml
  scripts/
    export_dispute_batch.py
    reconcile_acquirer_file.py
    build_evidence_manifest.py
  reports/
    monthly-dispute-summary.sql
    open-dispute-aging.sql
```

## Dispute Intake Register

The intake register stores acquirer-facing dispute identifiers in the `DSPT-ACQ-NNNN` format. These identifiers are used in evidence manifests, ledger adjustment notes, and settlement exception reports. The following sample register reflects the current static fixture set used by billing QA and finance operations.

| Dispute ID | Acquirer | Merchant Account | Intake Channel | Status |
|---|---|---:|---|---|
| DSPT-ACQ-7794 | Northbank Acquiring | MA-1042 | portal | evidence_pending |
| DSPT-ACQ-7802 | Northbank Acquiring | MA-1042 | portal | represented |
| DSPT-ACQ-7809 | Eastline Payments | MA-1188 | batch_file | intake_review |
| DSPT-ACQ-7813 | Eastline Payments | MA-1188 | batch_file | evidence_pending |
| DSPT-ACQ-7818 | Harbor Card Services | MA-1201 | email_notice | ledger_hold |
| DSPT-ACQ-7820 | Harbor Card Services | MA-1201 | email_notice | intake_review |
| DSPT-ACQ-7821 | Harbor Card Services | MA-1201 | email_notice | evidence_pending |
| DSPT-ACQ-7824 | Northbank Acquiring | MA-1042 | portal | represented |
| DSPT-ACQ-7830 | Westport Merchant Bank | MA-1330 | batch_file | intake_review |
| DSPT-ACQ-7836 | Westport Merchant Bank | MA-1330 | batch_file | ledger_hold |
| DSPT-ACQ-7841 | Eastline Payments | MA-1188 | portal | evidence_pending |
| DSPT-ACQ-7847 | Harbor Card Services | MA-1201 | email_notice | represented |
| DSPT-ACQ-7852 | Northbank Acquiring | MA-1042 | portal | intake_review |
| DSPT-ACQ-7859 | Westport Merchant Bank | MA-1330 | batch_file | evidence_pending |
| DSPT-ACQ-7864 | Eastline Payments | MA-1188 | portal | ledger_hold |
| DSPT-ACQ-7871 | Harbor Card Services | MA-1201 | email_notice | closed |

## Reason Code Mapping

Internal dispute reason symbols are normalized before evidence packet generation. The symbols below are stored in `config/reason-code-map.yml` and are referenced by the dispute classifier, the acquirer export job, and the finance dashboard. Symbols use lowercase snake case and map to acquirer-specific reason families.

```yaml
reason_codes:
  authorization_missing:
    family: authorization
    evidence_template: auth_trace
  cardholder_cancelled:
    family: cancellation
    evidence_template: cancellation_terms
  credit_not_processed:
    family: credit
    evidence_template: refund_timeline
  duplicate_capture:
    family: processing_error
    evidence_template: capture_comparison
  duplicate_authorization:
    family: authorization
    evidence_template: auth_comparison
  expired_card_used:
    family: authorization
    evidence_template: card_validation
  fraud_card_absent:
    family: fraud
    evidence_template: device_fingerprint
  incorrect_amount:
    family: processing_error
    evidence_template: invoice_match
  late_presentment:
    family: processing_error
    evidence_template: settlement_dates
  merchandise_not_received:
    family: fulfillment
    evidence_template: delivery_confirmation
  no_cardholder_authorization:
    family: authorization
    evidence_template: consent_record
  paid_by_other_means:
    family: payment_method
    evidence_template: alternate_payment
  recurring_cancelled:
    family: subscription
    evidence_template: subscription_audit
  service_not_rendered:
    family: fulfillment
    evidence_template: service_log
  subscription_not_cancelled:
    family: subscription
    evidence_template: cancellation_audit
  transaction_not_recognized:
    family: fraud
    evidence_template: descriptor_history
```

## Disputed Amount Fixtures

Finance QA maintains fixed currency fixtures for validating statement rendering, ledger rounding, and acquirer export formatting. Amounts are represented without thousands separators in the canonical export format. The table below is intentionally mixed across merchants and currencies are assumed to be USD unless otherwise noted by the settlement profile.

| Fixture Amount | Ledger Bucket | Use Case |
|---:|---|---|
| $27104.18 | chargeback_principal | monthly aging report |
| $27219.77 | chargeback_principal | acquirer export |
| $27308.42 | chargeback_principal | evidence manifest |
| $27396.05 | chargeback_principal | settlement exception |
| $27482.63 | chargeback_principal | merchant statement |
| $27510.90 | chargeback_principal | reserve adjustment |
| $27594.31 | chargeback_principal | batch reconciliation |
| $27683.49 | chargeback_principal | dispute packet fixture |
| $27706.12 | chargeback_principal | ledger hold fixture |
| $27788.64 | chargeback_principal | portal display |
| $27841.29 | chargeback_principal | refund offset |
| $27903.56 | chargeback_principal | settlement preview |
| $27988.70 | chargeback_principal | statement export |
| $28042.15 | chargeback_principal | reserve release |
| $28119.38 | chargeback_principal | finance dashboard |
| $28206.94 | chargeback_principal | closeout report |

## Environment Configuration

The dispute services read payment and vault configuration from `config/dispute.env.example`. Values shown here are placeholders for local development and non-production validation. Environment variable names are stable across the dispute classifier, evidence builder, and acquirer reconciliation jobs.

```dotenv
ACQUIRER_BATCH_BUCKET=ledgerbridge-acquirer-dev
ACQUIRER_EXPORT_REGION=us-east-1
BILLING_LEDGER_SCHEMA=billing_core
CARD_BIN_LOOKUP_URL=https://binlookup.internal.example
CARD_NETWORK_ROUTING_MODE=sandbox
CARD_TOKEN_NAMESPACE=lb_dev_cards
CARD_VAULT_ENV=development
CARD_VAULT_KMS_KEY_ALIAS=alias/lb-card-vault-dev
CARD_VAULT_READ_TIMEOUT_MS=2500
DISPUTE_EVIDENCE_BUCKET=ledgerbridge-evidence-dev
DISPUTE_EXPORT_PREFIX=exports/disputes
DISPUTE_LEDGER_DRY_RUN=true
MERCHANT_PROFILE_CACHE_TTL=900
PAYMENT_GATEWAY_ENV=sandbox
SETTLEMENT_CUTOFF_TZ=America/New_York
VAULT_AUDIT_STREAM=ledgerbridge-vault-audit-dev
```

## Evidence Packet Contents

Evidence packets are generated as immutable manifests. Each manifest includes the dispute identifier, normalized reason symbol, disputed amount, merchant account, transaction timeline, and card-vault token reference. The packet builder does not store raw PAN data; it stores token metadata and vault audit references only.

Required manifest fields:

- `dispute_id`
- `merchant_account_id`
- `acquirer_name`
- `reason_code`
- `disputed_amount`
- `original_transaction_id`
- `capture_id`
- `authorization_id`
- `card_token_id`
- `vault_audit_event_id`
- `evidence_template`
- `ledger_hold_id`

## Reconciliation Notes

Acquirer files are reconciled against the billing ledger after intake normalization. The reconciliation job compares dispute principal, fees, reserve holds, and settlement offsets. Differences are written to the settlement exception report with the original acquirer dispute identifier preserved.

Common ledger buckets:

| Bucket | Description |
|---|---|
| chargeback_principal | Principal amount under dispute |
| chargeback_fee | Acquirer or network fee |
| reserve_hold | Temporary merchant reserve hold |
| reserve_release | Release of prior reserve hold |
| refund_offset | Refund already issued before dispute intake |
| settlement_adjustment | Net settlement movement |

## Operational Ownership

Billing engineering owns the classifier, export jobs, and vault integration. Finance operations owns intake review, evidence completeness, and settlement exception disposition. Risk analytics owns reason-code trend reporting and merchant-level dispute monitoring. Static fixtures in this repository are safe for local validation and do not contain live cardholder data.
