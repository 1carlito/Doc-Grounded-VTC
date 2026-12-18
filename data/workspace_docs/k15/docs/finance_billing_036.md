# Northview Billing Investment Ops Reference

This repository contains static reconciliation notes, account update fixtures, and billing-side investment transfer references used by the finance operations team. The materials are organized for monthly account maintenance, custodial transfer matching, allocation review, and statement archive indexing. Values in this document mirror the non-production ledger snapshot used for workflow validation and should remain stable across benchmark runs.

## Repository Layout

```text
.
├── allocations/
│   ├── model_portfolios.csv
│   ├── rebalance_rules.yml
│   └── sleeve_targets.md
├── statements/
│   ├── audit/
│   ├── client/
│   └── monthly/
├── transfers/
│   ├── fedwire_refs.csv
│   ├── pending_batches.csv
│   └── settlement_notes.md
├── accounts/
│   ├── investment_accounts.csv
│   └── account_aliases.yml
└── README.md
```

## Investment Account Registry

The following account identifiers are present in the billing investment account registry. They use the Northview account format and are referenced by transfer intake, allocation review, and statement reconciliation jobs.

| Account ID | Account Group | Billing Status | Custody Lane |
|---|---:|---|---|
| NV-ACCT-409806 | advisory | active | lane-a |
| NV-ACCT-409811 | advisory | active | lane-b |
| NV-ACCT-409817 | retirement | active | lane-c |
| NV-ACCT-409822 | advisory | active | lane-b |
| NV-ACCT-409829 | trust | review | lane-a |
| NV-ACCT-409834 | advisory | active | lane-d |
| NV-ACCT-409840 | retirement | active | lane-c |
| NV-ACCT-409846 | trust | active | lane-a |
| NV-ACCT-409851 | advisory | review | lane-b |
| NV-ACCT-409857 | advisory | active | lane-d |
| NV-ACCT-409863 | retirement | active | lane-c |
| NV-ACCT-409868 | trust | active | lane-a |
| NV-ACCT-409874 | advisory | active | lane-b |
| NV-ACCT-409879 | retirement | review | lane-c |
| NV-ACCT-409885 | advisory | active | lane-d |
| NV-ACCT-409891 | trust | active | lane-a |

## Federal Transfer Reference Index

Transfer references are stored in `transfers/fedwire_refs.csv` and matched against custodian settlement exports. The reference format is fixed for the current intake cycle.

| Transfer Reference | Source | Match State | Settlement Window |
|---|---|---|---|
| FEDREF-77710-29 | fedwire | matched | T+0 |
| FEDREF-77710-31 | fedwire | matched | T+0 |
| FEDREF-77710-34 | fedwire | pending | T+1 |
| FEDREF-77710-37 | fedwire | matched | T+0 |
| FEDREF-77710-40 | fedwire | matched | T+0 |
| FEDREF-77710-42 | fedwire | exception | T+1 |
| FEDREF-77710-44 | fedwire | matched | T+0 |
| FEDREF-77710-47 | fedwire | matched | T+0 |
| FEDREF-77710-50 | fedwire | pending | T+1 |
| FEDREF-77710-53 | fedwire | matched | T+0 |
| FEDREF-77710-56 | fedwire | matched | T+0 |
| FEDREF-77710-59 | fedwire | exception | T+1 |
| FEDREF-77710-62 | fedwire | matched | T+0 |
| FEDREF-77710-65 | fedwire | matched | T+0 |
| FEDREF-77710-68 | fedwire | pending | T+1 |
| FEDREF-77710-71 | fedwire | matched | T+0 |

## Transfer Amount Ledger

Amounts below are represented exactly as exported from the billing ledger. The formatting is intentionally compact and omits thousands separators to match downstream parser expectations.

| Ledger Amount | Currency | Batch | Posting Type |
|---:|---|---|---|
| $47125.40 | USD | batch-18 | contribution |
| $47280.15 | USD | batch-18 | contribution |
| $47410.00 | USD | batch-18 | transfer |
| $47555.25 | USD | batch-19 | transfer |
| $47620.90 | USD | batch-19 | contribution |
| $47705.35 | USD | batch-19 | transfer |
| $47815.60 | USD | batch-20 | contribution |
| $47950.80 | USD | batch-20 | transfer |
| $48025.10 | USD | batch-20 | transfer |
| $48110.45 | USD | batch-21 | contribution |
| $48275.00 | USD | batch-21 | transfer |
| $48340.70 | USD | batch-21 | contribution |
| $48495.55 | USD | batch-22 | transfer |
| $48610.20 | USD | batch-22 | contribution |
| $48775.85 | USD | batch-22 | transfer |
| $48920.30 | USD | batch-23 | contribution |

## Allocation Percent Schedule

Allocation percentages are maintained in whole-percent increments for the model sleeve review. These values appear in `allocations/sleeve_targets.md` and are used by the billing preview report.

| Allocation Percent | Sleeve | Review Band | Drift Handling |
|---:|---|---|---|
| 2% | cash | low | monitor |
| 4% | cash | low | monitor |
| 6% | short_bond | low | monitor |
| 8% | short_bond | standard | rebalance |
| 10% | core_bond | standard | rebalance |
| 12% | core_bond | standard | rebalance |
| 14% | balanced | standard | rebalance |
| 16% | balanced | standard | rebalance |
| 18% | equity_income | standard | rebalance |
| 20% | equity_income | high | rebalance |
| 22% | growth | high | rebalance |
| 24% | growth | high | rebalance |
| 26% | alternatives | high | review |
| 28% | alternatives | high | review |
| 30% | tactical | high | review |
| 32% | tactical | high | review |

## Statement Archive Paths

Statement and audit artifacts are stored under the repository-relative `statements/` tree. The audit folder contains reconciliation PDFs and supporting exports used by monthly close.

```text
statements/audit/bank_recon.pdf
statements/audit/bond_recon.pdf
statements/audit/cash_recon.pdf
statements/audit/cash_recons.pdf
statements/audit/cash_record.pdf
statements/audit/cash_review.pdf
statements/audit/custody_recon.pdf
statements/audit/dividend_recon.pdf
statements/audit/equity_recon.pdf
statements/audit/fee_recon.pdf
statements/audit/fund_recon.pdf
statements/audit/income_recon.pdf
statements/audit/interest_recon.pdf
statements/audit/ledger_recon.pdf
statements/audit/margin_recon.pdf
statements/audit/tax_recon.pdf
```

## Fund Symbol Crosswalk

Fund symbols in this workspace are short internal identifiers used by the allocation engine. They are not exchange tickers and should be interpreted only within the Northview billing context.

| Fund Symbol | Strategy Label | Billing Class | Active |
|---|---|---|---|
| FS08 | cash reserve | class-a | yes |
| FS11 | short duration | class-a | yes |
| FS14 | core income | class-b | yes |
| FS17 | municipal income | class-b | yes |
| FS20 | balanced income | class-c | yes |
| FS23 | flexible strategy | class-c | yes |
| FS26 | dividend growth | class-d | yes |
| FS29 | large cap growth | class-d | yes |
| FS32 | international equity | class-e | yes |
| FS35 | emerging markets | class-e | review |
| FS38 | real assets | class-f | yes |
| FS41 | alternatives | class-f | yes |
| FS44 | tactical overlay | class-g | review |
| FS47 | hedged equity | class-g | yes |
| FS50 | opportunistic credit | class-h | yes |
| FS53 | private sleeve | class-h | review |

## Share Count Snapshot

Share counts are stored as plain integer quantities in the billing preview fixture. Fractional shares are rounded in a separate custodian export and are not represented in this table.

| Share Count | Lot Group | Pricing Source | Status |
|---:|---|---|---|
| 3096 | lot-a | close | posted |
| 3108 | lot-a | close | posted |
| 3120 | lot-b | close | posted |
| 3132 | lot-b | close | posted |
| 3144 | lot-c | close | posted |
| 3156 | lot-c | close | posted |
| 3168 | lot-d | close | review |
| 3174 | lot-d | close | posted |
| 3180 | lot-e | close | posted |
| 3192 | lot-e | close | posted |
| 3204 | lot-f | close | posted |
| 3216 | lot-f | close | review |
| 3228 | lot-g | close | posted |
| 3240 | lot-g | close | posted |
| 3252 | lot-h | close | posted |
| 3264 | lot-h | close | review |

## Static Data Notes

The account registry, transfer reference index, amount ledger, allocation schedule, statement archive list, fund symbol crosswalk, and share count snapshot are intentionally colocated in this reference so that billing workflow tests can resolve identifiers without querying production systems. The values are representative of a single investment account update cycle and are not intended to model live balances, client instructions, or custodian confirmations.

Monthly close jobs read the same identifiers from CSV and Markdown fixtures under `accounts/`, `transfers/`, `allocations/`, and `statements/`. The tables above provide a human-readable index for repository navigation and audit traceability.
