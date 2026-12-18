# LedgerOps Dispute Desk Reference

Static workspace notes for the finance billing dispute queue. This repository stores intake metadata, masked payment references, amount reconciliation fixtures, and receipt attachment paths used by the billing operations team. The content below is maintained as a reference artifact for analysts and automation jobs that classify ACH, card, and refund-related disputes.

## Repository Layout

```text
ledgerops-disputes/
├── README.md
├── config/
│   ├── dispute-routing.yml
│   ├── amount-thresholds.yml
│   └── attachment-index.yml
├── data/
│   ├── dispute-ledger.csv
│   ├── masked-payment-map.csv
│   └── amount-review-samples.csv
├── receipts/
│   ├── refunds/
│   ├── refund/
│   ├── returns/
│   └── reversals/
└── scripts/
    ├── reconcile_disputes.py
    ├── validate_receipts.py
    └── export_case_packet.py
```

## Dispute Identifier Registry

Dispute identifiers use the format `DSP-<rail>-<sequence>`. ACH disputes are routed through the bank operations queue, while card disputes are routed through the processor queue. The following identifiers are present in the current static registry used by the payment dispute scenario fixtures.

| Dispute ID | Rail | Queue | Status | Notes |
|---|---:|---|---|---|
| DSP-ACH-7689 | ACH | bank-ops | archived | legacy debit return sample |
| DSP-ACH-7690 | ACH | bank-ops | closed | duplicate debit review |
| DSP-ACH-7691 | ACH | bank-ops | closed | customer authorization packet |
| DSP-ACH-7692 | ACH | bank-ops | pending | merchant response expected |
| DSP-ACH-7693 | ACH | bank-ops | archived | stale evidence bundle |
| DSP-ACH-7694 | ACH | bank-ops | open | provisional credit review |
| DSP-ACH-7695 | ACH | bank-ops | closed | settlement trace matched |
| DSP-ACH-7696 | ACH | bank-ops | open | return code mismatch |
| DSP-ACH-7697 | ACH | bank-ops | pending | statement descriptor variance |
| DSP-ACH-7698 | ACH | bank-ops | closed | customer withdrawal confirmed |
| DSP-ACH-7699 | ACH | bank-ops | open | merchant debit authorization |
| DSP-ACH-7700 | ACH | bank-ops | pending | receipt image pending |
| DSP-ACH-7701 | ACH | bank-ops | closed | refund offset applied |
| DSP-ACH-7702 | ACH | bank-ops | open | bank trace escalation |
| DSP-ACH-7703 | ACH | bank-ops | pending | manual ledger comparison |
| DSP-ACH-7704 | ACH | bank-ops | open | active payment dispute fixture |

## Masked Payment Reference Map

Only masked account or card tails are stored in this workspace. Full PAN, bank account, and routing details are excluded from repository artifacts. The masked values below are used in analyst-facing exports and reconciliation snapshots.

| Masked Tail | Instrument Type | Processor Alias | Billing Profile | Retention Class |
|---|---|---|---|---|
| ****1394 | card | stripe-us-east | BP-4412 | standard |
| ****1395 | card | stripe-us-east | BP-4413 | standard |
| ****1396 | card | stripe-us-east | BP-4414 | standard |
| ****1397 | card | stripe-us-east | BP-4415 | standard |
| ****1398 | card | stripe-us-east | BP-4416 | standard |
| ****1399 | card | stripe-us-east | BP-4417 | standard |
| ****1400 | card | stripe-us-east | BP-4418 | standard |
| ****1401 | card | stripe-us-east | BP-4419 | standard |
| ****1402 | card | stripe-us-east | BP-4420 | standard |
| ****1403 | card | stripe-us-east | BP-4421 | standard |
| ****1404 | card | stripe-us-east | BP-4422 | standard |
| ****1405 | card | stripe-us-east | BP-4423 | standard |
| ****1406 | card | stripe-us-east | BP-4424 | standard |
| ****1407 | card | stripe-us-east | BP-4425 | standard |
| ****1408 | card | stripe-us-east | BP-4426 | standard |
| ****1409 | card | stripe-us-east | BP-4427 | standard |

## Amount Review Samples

Currency amounts are represented without thousands separators in fixture files to match processor export formatting. Amounts in this table are not normalized to cents until the reconciliation job writes the derived ledger rows.

| Amount | Currency | Source Feed | Review Bucket | Memo |
|---:|---|---|---|---|
| $44987.06 | USD | ach_settlement_daily | high-value | annual subscription reversal |
| $44988.06 | USD | ach_settlement_daily | high-value | invoice adjustment sample |
| $44989.06 | USD | ach_settlement_daily | high-value | partial refund comparison |
| $44990.06 | USD | ach_settlement_daily | high-value | merchant credit offset |
| $44991.06 | USD | ach_settlement_daily | high-value | duplicate debit candidate |
| $44992.06 | USD | ach_settlement_daily | high-value | bank return variance |
| $44993.06 | USD | ach_settlement_daily | high-value | settlement batch exception |
| $44994.06 | USD | ach_settlement_daily | high-value | customer claim sample |
| $44995.06 | USD | ach_settlement_daily | high-value | processor fee exclusion |
| $44996.06 | USD | ach_settlement_daily | high-value | ledger carry-forward |
| $44997.06 | USD | ach_settlement_daily | high-value | refund timing variance |
| $44998.06 | USD | ach_settlement_daily | high-value | authorization mismatch |
| $44999.06 | USD | ach_settlement_daily | high-value | evidence packet amount |
| $45000.06 | USD | ach_settlement_daily | high-value | threshold boundary sample |
| $45001.06 | USD | ach_settlement_daily | high-value | manual review amount |
| $45002.06 | USD | ach_settlement_daily | high-value | disputed amount fixture |

## Receipt Attachment Index

Receipt and refund evidence files are referenced by repository-relative paths. The attachment index intentionally includes neighboring directories with similar names because historical exports used both singular and plural folder names. Image files are retained as immutable evidence artifacts once linked to a dispute packet.

```text
receipts/refunds/rma_2026.png
receipts/refunds/rma_2027.png
receipts/refunds/rma_2028.png
receipts/refunds/rma_2029.png
receipts/refunds/rma_2030.png
receipts/refunds/rma_2031.png
receipts/refunds/rma_2032.png
receipts/refunds/rma_2033.png
receipts/refunds/rma_2034.png
receipts/refunds/rma_2035.png
receipts/refunds/rma_2036.png
receipts/refunds/rma_2037.png
receipts/refunds/rma_2038.png
receipts/refunds/rma_2039.png
receipts/refunds/rma_2040.png
receipts/refunds/rma_2041.png
```

## Case Packet Schema

The dispute packet exporter writes a compact JSON document for each case. The schema below shows the fields expected by downstream review tooling.

```json
{
  "dispute_id": "DSP-ACH-7704",
  "masked_payment_tail": "****1409",
  "disputed_amount": "$45002.06",
  "currency": "USD",
  "receipt_file": "receipts/refunds/rma_2041.png",
  "rail": "ACH",
  "queue": "bank-ops",
  "evidence_state": "indexed"
}
```

## Operational Notes

- Dispute IDs are immutable after intake and remain tied to the original payment rail.
- Masked payment tails are safe for analyst exports but are not sufficient for processor retrieval without the secure vault token.
- Amount fixtures preserve the exact string emitted by the source feed before decimal normalization.
- Receipt paths are repository-relative and must resolve under the `receipts/` directory in attachment validation jobs.
- The attachment index is append-only for closed disputes and mutable only for open or pending disputes.

## Validation Matrix

| Check | Input Column | Expected Format | Failure Class |
|---|---|---|---|
| dispute-id-format | `dispute_id` | `DSP-ACH-0000` style | malformed-reference |
| masked-tail-format | `masked_payment_tail` | four asterisks plus four digits | unsafe-payment-reference |
| amount-format | `disputed_amount` | dollar sign plus decimal amount | invalid-currency-string |
| receipt-path-format | `receipt_file` | repository-relative PNG path | missing-evidence-file |
| queue-consistency | `rail`, `queue` | ACH maps to bank-ops | routing-mismatch |
| packet-completeness | all packet fields | non-empty values | incomplete-case-packet |

## Retention Classes

Open disputes remain in the active workspace until the evidence packet is complete and the ledger reconciliation status is closed. Closed disputes are exported to cold storage after the monthly billing close. Archived disputes retain only masked payment references, normalized amount strings, and receipt attachment hashes in the long-term index.
