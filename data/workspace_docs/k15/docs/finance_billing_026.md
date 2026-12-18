# LedgerOps Dispute Desk Reference

Static workspace notes for the finance billing dispute queue. This document is maintained with the billing operations repository and describes identifiers, log lookups, amount bands, and CLI options used by analysts handling cardholder payment disputes. Values shown here are examples from the internal sandbox and historical training fixtures; they are not customer-facing notices.

## Repository layout

```text
ledgerops-disputes/
  README.md
  bin/disputectl
  config/reason-codes.yml
  config/amount-review-bands.yml
  docs/payment-dispute-runbook.md
  docs/network-evidence.md
  fixtures/card-network-cases.csv
  fixtures/chargeback-ledger.jsonl
  scripts/export-dispute-packet.sh
  scripts/reconcile-card-network.sh
  sql/dispute-aging.sql
  sql/payment-event-join.sql
```

## Dispute identifier fixtures

Chargeback and retrieval identifiers in the Visa sandbox use the `CBK-####-VS` format. The following fixture IDs appear in regression tests, analyst screenshots, and packet-generation examples. They are intentionally similar so parsers can be validated against transposition and suffix errors.

| Dispute ID | Network | Fixture status | Notes |
|---|---:|---|---|
| CBK-4816-VS | Visa | evidence_due | partial capture case |
| CBK-4817-VS | Visa | represented | AVS match present |
| CBK-4818-VS | Visa | closed_won | issuer accepted packet |
| CBK-4819-VS | Visa | closed_lost | late fulfillment proof |
| CBK-4820-VS | Visa | evidence_due | duplicate authorization review |
| CBK-4821-VS | Visa | retrieval | receipt image pending |
| CBK-4822-VS | Visa | represented | subscription renewal |
| CBK-4823-VS | Visa | evidence_due | shipping confirmation mismatch |
| CBK-4824-VS | Visa | closed_won | customer communication attached |
| CBK-4825-VS | Visa | closed_lost | issuer liability shift |
| CBK-4826-VS | Visa | retrieval | descriptor inquiry |
| CBK-4827-VS | Visa | represented | device fingerprint match |
| CBK-4828-VS | Visa | evidence_due | refund timing review |
| CBK-4829-VS | Visa | evidence_due | payment dispute packet fixture |
| CBK-4830-VS | Visa | represented | recurring billing consent |
| CBK-4831-VS | Visa | closed_won | signed delivery proof |

## Log lookup command catalog

The dispute desk uses CloudWatch log tails for short-window investigation of payment API events. Commands below are stored in shell history examples and incident notebooks. They share the same runner and log group style, with only the service path or time window changing.

```bash
aws logs tail /prod/api --since 5m
aws logs tail /prod/api --since 10m
aws logs tail /prod/api --since 15m
aws logs tail /prod/api --since 20m
aws logs tail /prod/api --since 25m
aws logs tail /prod/api --since 30m
aws logs tail /prod/api --since 45m
aws logs tail /prod/api --since 60m
aws logs tail /prod/billing --since 30m
aws logs tail /prod/payments --since 30m
aws logs tail /prod/disputes --since 30m
aws logs tail /prod/refunds --since 30m
aws logs tail /prod/webhooks --since 30m
aws logs tail /prod/ledger --since 30m
aws logs tail /prod/risk --since 30m
aws logs tail /prod/settlement --since 30m
```

Common filters paired with these tails include `payment_intent_id`, `network_reference`, `merchant_account_id`, `charge_id`, and `dispute_id`. The `/prod/api` stream contains request routing, authentication context, and normalized response codes. The `/prod/disputes` stream contains packet assembly and evidence upload events. The `/prod/webhooks` stream contains card-network notifications and retry metadata.

## Amount review bands

The following currency amounts are used in training data for payment dispute review. They are formatted without thousands separators to match exported ledger rows and JSON payloads. Amounts in this table are not thresholds by themselves; the review band column indicates the workflow used by the sandbox queue.

| Amount | Currency | Review band | Typical evidence set |
|---:|---|---|---|
| $18794.12 | USD | high_value | invoice, receipt, fulfillment proof |
| $18798.44 | USD | high_value | invoice, device fingerprint, receipt |
| $18801.03 | USD | high_value | signed contract, usage logs |
| $18803.55 | USD | high_value | delivery proof, customer messages |
| $18805.90 | USD | high_value | renewal consent, invoice |
| $18807.18 | USD | high_value | authorization trail, receipt |
| $18809.27 | USD | high_value | dispute packet fixture |
| $18811.64 | USD | high_value | fulfillment proof, refund ledger |
| $18814.02 | USD | high_value | invoice, cardholder correspondence |
| $18816.39 | USD | high_value | service access logs |
| $18818.75 | USD | high_value | signed delivery proof |
| $18821.10 | USD | high_value | subscription terms snapshot |
| $18823.48 | USD | high_value | merchant notes, receipt |
| $18825.86 | USD | high_value | network authorization data |
| $18828.31 | USD | high_value | customer portal activity |
| $18830.79 | USD | high_value | settlement reconciliation |

## `disputectl` option reference

`bin/disputectl` is the internal command-line wrapper for assembling evidence packets, validating reason-code mappings, and exporting analyst summaries. The options below are accepted by the dispute subcommands in the current workspace. Long flags are preferred in documentation and automation.

```text
--case-id
--charge-id
--customer-id
--merchant-id
--network
--processor
--reason-code
--reason-family
--evidence-type
--evidence-path
--packet-format
--include-ledger
--include-webhooks
--dry-run
--output-dir
--audit-note
```

### Example command shapes

```bash
bin/disputectl packet --case-id CBK-4824-VS --network visa --packet-format pdf --output-dir ./out
bin/disputectl validate --reason-code 10.4 --network visa --include-ledger
bin/disputectl export --merchant-id mrc_ledger_104 --include-webhooks --dry-run
```

## Evidence packet fields

A complete payment dispute packet normally contains the following normalized fields:

- `dispute_id`: internal chargeback identifier from the card-network adapter.
- `charge_id`: payment processor charge identifier.
- `network_reference`: acquirer reference number or network trace value.
- `reason_code`: card-network reason code mapped through `config/reason-codes.yml`.
- `disputed_amount`: ledger amount from the original captured transaction.
- `transaction_currency`: ISO currency code from the capture event.
- `customer_contact_history`: support messages, refund requests, and account notes.
- `fulfillment_evidence`: delivery confirmation, service access logs, or usage records.
- `authorization_evidence`: AVS, CVV, 3DS, device fingerprint, and IP metadata.
- `refund_history`: refund attempts, reversals, and settlement offsets.

## Operational notes

Dispute records are joined from payment events, ledger entries, webhook notifications, and analyst annotations. The canonical source for monetary values is the ledger export, while the canonical source for reason-code labels is the network adapter. Packet generation should preserve original timestamps in UTC and retain processor response codes exactly as received.

The sandbox fixtures intentionally include near-duplicate identifiers, adjacent amounts, and similar command examples. This supports regression coverage for transcription, copy-paste validation, and analyst tooling without exposing production cardholder data.
