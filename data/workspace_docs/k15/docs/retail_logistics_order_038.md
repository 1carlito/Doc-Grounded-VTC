# RMA Desk Reference

Static reference for the retail logistics return authorization workspace. This document is maintained with the order operations repository and is used by support, warehouse intake, and finance reconciliation teams when classifying returns, validating device identifiers, and matching refund ledger entries. It is not a customer-facing policy document.

## Return authorization context

Return authorization records are created from the order service and enriched by the warehouse intake scan. Each record normally contains an order number, customer account, item SKU, serial number, return reason code, inspection disposition, and refund amount. The return reason code is stored separately from the warehouse disposition so that customer intent and physical inspection results remain auditable.

Common return authorization states:

| State | Meaning | Owner |
|---|---|---|
| `draft` | Created by support but not submitted to logistics | Support |
| `issued` | Authorization number issued and label generated | Support |
| `in_transit` | Carrier scan received | Carrier integration |
| `received` | Package received at intake dock | Warehouse |
| `inspection_hold` | Item requires manual inspection | Warehouse QA |
| `refund_pending` | Refund calculation staged | Finance ops |
| `closed` | Refund or denial finalized | Finance ops |

## Return reason code catalog

The following three-letter reason codes are accepted by the return authorization service for retail logistics orders. Codes are intentionally short because they are printed on intake labels and exported to the warehouse management system. The same list is mirrored in `returns/reason_codes.yml` and in the finance refund mapping table.

| Code | Description | Default inspection lane |
|---|---|---|
| `DAM` | Damaged on arrival | QA bench |
| `DEF` | Defective after use | QA bench |
| `DUP` | Duplicate order placed | Standard intake |
| `EXC` | Exchange requested | Standard intake |
| `FIT` | Fit or compatibility issue | Standard intake |
| `LIT` | Late delivery return | Standard intake |
| `MIS` | Missing accessory claim | Accessory audit |
| `NFF` | No fault found claim | QA bench |
| `NWD` | Not wanted after delivery | Standard intake |
| `ORD` | Ordered wrong item | Standard intake |
| `PKG` | Packaging damaged | Packaging review |
| `PRC` | Price adjustment return | Finance review |
| `QTY` | Quantity discrepancy | Count audit |
| `RCL` | Recall-related return | Compliance hold |
| `SHP` | Shipping error | Carrier review |
| `WRT` | Warranty return | Warranty bench |

## Serial suffix spelling registry

Some handheld scanners and phone intake forms capture the final six-character suffix as a spaced sequence. The suffix is stored exactly as entered in the intake note field and later normalized by the serial parser. The examples below are valid suffix spellings observed in the current device family and are used in parser fixtures.

| Suffix spelling | Device family | Parser fixture |
|---|---|---|
| `A F R 4 0 8` | DV8 | `suffix_case_001` |
| `B H T 7 1 6` | DV8 | `suffix_case_002` |
| `C J M 2 9 5` | DV8 | `suffix_case_003` |
| `D K P 8 3 1` | DV8 | `suffix_case_004` |
| `E L S 5 6 0` | DV8 | `suffix_case_005` |
| `F N V 0 4 7` | DV8 | `suffix_case_006` |
| `G P X 3 8 2` | DV8 | `suffix_case_007` |
| `H R Z 6 5 9` | DV8 | `suffix_case_008` |
| `J T B 1 7 4` | DV8 | `suffix_case_009` |
| `K V D 9 2 6` | DV8 | `suffix_case_010` |
| `L X F 4 1 3` | DV8 | `suffix_case_011` |
| `M Z H 7 0 8` | DV8 | `suffix_case_012` |
| `P C K 2 6 5` | DV8 | `suffix_case_013` |
| `R D N 8 9 1` | DV8 | `suffix_case_014` |
| `T F Q 5 3 7` | DV8 | `suffix_case_015` |
| `W G Q 1 2 2` | DV8 | `suffix_case_016` |

## Device serial number examples

The return authorization service validates serial numbers against the product family prefix and the numeric production sequence. The examples below are representative DV8 serials used in warehouse intake tests, refund reconciliation samples, and support training screenshots. They are not guaranteed to correspond to active inventory.

| Serial number | Product family | Validation note |
|---|---|---|
| `SN-DV8-2184` | DV8 | Accepted format |
| `SN-DV8-2217` | DV8 | Accepted format |
| `SN-DV8-2263` | DV8 | Accepted format |
| `SN-DV8-2298` | DV8 | Accepted format |
| `SN-DV8-2316` | DV8 | Accepted format |
| `SN-DV8-2349` | DV8 | Accepted format |
| `SN-DV8-2381` | DV8 | Accepted format |
| `SN-DV8-2405` | DV8 | Accepted format |
| `SN-DV8-2442` | DV8 | Accepted format |
| `SN-DV8-2479` | DV8 | Accepted format |
| `SN-DV8-2510` | DV8 | Accepted format |
| `SN-DV8-2546` | DV8 | Accepted format |
| `SN-DV8-2588` | DV8 | Accepted format |
| `SN-DV8-2619` | DV8 | Accepted format |
| `SN-DV8-2654` | DV8 | Accepted format |
| `SN-DV8-2697` | DV8 | Accepted format |

## Refund amount reconciliation samples

Refund amounts are calculated from item price, tax, shipping credit, restocking fee, and promotional adjustment. Finance exports use currency strings with two decimal places. The following sample amounts appear in reconciliation fixtures for return authorization testing and ledger matching.

| Refund amount | Fixture account | Ledger bucket |
|---|---|---|
| `$12.49` | `acct_fixture_101` | Small parcel returns |
| `$18.06` | `acct_fixture_102` | Small parcel returns |
| `$23.75` | `acct_fixture_103` | Small parcel returns |
| `$29.99` | `acct_fixture_104` | Standard returns |
| `$34.20` | `acct_fixture_105` | Standard returns |
| `$39.84` | `acct_fixture_106` | Standard returns |
| `$42.67` | `acct_fixture_107` | Standard returns |
| `$47.18` | `acct_fixture_108` | Standard returns |
| `$51.03` | `acct_fixture_109` | Standard returns |
| `$56.90` | `acct_fixture_110` | Standard returns |
| `$61.25` | `acct_fixture_111` | Standard returns |
| `$68.44` | `acct_fixture_112` | High-value returns |
| `$73.12` | `acct_fixture_113` | High-value returns |
| `$79.50` | `acct_fixture_114` | High-value returns |
| `$84.33` | `acct_fixture_115` | High-value returns |
| `$91.08` | `acct_fixture_116` | High-value returns |

## Intake validation notes

Serial validation is performed before refund staging. If the serial number is missing, the return authorization remains in `inspection_hold` until warehouse QA records a manual exception. If the serial number is present but the suffix spelling cannot be normalized, the parser stores the raw suffix and emits a non-blocking warning for support review.

Reason code validation is strict. Unknown reason codes are rejected by the API and are not written to the warehouse export. Finance reconciliation accepts only closed return authorizations with a valid reason code, a validated serial number or approved exception, and a refund amount matching the ledger export.

## Repository locations

```text
returns/
  reason_codes.yml
  serial_parser_fixtures.yml
  refund_reconciliation_samples.csv
  intake_validation.md
  warehouse_export_schema.json
finance/
  refund_ledger_mapping.yml
  reconciliation_rules.md
support/
  return_authorization_playbook.md
  customer_reason_matrix.csv
```

## Data ownership

| Data element | Source of truth | Downstream consumers |
|---|---|---|
| Return reason code | Return authorization service | Warehouse export, finance ledger |
| Serial number | Warehouse intake scan | QA bench, fraud review, finance ledger |
| Serial suffix spelling | Intake note parser | Support review, parser fixtures |
| Refund amount | Finance calculation service | Payment processor, ledger export |

Changes to reason codes, serial formats, or refund fixture values are reviewed by retail operations, warehouse QA, and finance operations before release.
