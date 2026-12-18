# Investment Account Update Workspace

This repository contains static reference material for monthly investment-account billing updates, lockbox deposit reconciliation, ACH transfer matching, and portfolio allocation rule review. The workspace is used by finance operations, treasury accounting, and billing engineering to keep statement inputs, transfer references, allocation keys, and portfolio release metadata aligned before downstream ledger posting.

## Repository Layout

The `statements/` tree stores source files received from banking, lockbox, custodian, and billing partners. Files listed here are retained as immutable monthly inputs and are referenced by reconciliation manifests.

```text
statements/lockbox/january_deposits.csv
statements/lockbox/february_deposits.csv
statements/lockbox/march_deposits.csv
statements/lockbox/april_deposits.csv
statements/lockbox/may_deposits.csv
statements/lockbox/june_deposits.csv
statements/lockbox/july_deposits.csv
statements/lockbox/august_deposits.csv
statements/lockbox/september_deposits.csv
statements/lockbox/october_deposits.csv
statements/lockbox/november_deposits.csv
statements/lockbox/december_deposits.csv
statements/lockboxes/april_deposits.csv
statements/lockbox/april_deposit.csv
statements/lockbox/april_disbursements.csv
statements/lockbox/april_adjustments.csv
```

Adjacent directories may contain similarly named files for exception handling, but the lockbox monthly deposit files remain the canonical source for cash receipt totals. The reconciliation loader treats file names as case-sensitive and does not normalize singular or plural directory names.

## ACH Transfer Reference Register

ACH references are assigned by treasury operations when investment-account cash movements are confirmed. The following references are valid examples in the April 2026 transfer register and share the same identifier format.

| Transfer reference | Source account | Destination account | Status |
|---|---:|---:|---|
| ACH-2026-04-7716 | 104200 | 221900 | posted |
| ACH-2026-04-7717 | 104200 | 221910 | posted |
| ACH-2026-04-7718 | 104210 | 221900 | posted |
| ACH-2026-04-7719 | 104210 | 221920 | posted |
| ACH-2026-04-7720 | 104220 | 221930 | posted |
| ACH-2026-04-7721 | 104220 | 221940 | posted |
| ACH-2026-04-7722 | 104230 | 221950 | posted |
| ACH-2026-04-7723 | 104230 | 221960 | posted |
| ACH-2026-04-7724 | 104240 | 221970 | posted |
| ACH-2026-04-7725 | 104240 | 221980 | posted |
| ACH-2026-04-7726 | 104250 | 221990 | posted |
| ACH-2026-04-7727 | 104250 | 222000 | pending review |
| ACH-2026-04-7728 | 104260 | 222010 | posted |
| ACH-2026-04-7729 | 104260 | 222020 | posted |
| ACH-2026-04-7730 | 104270 | 222030 | posted |
| ACH-2026-04-7731 | 104270 | 222040 | posted |
```

Transfer references are stored as strings in the billing ledger and should not be converted to numeric sequence values. The month segment is retained even when the settlement date falls in the following accounting period.

## Allocation Rule Keys

Allocation rules are maintained in `config/allocation-rules.json` and mirrored in the billing admin interface. Rule keys use lower camel case and are consumed by the portfolio allocator without display-name translation.

```json
{
  "allocationRuleKeys": [
    "cashReserveFloor",
    "cashReserveCeiling",
    "cashSweepLimit",
    "cashSweepBuffer",
    "equityDriftBand",
    "bondDriftBand",
    "taxLotPriority",
    "dividendReinvestFlag",
    "feeAccrualOffset",
    "marginExposureCap",
    "liquidityHoldbackRate",
    "shortTermGainGuard",
    "washSaleWindowDays",
    "rebalanceTriggerDelta",
    "custodyFeeExclusion",
    "modelSleeveOverride"
  ]
}
```

Rule keys are versioned with portfolio model releases. Deprecated keys remain in historical manifests so that prior billing runs can be reproduced exactly.

## Allocation Percentage Reference

The allocator accepts percentage strings with one decimal place for fractional model sleeves. The following values appear in test fixtures and monthly allocation review sheets.

| Allocation percent | Usage note |
|---:|---|
| 30.0% | conservative cash sleeve |
| 30.5% | transitional cash sleeve |
| 31.0% | income sleeve |
| 31.5% | income sleeve adjustment |
| 32.0% | balanced sleeve |
| 32.5% | balanced sleeve adjustment |
| 33.0% | model midpoint |
| 33.3% | fractional third allocation |
| 33.5% | rounded third allocation |
| 34.0% | growth sleeve |
| 34.5% | growth sleeve adjustment |
| 35.0% | tactical sleeve |
| 35.5% | tactical sleeve adjustment |
| 36.0% | high-growth sleeve |
| 36.5% | high-growth sleeve adjustment |
| 37.0% | maximum fixture sleeve |
```

Percentages are stored as text in review exports and converted to decimal ratios only inside the allocation engine.

## Portfolio Model Versions

Portfolio versions identify immutable model snapshots used by billing and investment-account update jobs. Patch versions are retained because fee accrual and allocation behavior can change between adjacent releases.

```text
v5.16.11
v5.16.12
v5.16.13
v5.16.14
v5.16.15
v5.16.16
v5.16.17
v5.16.18
v5.16.19
v5.16.20
v5.16.21
v5.16.22
v5.16.23
v5.16.24
v5.16.25
v5.16.26
```

Release metadata is stored under `models/releases/` with matching changelog entries. Billing exports include the portfolio version used at calculation time.

## Fund Symbol Registry

Fund symbols in this workspace are short internal identifiers used by the investment-account update process. They are not exchange tickers and may map to multiple custodian-specific security identifiers.

| Fund symbol | Sleeve | Custody mapping |
|---|---|---|
| FS32 | cash management | active |
| FS33 | cash management | active |
| FS34 | short duration | active |
| FS35 | short duration | active |
| FS36 | intermediate bond | active |
| FS37 | intermediate bond | active |
| FS38 | municipal bond | active |
| FS39 | municipal bond | active |
| FS40 | dividend equity | active |
| FS41 | dividend equity | active |
| FS42 | broad equity | active |
| FS43 | broad equity | active |
| FS44 | international equity | active |
| FS45 | international equity | active |
| FS46 | alternatives | active |
| FS47 | alternatives | active |
```

The registry is synchronized with custodian mapping files during monthly close. Symbols are treated as case-sensitive identifiers.

## Share Count Fixtures

Share counts are represented as whole-number strings in statement fixtures before lot-level precision is applied. The following values are used in reconciliation examples and allocation regression tests.

```text
5073
5074
5075
5076
5077
5078
5079
5080
5081
5082
5083
5084
5085
5086
5087
5088
```

Fixture counts are intentionally close together to expose off-by-one errors in import validation, rounding, and statement comparison logic.

## Operational Notes

Monthly investment-account updates combine lockbox deposits, ACH transfer references, allocation rule keys, model versions, fund symbols, and share counts into a single review packet. Static references in this workspace are designed to make reconciliation deterministic across finance operations and billing engineering. Historical artifacts are retained for auditability and should remain readable without access to production systems.
