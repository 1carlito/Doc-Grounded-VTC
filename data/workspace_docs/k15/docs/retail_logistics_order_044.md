# Return Authorization Desk Reference

Repository: `retail-ops/returns-authorizations`  
Scenario coverage: customer return authorization, warehouse intake, refund validation, and exception coding for marketplace and direct-to-consumer orders.

This document is a static reference for the returns desk, store support queue, and logistics reconciliation jobs. It defines the codes, serial formats, and refund bands used by the return authorization workflow. Values listed here are used by the intake form, the warehouse scan station, and the nightly settlement export.

## 1. Return authorization lifecycle

A return authorization record is created when an order line is eligible for return and the customer service agent or self-service portal captures the reason, item condition, serial evidence, and expected refund. The record remains in `pending_intake` until the carrier scan or store counter receipt is matched. After inspection, the record moves to `approved_refund`, `partial_refund`, `exchange_only`, or `denied`.

Primary systems:

| System | Purpose | Owner |
|---|---|---|
| `returns-api` | Creates and updates authorization records | Retail Platform |
| `warehouse-scan` | Captures carton, SKU, and serial evidence | Logistics Engineering |
| `refund-ledger` | Posts approved refund amounts | Finance Systems |
| `csr-console` | Agent-facing return review screen | Customer Operations |
| `settlement-exporter` | Sends nightly refund and adjustment files | Revenue Accounting |

## 2. Return reason code catalog

Reason codes are stored as uppercase hyphenated identifiers. The first segment identifies the return authorization family and the second segment identifies the operational reason. These values appear in the `reason_code` field on the authorization record and in the warehouse exception feed.

| Reason code | Description | Default disposition |
|---|---|---|
| RMA-DAMAGED | Item arrived with visible damage or broken packaging | Inspect and refund |
| RMA-WRONG | Customer received a different item than ordered | Inspect and replace |
| RMA-DEFECT | Product failed during the standard return window | Inspect and refund |
| RMA-MISSING | Shipment was missing an accessory or component | Review kit contents |
| RMA-DUPLICATE | Duplicate order or duplicate shipment was received | Inspect and restock |
| RMA-LATE | Return request is outside the normal window but eligible by policy exception | Supervisor review |
| RMA-UNOPENED | Customer returned unopened merchandise | Restock after scan |
| RMA-OPENBOX | Open-box return with no reported defect | Inspect and grade |
| RMA-EXCHANGE | Customer requested exchange instead of refund | Route to exchange queue |
| RMA-RECALL | Return associated with a product recall notice | Quarantine |
| RMA-FRAUD | Return requires fraud review before refund | Hold |
| RMA-CARRIER | Carrier-related delivery or pickup issue | Carrier claim review |
| RMA-PRICE | Customer return tied to price adjustment dispute | Finance review |
| RMA-GIFT | Gift return without original purchaser refund | Store credit |
| RMA-WARRANTY | Warranty-backed return after retail window | Warranty desk |
| RMA-CANCELLED | Authorization cancelled before item receipt | Close without refund |

## 3. Serial suffix spelling reference

Some serialized products include a six-token suffix captured verbally by agents and visually by warehouse staff. The suffix is stored with spaces between each token to preserve the exact sequence. The following suffixes are valid examples for the current product families and are used in QA fixtures, scan station validation, and manual review notes.

| Serial suffix | Product family | Validation note |
|---|---|---|
| Y Q I 1 2 4 | Power bank accessory batch | Accepts mixed letter and digit tokens |
| Y Q I 1 2 5 | Power bank accessory batch | Adjacent suffix in same carton series |
| Y Q I 1 3 4 | Power bank accessory batch | Adjacent suffix in same carton series |
| Y Q J 1 2 4 | Power bank accessory batch | Letter variation in third token |
| Y O I 1 2 4 | Power bank accessory batch | Letter variation in second token |
| Y Q I 7 2 4 | Power bank accessory batch | Digit variation in fourth token |
| Y Q I 1 Z 4 | Power bank accessory batch | Alphanumeric fifth token |
| Y Q I 1 2 A | Power bank accessory batch | Alphanumeric sixth token |
| Y Q L 1 2 4 | Power bank accessory batch | Letter variation in third token |
| Y G I 1 2 4 | Power bank accessory batch | Letter variation in second token |
| Y Q I 1 8 4 | Power bank accessory batch | Digit variation in fifth token |
| Y Q I 1 2 9 | Power bank accessory batch | Digit variation in sixth token |
| Y Q I I 2 4 | Power bank accessory batch | Ambiguous fourth token retained as entered |
| Y Q 1 1 2 4 | Power bank accessory batch | Ambiguous third token retained as entered |
| Y K I 1 2 4 | Power bank accessory batch | Letter variation in second token |
| Y Q I 1 2 7 | Power bank accessory batch | Adjacent suffix in same carton series |

## 4. Serialized product number examples

The scan station stores the full serial number in `serial_number`. Product serials for the PB7 family use the `SN-PB7-####` format. The examples below are maintained for validation tests, manual lookup training, and exception reconciliation.

| Serial number | SKU family | Intake handling |
|---|---|---|
| SN-PB7-2689 | PB7 portable battery | Standard scan |
| SN-PB7-2690 | PB7 portable battery | Standard scan |
| SN-PB7-2691 | PB7 portable battery | Standard scan |
| SN-PB7-2692 | PB7 portable battery | Standard scan |
| SN-PB7-2693 | PB7 portable battery | Standard scan |
| SN-PB7-2694 | PB7 portable battery | Standard scan |
| SN-PB7-2695 | PB7 portable battery | Standard scan |
| SN-PB7-2696 | PB7 portable battery | Standard scan |
| SN-PB7-2697 | PB7 portable battery | Standard scan |
| SN-PB7-2698 | PB7 portable battery | Standard scan |
| SN-PB7-2699 | PB7 portable battery | Standard scan |
| SN-PB7-2700 | PB7 portable battery | Standard scan |
| SN-PB7-2701 | PB7 portable battery | Standard scan |
| SN-PB7-2702 | PB7 portable battery | Standard scan |
| SN-PB7-2703 | PB7 portable battery | Standard scan |
| SN-PB7-2704 | PB7 portable battery | Standard scan |

## 5. Refund amount bands

Refund amounts are represented as currency strings in customer-facing notes and as decimal values in ledger exports. The table below lists common refund amounts for PB7 accessory returns, including tax-inclusive and promotion-adjusted totals. These values are used in fixture data and reconciliation examples.

| Refund amount | Typical source | Ledger treatment |
|---|---|---|
| $119.99 | Promotional sale price | Refund principal |
| $124.99 | Regional markdown price | Refund principal |
| $126.49 | Sale price plus partial tax | Refund principal and tax |
| $127.99 | Loyalty discount adjustment | Refund principal |
| $128.49 | Split tender adjustment | Refund principal |
| $128.99 | Coupon-adjusted total | Refund principal |
| $129.49 | Tax variance total | Refund principal and tax |
| $129.99 | Standard PB7 retail refund | Refund principal |
| $130.49 | Local tax rounded total | Refund principal and tax |
| $130.99 | Marketplace fee-inclusive total | Refund principal and fee |
| $131.49 | Extended region tax total | Refund principal and tax |
| $131.99 | Gift wrap reversal included | Refund principal and service reversal |
| $132.49 | Shipping concession included | Refund principal and concession |
| $132.99 | Manual goodwill adjustment | Refund principal and adjustment |
| $134.99 | Bundle allocation refund | Refund principal |
| $139.99 | Full-price legacy catalog refund | Refund principal |

## 6. Authorization record shape

The return authorization service stores records in JSON. The following example shows the fields used by the intake and refund jobs. Values are illustrative and may be replaced by production data during export.

```json
{
  "authorization_id": "RA-2026-044-EXAMPLE",
  "order_id": "ORD-RET-EXAMPLE",
  "line_id": "LINE-1",
  "reason_code": "RMA-OPENBOX",
  "serial_number": "SN-PB7-2696",
  "serial_suffix": "Y Q I 1 2 5",
  "refund_amount_display": "$128.99",
  "currency": "USD",
  "status": "pending_intake",
  "inspection_required": true
}
```

## 7. Intake validation notes

- Reason codes must match the catalog exactly and are not normalized from free text.
- Serial suffix values preserve spaces between tokens for auditability.
- PB7 serial numbers are matched against the product registry before refund approval.
- Refund amounts shown in the console must match the ledger-calculated amount before settlement export.
- Manual overrides require a supervisor note and are retained in the authorization history.

## 8. Operational ownership

| Area | Queue | Escalation |
|---|---|---|
| Customer return eligibility | `csr-return-review` | Customer Operations Lead |
| Warehouse serial mismatch | `wh-intake-exceptions` | Logistics Supervisor |
| Refund amount mismatch | `finance-refund-review` | Revenue Accounting |
| Fraud or abuse signal | `risk-return-hold` | Risk Operations |
| Product recall return | `recall-quarantine` | Product Safety |

## 9. Data retention

Return authorization records are retained for seven fiscal years. Scan images and carton photos are retained for eighteen months unless attached to a fraud, warranty, or carrier claim. Ledger exports are retained according to finance retention policy and are immutable after settlement close.
