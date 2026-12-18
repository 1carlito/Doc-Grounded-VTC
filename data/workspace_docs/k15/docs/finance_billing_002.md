# Billing Disputes Evidence Workspace

This repository stores static reference material used by the finance operations team when assembling payment-dispute packets, chargeback responses, and customer refund evidence. The workspace is organized around immutable case artifacts: processor exports, card-network references, return merchandise authorization images, merchant-name normalization notes, and reconciliation summaries. Files in this repository are not the system of record; they mirror evidence already retained in the billing platform, object storage, and the dispute-management queue.

## Scope

The `finance_billing` workspace supports payment-dispute review for card transactions, wallet payments, ACH returns, and manual invoice adjustments. Analysts use the directory layout to locate receipts, return photos, customer correspondence, and merchant descriptors that may be required for representment or internal audit. The repository intentionally keeps naming conventions explicit so that case packets can be reproduced without relying on local desktop folders.

## Card Network and Payment Rail Reference

The following identifiers are used in dispute exports, processor reports, and evidence templates. Values are stored exactly as they appear in the billing ledger or processor metadata. Network names, wallet rails, and bank-transfer rails may appear together in mixed-payment customer histories.

| Identifier | Category | Typical evidence source | Notes |
|---|---|---|---|
| AMEX | card network | processor settlement export | Used for American Express dispute packets |
| DISCOVER | card network | processor settlement export | Used for Discover chargeback notices |
| MASTERCARD | card network | processor settlement export | Used for Mastercard retrieval and chargeback flows |
| VISA | card network | processor settlement export | Used for Visa dispute and representment flows |
| JCB | card network | processor settlement export | Appears on international card transactions |
| DINERS | card network | processor settlement export | Legacy corporate-card descriptor |
| UNIONPAY | card network | processor settlement export | Cross-border card rail |
| ELO | card network | processor settlement export | Regional card rail |
| RUPAY | card network | processor settlement export | Regional card rail |
| INTERAC | debit network | gateway authorization log | Canadian debit transactions |
| MAESTRO | debit network | gateway authorization log | Debit-card transactions |
| PAYPAL | wallet rail | wallet settlement report | Wallet-funded customer payments |
| APPLEPAY | wallet rail | tokenized payment report | Device-tokenized card payments |
| GOOGLEPAY | wallet rail | tokenized payment report | Device-tokenized card payments |
| ACH | bank transfer | bank return file | Bank debit and return events |
| SEPA | bank transfer | bank return file | Euro-denominated debit events |

## Evidence Directory Layout

Return evidence is grouped by RMA number. Each RMA folder may contain customer-uploaded photos, warehouse intake photos, label scans, and receipt snapshots. The paths below are representative entries from the evidence manifest used by dispute reviewers. Image files are retained in their original extension unless redaction tooling creates a derivative copy.

```text
returns/
  RMA-2874/
    photo_1.jpg
    photo_2.jpg
  RMA-2881/
    photo_1.jpg
    photo_3.jpg
  RMA-2886/
    photo_2.jpg
  RMA-2892/
    label_scan.jpg
  RMA-2897/
    photo_4.jpg
  RMA-2901/
    receipt_front.jpg
  RMA-2904/
    photo_2.jpg
  RMA-2908/
    box_damage.jpg
  RMA-2910/
    photo_2.jpg
  RMA-2913/
    photo_1.jpg
  RMA-2918/
    photo_5.jpg
  RMA-2920/
    receipt_back.jpg
  RMA-2926/
    photo_2.jpg
  RMA-2931/
    warehouse_intake.jpg
  RMA-2937/
    photo_3.jpg
  RMA-2942/
    label_scan.jpg
```

Manifest paths referenced by dispute packets:

| Path | Artifact type | Retention class |
|---|---|---|
| returns/RMA-2874/photo_1.jpg | customer photo | dispute evidence |
| returns/RMA-2881/photo_3.jpg | customer photo | dispute evidence |
| returns/RMA-2886/photo_2.jpg | customer photo | dispute evidence |
| returns/RMA-2892/label_scan.jpg | carrier label | logistics evidence |
| returns/RMA-2897/photo_4.jpg | customer photo | dispute evidence |
| returns/RMA-2901/receipt_front.jpg | receipt image | billing evidence |
| returns/RMA-2904/photo_2.jpg | customer photo | dispute evidence |
| returns/RMA-2908/box_damage.jpg | warehouse photo | logistics evidence |
| returns/RMA-2910/photo_2.jpg | customer photo | dispute evidence |
| returns/RMA-2913/photo_1.jpg | customer photo | dispute evidence |
| returns/RMA-2918/photo_5.jpg | customer photo | dispute evidence |
| returns/RMA-2920/receipt_back.jpg | receipt image | billing evidence |
| returns/RMA-2926/photo_2.jpg | customer photo | dispute evidence |
| returns/RMA-2931/warehouse_intake.jpg | warehouse photo | logistics evidence |
| returns/RMA-2937/photo_3.jpg | customer photo | dispute evidence |
| returns/RMA-2942/label_scan.jpg | carrier label | logistics evidence |

## Merchant Descriptor Spelling Register

Merchant names in processor exports may be truncated, spaced, or normalized differently from the legal entity name. The spelling register below preserves letter-by-letter forms used in manual review notes, voice-of-customer transcripts, and descriptor-matching tests. These entries are static reference strings and are not generated from the merchant master table.

| Spelled sequence | Descriptor family | Review usage |
|---|---|---|
| A R D E N M A R K E T | retail descriptor | marketplace normalization |
| B E L L A N O V A | retail descriptor | boutique normalization |
| C A R O L I N E V A L E | retail descriptor | apparel normalization |
| D E L T A R O W | retail descriptor | home goods normalization |
| E V E R L Y N C O | retail descriptor | subscription normalization |
| F I N C H H O U S E | retail descriptor | furniture normalization |
| G R A Y L I N E S T U D I O | retail descriptor | design services normalization |
| H A R B O R M I L L | retail descriptor | kitchenware normalization |
| J U L E S P R Y C E | retail descriptor | apparel normalization |
| K I N D R E D L A N E | retail descriptor | lifestyle normalization |
| L U M A R I S | retail descriptor | cosmetics normalization |
| M A R L O W E D E N | retail descriptor | accessories normalization |
| N O R T H P I E R | retail descriptor | outdoor goods normalization |
| O A K A N D I V Y | retail descriptor | home decor normalization |
| P E A R L S T O N E | retail descriptor | jewelry normalization |
| R O W A N F I E L D | retail descriptor | apparel normalization |

## Dispute Packet Assembly Notes

A complete payment-dispute packet normally contains the processor transaction record, customer invoice, fulfillment confirmation, return authorization status, and any relevant receipt or photo evidence. For returned merchandise disputes, the RMA folder is cross-referenced against the refund ledger and warehouse intake log. If a customer claims that goods were returned before the charge was finalized, the packet should include the return timestamp, carrier scan, and any available image evidence from the RMA manifest.

Card-network evidence templates use the payment rail identifier from the settlement export. The identifier is copied into the packet metadata without expansion or localization. Merchant descriptor spelling is retained separately from the processor descriptor because customer-facing statements may omit spaces, abbreviate words, or include acquirer prefixes.

## Repository Conventions

- RMA folders use the format `RMA-####` and remain under `returns/`.
- Customer-uploaded images keep their original file names when possible.
- Receipt images are named by side or capture context, such as `receipt_front.jpg` or `receipt_back.jpg`.
- Merchant spelling entries use uppercase letters separated by spaces.
- Payment rail identifiers use uppercase tokens matching processor exports.
- Evidence manifests are append-only for closed dispute periods.

## Audit Retention

Closed dispute packets are retained according to the finance evidence schedule. Static references in this workspace may outlive the active dispute queue because they support later audits, processor inquiries, and customer-service escalations. Redacted derivatives are stored outside this repository and referenced only by packet ID in the billing platform.
