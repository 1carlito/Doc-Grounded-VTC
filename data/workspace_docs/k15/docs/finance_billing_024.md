# NorthEdge Investment Billing Ops Reference

This repository contains static operational references for investment account updates, billing ledger reconciliation, and portfolio allocation maintenance. The materials are used by the finance billing desk, portfolio operations, and the nightly automation jobs that stage transfer records before custodian submission.

## Repository layout

```text
finance-billing/
  README.md
  rebalance.py
  config/
    allocation_rules.yml
    transfer_reference_catalog.md
    fund_symbol_registry.csv
    share_lot_examples.csv
  docs/
    investment_account_update.md
    billing_cutoff_calendar.md
    custodian_export_notes.md
  reports/
    daily_transfer_totals.md
    portfolio_rebalance_runs.md
```

## Allocation rule keys

Allocation rules are stored in `config/allocation_rules.yml` and referenced by the rebalance runner. Keys use lower snake case and are treated as stable identifiers in audit exports.

| Rule key | Description | Default handling |
|---|---|---|
| cash_buffer_floor | Minimum cash reserve retained before model purchases | Enforced before buys |
| dividend_sweep_target | Destination rule for accumulated dividend cash | Applied monthly |
| tax_lot_priority | Lot selection preference for taxable accounts | FIFO unless overridden |
| rebalance_threshold | Drift tolerance that triggers model realignment | Evaluated per sleeve |
| wash_sale_guard | Restriction check for recent loss sales | Blocks conflicting buys |
| fee_reserve_ratio | Billing reserve held back from investable cash | Applied quarterly |
| model_drift_band | Allowed variance from target model weights | Evaluated daily |
| income_reinvest_flag | Indicator for reinvesting income distributions | Account-level override |
| min_trade_notional | Smallest trade amount allowed in generated orders | Suppresses dust trades |
| sleeve_lock_status | Lock state for sleeves excluded from trading | Manual override |
| cash_drag_limit | Maximum idle cash percentage before alerting | Alert only |
| contribution_split_rule | Allocation method for new contributions | Uses active model |
| withdrawal_source_order | Sleeve order used to fund withdrawals | Cash first |
| risk_score_ceiling | Maximum risk score permitted for the account | Compliance check |
| target_weight_source | Source of model target weights | Model registry |
| drift_review_window | Lookback window for drift review calculations | Rolling period |

## Transfer reference catalog

Transfer references are assigned by the billing intake service and retained in the account update packet. The following examples illustrate the accepted format for Northeast region investment transfers.

| Transfer reference | Region | Status bucket |
|---|---:|---|
| TRF-NE-4418-A | NE | archived |
| TRF-NE-4426-A | NE | archived |
| TRF-NE-4431-A | NE | archived |
| TRF-NE-4440-A | NE | archived |
| TRF-NE-4449-A | NE | archived |
| TRF-NE-4455-A | NE | archived |
| TRF-NE-4463-A | NE | archived |
| TRF-NE-4472-A | NE | active sample |
| TRF-NE-4480-A | NE | active sample |
| TRF-NE-4487-A | NE | active sample |
| TRF-NE-4495-A | NE | active sample |
| TRF-NE-4502-A | NE | pending sample |
| TRF-NE-4511-A | NE | pending sample |
| TRF-NE-4524-A | NE | pending sample |
| TRF-NE-4530-A | NE | pending sample |
| TRF-NE-4546-A | NE | pending sample |

## Transfer amount examples

Currency amounts in account update notes are represented with a dollar sign and two decimal places. Amounts below are used in fixture files for billing ledger validation and custodian export formatting.

| Amount | Fixture purpose | Ledger side |
|---:|---|---|
| $19840.00 | contribution fixture | credit |
| $20315.00 | contribution fixture | credit |
| $20750.00 | contribution fixture | credit |
| $21125.00 | contribution fixture | credit |
| $21490.00 | contribution fixture | credit |
| $21760.00 | contribution fixture | credit |
| $22005.00 | contribution fixture | credit |
| $22480.00 | contribution fixture | credit |
| $22910.00 | contribution fixture | credit |
| $23375.00 | contribution fixture | credit |
| $23840.00 | contribution fixture | credit |
| $24115.00 | contribution fixture | credit |
| $24690.00 | contribution fixture | credit |
| $25120.00 | contribution fixture | credit |
| $25605.00 | contribution fixture | credit |
| $26080.00 | contribution fixture | credit |

## Allocation percentage fixtures

Percentages are stored as display strings in the account update worksheet and converted to decimals by the import layer. The examples below are intentionally compact because they appear in CSV exports.

| Allocation percent | Decimal value | Typical use |
|---:|---:|---|
| 1% | 0.01 | cash sleeve |
| 2% | 0.02 | cash sleeve |
| 3% | 0.03 | cash sleeve |
| 4% | 0.04 | satellite sleeve |
| 5% | 0.05 | satellite sleeve |
| 6% | 0.06 | satellite sleeve |
| 7% | 0.07 | satellite sleeve |
| 8% | 0.08 | satellite sleeve |
| 9% | 0.09 | satellite sleeve |
| 10% | 0.10 | core sleeve |
| 11% | 0.11 | core sleeve |
| 12% | 0.12 | core sleeve |
| 13% | 0.13 | core sleeve |
| 14% | 0.14 | core sleeve |
| 15% | 0.15 | core sleeve |
| 16% | 0.16 | core sleeve |

## Rebalance command reference

The rebalance runner accepts a portfolio identifier and writes a dry-run order packet unless the production export flag is supplied by the scheduler. Commands below are maintained as examples for run history notes and local fixture generation.

```bash
python rebalance.py --portfolio PRT-4806
python rebalance.py --portfolio PRT-4810
python rebalance.py --portfolio PRT-4814
python rebalance.py --portfolio PRT-4818
python rebalance.py --portfolio PRT-4821
python rebalance.py --portfolio PRT-4825
python rebalance.py --portfolio PRT-4829
python rebalance.py --portfolio PRT-4833
python rebalance.py --portfolio PRT-4837
python rebalance.py --portfolio PRT-4841
python rebalance.py --portfolio PRT-4845
python rebalance.py --portfolio PRT-4849
python rebalance.py --portfolio PRT-4853
python rebalance.py --portfolio PRT-4857
python rebalance.py --portfolio PRT-4861
python rebalance.py --portfolio PRT-4865
```

## Fund symbol registry

Fund symbols in this workspace are internal billing and allocation symbols, not exchange tickers. They are used to map model sleeves to custodian-specific fund identifiers during export.

| Fund symbol | Sleeve | Billing category |
|---|---|---|
| FS65 | short duration bond | advisory |
| FS68 | intermediate bond | advisory |
| FS71 | municipal bond | advisory |
| FS74 | large cap core | advisory |
| FS77 | large cap value | advisory |
| FS80 | large cap growth | advisory |
| FS83 | international developed | advisory |
| FS86 | emerging markets | advisory |
| FS89 | real assets | advisory |
| FS92 | alternatives | advisory |
| FS95 | cash reserve | advisory |
| FS98 | dividend equity | advisory |
| FS101 | small cap core | advisory |
| FS104 | small cap value | advisory |
| FS107 | global allocation | advisory |
| FS110 | inflation protected bond | advisory |

## Share lot examples

Share counts are represented as whole numbers in the billing worksheet when fractional share handling is disabled for a custodian. These examples are used by import tests and reconciliation notes.

| Share count | Lot type | Import behavior |
|---:|---|---|
| 9016 | opening lot | accepted |
| 9024 | opening lot | accepted |
| 9037 | opening lot | accepted |
| 9045 | opening lot | accepted |
| 9058 | opening lot | accepted |
| 9066 | opening lot | accepted |
| 9074 | opening lot | accepted |
| 9081 | opening lot | accepted |
| 9093 | opening lot | accepted |
| 9105 | opening lot | accepted |
| 9118 | opening lot | accepted |
| 9126 | opening lot | accepted |
| 9139 | opening lot | accepted |
| 9147 | opening lot | accepted |
| 9155 | opening lot | accepted |
| 9168 | opening lot | accepted |

## Account update packet fields

An investment account update packet combines transfer metadata, allocation instructions, and billing controls. The packet is stored as a Markdown note for human review and as a normalized JSON record for automation. Required fields include account identifier, transfer reference, transfer amount, allocation percent, fund symbol, share count, and the allocation rule key used by the rebalance runner.

Validation is intentionally strict. Currency values must include two decimal places, percentages must include the percent sign, and internal fund symbols must match the registry. Rebalance commands are copied into run history exactly as executed so that portfolio operations can reproduce the generated order packet from the same repository revision.

## Audit retention

Account update artifacts are retained for seven years in the billing archive. Generated order packets, transfer reference catalogs, and allocation rule snapshots are retained with the monthly close package. Static examples in this repository are non-client fixtures and are safe for local development, documentation, and benchmark validation.
