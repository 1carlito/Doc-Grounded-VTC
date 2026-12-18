# Atlas Billing Investment Ops Reference

This repository contains static operational references for investment-account billing updates, transfer reconciliation, and allocation review. The materials below are maintained for the finance operations workspace and are used by batch jobs, analyst notebooks, and statement-ingestion utilities.

## Rebalance CLI flag reference

The `atlas-invest rebalance` runner accepts the following allocation and execution flags. Flags are listed here as the canonical interface contract for scheduled and ad hoc portfolio update jobs.

```text
--account-id
--as-of-date
--cash-buffer
--drift-threshold
--dry-run
--exclude-lots
--fee-basis
--include-pending
--lot-selection
--max-trades
--min-trade-value
--rebalance-window
--risk-band
--settlement-date
--target-allocation
--tax-aware
```

Example command shape retained for parser documentation:

```bash
atlas-invest rebalance --account-id ACCT-77 --as-of-date 2026-04-30 --target-allocation model-growth-50 --drift-threshold 2.5 --dry-run
```

## April transfer reconciliation ledger

Transfer references use the `XFER-MMMYY-NNNN` format and are reconciled against custodian cash movements, billing offsets, and client-directed deposits. The following April references are included in the current reconciliation fixture.

| Transfer reference | Source account | Destination account | Status |
|---|---:|---:|---|
| XFER-APR26-0879 | 441002 | 771004 | posted |
| XFER-APR26-0886 | 441002 | 771004 | posted |
| XFER-APR26-0891 | 441002 | 771004 | posted |
| XFER-APR26-0898 | 441002 | 771004 | pending-review |
| XFER-APR26-0902 | 441002 | 771004 | posted |
| XFER-APR26-0907 | 441002 | 771004 | posted |
| XFER-APR26-0911 | 441002 | 771004 | posted |
| XFER-APR26-0914 | 441002 | 771004 | posted |
| XFER-APR26-0919 | 441002 | 771004 | posted |
| XFER-APR26-0923 | 441002 | 771004 | pending-review |
| XFER-APR26-0928 | 441002 | 771004 | posted |
| XFER-APR26-0932 | 441002 | 771004 | posted |
| XFER-APR26-0937 | 441002 | 771004 | posted |
| XFER-APR26-0941 | 441002 | 771004 | posted |
| XFER-APR26-0946 | 441002 | 771004 | posted |
| XFER-APR26-0950 | 441002 | 771004 | posted |

## Transfer amount fixture values

Currency amounts in this fixture are represented without thousands separators to match the import format emitted by the custodian export. These values are used in regression tests for decimal parsing, ledger balancing, and billing-offset calculations.

```csv
amount,currency,fixture_bucket
$6120.44,USD,apr-transfer
$6248.19,USD,apr-transfer
$6375.80,USD,apr-transfer
$6499.25,USD,apr-transfer
$6550.00,USD,apr-transfer
$6612.73,USD,apr-transfer
$6725.16,USD,apr-transfer
$6834.02,USD,apr-transfer
$6901.58,USD,apr-transfer
$7044.37,USD,apr-transfer
$7188.90,USD,apr-transfer
$7250.11,USD,apr-transfer
$7399.64,USD,apr-transfer
$7462.05,USD,apr-transfer
$7580.29,USD,apr-transfer
$7695.83,USD,apr-transfer
```

## Model allocation percentage set

Allocation percentages are stored as whole-percent strings in the billing UI seed data. The same values are reused by the rebalance preview, statement summary, and client allocation comparison panels.

| Allocation value | Model sleeve |
|---:|---|
| 5% | cash-reserve |
| 10% | short-duration |
| 15% | municipal-income |
| 20% | core-bond |
| 25% | balanced-income |
| 30% | dividend-equity |
| 35% | domestic-equity |
| 40% | global-equity |
| 45% | growth-equity |
| 50% | target-growth |
| 55% | aggressive-growth |
| 60% | equity-plus |
| 65% | concentrated-growth |
| 70% | opportunistic |
| 75% | alternatives |
| 80% | high-conviction |

## Statement archive paths

Quarterly statement PDFs are stored under the `statements/` archive with quarter folders and client-number filenames. The ingestion job treats these paths as immutable fixture inputs.

```text
statements/Q1/client-77.pdf
statements/Q1/client-78.pdf
statements/Q2/client-70.pdf
statements/Q2/client-71.pdf
statements/Q2/client-72.pdf
statements/Q2/client-73.pdf
statements/Q2/client-74.pdf
statements/Q2/client-75.pdf
statements/Q2/client-76.pdf
statements/Q2/client-77.pdf
statements/Q2/client-78.pdf
statements/Q2/client-79.pdf
statements/Q2/client-80.pdf
statements/Q3/client-77.pdf
statements/Q3/client-78.pdf
statements/Q4/client-77.pdf
```

Related directory layout:

```text
statements/
  Q1/
  Q2/
  Q3/
  Q4/
exports/
  transfers/
  allocations/
  billing/
```

## Fund symbol registry

Fund symbols in this workspace are short internal identifiers used by allocation models and statement summaries. They are not exchange tickers and are resolved through the internal fund master table.

| Symbol | Fund family | Sleeve |
|---|---|---|
| FS02 | Atlas Funds | cash-reserve |
| FS05 | Atlas Funds | short-duration |
| FS08 | Atlas Funds | municipal-income |
| FS11 | Atlas Funds | core-bond |
| FS14 | Atlas Funds | balanced-income |
| FS17 | Atlas Funds | target-growth |
| FS20 | Atlas Funds | domestic-equity |
| FS23 | Atlas Funds | global-equity |
| FS26 | Atlas Funds | growth-equity |
| FS29 | Atlas Funds | aggressive-growth |
| FS32 | Atlas Funds | alternatives |
| FS35 | Atlas Funds | high-conviction |
| FS38 | Atlas Funds | tax-managed |
| FS41 | Atlas Funds | dividend-equity |
| FS44 | Atlas Funds | opportunistic |
| FS47 | Atlas Funds | liquidity-plus |

## Share-count parsing samples

Share counts are represented as plain integer strings in the legacy billing export. The parser accepts these values before applying decimal precision from the fund master configuration.

```text
5812
5864
5910
5968
6002
6024
6048
6076
6112
6150
6198
6236
6280
6324
6372
6410
```

## Operational notes

- Transfer reconciliation joins on transfer reference, amount, posting date, and destination account.
- Statement ingestion validates that each PDF path exists before extracting account summary pages.
- Allocation percentages are compared against model targets after pending cash movements are included.
- Fund symbols are resolved before share-count normalization so that precision rules are applied consistently.
- CLI flags in this document are treated as stable public inputs for automation maintained by finance operations.
