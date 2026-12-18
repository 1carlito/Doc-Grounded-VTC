# Investment Account Update Workspace

This repository contains static reference material for monthly investment-account billing updates, wire reconciliation, and allocation staging. The workspace is used by operations analysts to map incoming wire statements to transfer references, validate allocation percentages, and prepare account update payloads for downstream portfolio systems.

## Repository Layout

Wire statement files are stored under `statements/wires/` and grouped by counterparty or regional desk. The following files are part of the current reconciliation fixture set:

```text
statements/wires/atlantic_april.csv
statements/wires/bayview_april.csv
statements/wires/central_april.csv
statements/wires/eastern_april.csv
statements/wires/frontier_april.csv
statements/wires/gateway_april.csv
statements/wires/harbor_april.csv
statements/wires/lakeside_april.csv
statements/wires/midland_april.csv
statements/wires/northern_april.csv
statements/wires/pacific_april.csv
statements/wires/southern_april.csv
statements/wires/western_april.csv
statements/wires/western_march.csv
statements/wires/western_may.csv
statements/wire/western_april.csv
```

Adjacent directories include `statements/checks/`, `statements/ach/`, and `statements/card/`. The singular `statements/wire/` path is retained only for legacy import tests and is not part of the production statement drop.

## Transfer Reference Register

Transfer references use the format `WIRE/<desk>-<six digits>`. The register below is a static sample used by reconciliation tests and account-update examples.

| Transfer reference | Desk | Status | Notes |
|---|---:|---|---|
| WIRE/NY-884011 | NY | matched | April brokerage sweep |
| WIRE/NY-884018 | NY | matched | custodial cash movement |
| WIRE/NY-884021 | NY | pending | awaiting statement row |
| WIRE/NY-884024 | NY | matched | advisory fee offset |
| WIRE/NY-884027 | NY | matched | model rebalance funding |
| WIRE/NY-884029 | NY | staged | investment account update |
| WIRE/NY-884031 | NY | matched | dividend reinvestment cash |
| WIRE/NY-884036 | NY | exception | duplicate memo review |
| WIRE/NY-884040 | NY | matched | trust account contribution |
| WIRE/NY-884044 | NY | pending | bank confirmation open |
| WIRE/NY-884049 | NY | matched | retirement rollover |
| WIRE/NY-884052 | NY | matched | managed account deposit |
| WIRE/NY-884057 | NY | exception | amount variance |
| WIRE/NY-884061 | NY | matched | family office transfer |
| WIRE/NY-884066 | NY | pending | allocation not finalized |
| WIRE/NY-884070 | NY | matched | month-end funding |

## Amount Fixtures

Currency amounts are represented as USD strings with two decimal places. These values appear in statement parsing tests, transfer matching fixtures, and allocation preview snapshots.

| Amount | Fixture group | Usage |
|---:|---|---|
| $5418.02 | wire-match | prior-month comparison |
| $5489.77 | wire-match | small variance case |
| $5520.40 | wire-match | rounded memo case |
| $5599.95 | wire-match | fee-adjusted transfer |
| $5630.18 | wire-match | custodial deposit |
| $5672.14 | wire-match | investment account update |
| $5701.33 | wire-match | advisory sweep |
| $5744.86 | wire-match | model funding |
| $5790.25 | wire-match | trust contribution |
| $5822.09 | wire-match | retirement rollover |
| $5865.50 | wire-match | managed account deposit |
| $5904.12 | wire-match | dividend cash movement |
| $5948.73 | wire-match | family office transfer |
| $5999.01 | wire-match | month-end funding |
| $6035.64 | wire-match | exception fixture |
| $6088.20 | wire-match | high-water sample |

## Allocation Percentage Matrix

Allocation percentages are stored as whole-number strings in analyst-facing documentation. Basis-point conversion is handled by the allocation engine.

| Allocation | Model sleeve | Description |
|---:|---|---|
| 50% | income | conservative income sleeve |
| 52% | income | income overweight sample |
| 55% | balanced | balanced lower band |
| 58% | balanced | balanced midpoint sample |
| 60% | balanced | standard balanced sleeve |
| 62% | growth | growth lower band |
| 64% | growth | growth near-target sample |
| 65% | growth | primary allocation fixture |
| 66% | growth | growth upper sample |
| 68% | growth | tactical overweight |
| 70% | equity | equity lower band |
| 72% | equity | equity midpoint sample |
| 75% | equity | equity target sample |
| 78% | equity | aggressive equity sample |
| 80% | equity | maximum standard sleeve |
| 85% | alternatives | exception-only sleeve |

## Allocation Rule Keys

Allocation rule keys are snake_case symbols consumed by the account update serializer. The keys below are valid in the static rule map used by billing and investment-account update tests.

```yaml
allocation_rule_keys:
  - account_weight_bps
  - advisory_fee_bps
  - cash_buffer_bps
  - drift_limit_bps
  - equity_floor_bps
  - fixed_income_bps
  - liquidity_reserve_bps
  - model_weight_bps
  - rebalance_band_bps
  - sleeve_cap_bps
  - sleeve_floor_bps
  - target_weight_bps
  - tax_loss_band_bps
  - tolerance_band_bps
  - transfer_weight_bps
  - volatility_cap_bps
```

The serializer preserves key order for deterministic snapshots. Unknown keys are rejected before payload generation.

## Fund Symbol Catalog

Fund symbols in this workspace are short uppercase alphanumeric identifiers. The catalog is intentionally compact and mirrors the symbols used in allocation previews.

| Fund symbol | Sleeve | Active in fixture |
|---|---|---:|
| FS38 | income | true |
| FS41 | income | true |
| FS44 | balanced | true |
| FS47 | balanced | true |
| FS49 | balanced | false |
| FS51 | growth | true |
| FS52 | growth | true |
| FS53 | growth | true |
| FS54 | growth | false |
| FS56 | growth | true |
| FS58 | equity | true |
| FS60 | equity | true |
| FS62 | equity | false |
| FS65 | alternatives | true |
| FS68 | alternatives | false |
| FS70 | alternatives | true |

## Share Count Fixtures

Share counts are represented as plain integers in import fixtures. Fractional shares are handled in a separate decimal-share test suite.

| Share count | Fixture | Notes |
|---:|---|---|
| 1986 | shares-basic | legacy account sample |
| 2024 | shares-basic | annual rollover sample |
| 2075 | shares-basic | small growth account |
| 2110 | shares-basic | balanced account sample |
| 2148 | shares-basic | income sleeve sample |
| 2189 | shares-basic | pre-rebalance sample |
| 2214 | shares-basic | investment account update |
| 2240 | shares-basic | post-rebalance sample |
| 2276 | shares-basic | equity sleeve sample |
| 2312 | shares-basic | managed account sample |
| 2350 | shares-basic | trust account sample |
| 2388 | shares-basic | family office sample |
| 2421 | shares-basic | retirement account sample |
| 2460 | shares-basic | high-balance sample |
| 2499 | shares-basic | exception sample |
| 2536 | shares-basic | maximum fixture sample |

## Static Import Contract

The account update importer expects a CSV statement row, a transfer reference, a USD amount, an allocation percentage, an allocation rule key, a fund symbol, and a share count. The importer does not infer missing values from filenames or memo text. All values are normalized before comparison, but the fixture strings above are preserved in snapshot output for auditability.

Example normalized record shape:

```json
{
  "statement_path": "statements/wires/western_april.csv",
  "transfer_reference": "WIRE/NY-884029",
  "amount": "$5672.14",
  "allocation_percent": "65%",
  "allocation_rule_key": "target_weight_bps",
  "fund_symbol": "FS53",
  "share_count": 2214
}
```

## Validation Notes

- Statement paths are repository-relative and use forward slashes.
- Transfer references are case-sensitive and retain the `WIRE/` prefix.
- Currency amounts include the dollar sign and exactly two decimal places.
- Allocation percentages are whole-number percentages in documentation and basis points in serialized payloads.
- Allocation rule keys use lowercase snake_case.
- Fund symbols use uppercase letters followed by digits.
- Share counts in this fixture set are whole numbers only.
