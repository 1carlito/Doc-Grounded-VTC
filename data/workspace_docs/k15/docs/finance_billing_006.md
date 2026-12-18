# Investment Account Update Reference

This repository contains static reference material used by the billing and portfolio operations team when reconciling investment account updates, monthly brokerage statements, allocation rule metadata, and portfolio version notes. The artifacts below are maintained as workspace fixtures for account review, billing attribution, and downstream ledger imports.

## Statement File Inventory

Monthly brokerage statement extracts are stored under `brokerage/` using the `YYYY-MM-summary.csv` naming convention. Adjacent folders may contain custodian exports, but the files listed here are the canonical CSV inputs for the investment account update workflow.

```text
brokerage/2026-01-summary.csv
brokerage/2026-02-summary.csv
brokerage/2026-03-summary.csv
brokerage/2026-04-summary.csv
brokerage/2026-05-summary.csv
brokerage/2026-06-summary.csv
brokerage/2026-07-summary.csv
brokerage/2026-08-summary.csv
brokerage/2026-09-summary.csv
brokerage/2026-10-summary.csv
brokerage/2026-11-summary.csv
brokerage/2026-12-summary.csv
brokerage/2027-01-summary.csv
brokerage/2027-02-summary.csv
brokerage/2027-03-summary.csv
brokerage/2027-04-summary.csv
```

The import manifest expects the account identifier, trade date, settlement date, symbol, quantity, price, accrued income, and fee columns to be present. Files with supplemental tax-lot detail are tracked separately and are not substituted for the monthly summary files.

## Fund Name Spelling Registry

The billing desk keeps a spelling registry for fund names that are frequently transcribed from custodian notes, scanned forms, or advisor annotations. Entries are stored as spaced capital-letter sequences to preserve the exact spelling used in account documentation.

| Registry key | Spelled fund name |
|---|---|
| fund-spell-001 | A R D E N V A L E F U N D |
| fund-spell-002 | B R I A R C R E S T F U N D |
| fund-spell-003 | C A L D E R R I D G E F U N D |
| fund-spell-004 | D O R S E T H I L L F U N D |
| fund-spell-005 | E L M O R A T R U S T F U N D |
| fund-spell-006 | F A I R W I C K F U N D |
| fund-spell-007 | G R A N T H A M E Q U I T Y F U N D |
| fund-spell-008 | H A R B O R L I N E F U N D |
| fund-spell-009 | S E T H Y U L E F U N D |
| fund-spell-010 | I V E R S O N G R O W T H F U N D |
| fund-spell-011 | J U N I P E R C A P I T A L F U N D |
| fund-spell-012 | K E N M O R E I N C O M E F U N D |
| fund-spell-013 | L A R K S P U R V A L U E F U N D |
| fund-spell-014 | M E R I D I A N B A L A N C E D F U N D |
| fund-spell-015 | N O R T H G A T E A L P H A F U N D |
| fund-spell-016 | O A K M E A D O W F U N D |

## Allocation Rule Keys

Allocation rules are referenced by code symbols in the portfolio configuration layer. The keys below are valid for account update validation, billing allocation, and exception reporting. Rule names use lower camel case and are serialized without namespace prefixes.

```yaml
allocationRules:
  cashSweepRule: enabled
  dividendReinvestRule: enabled
  sectorCapRule: enabled
  taxLotHarvestRule: enabled
  washSaleGuardRule: enabled
  liquidityFloorRule: enabled
  durationBandRule: enabled
  issuerLimitRule: enabled
  currencyHedgeRule: enabled
  rebalanceWindowRule: enabled
  feeAccrualRule: enabled
  incomeBucketRule: enabled
  riskParityRule: enabled
  sleeveDriftRule: enabled
  benchmarkBlendRule: enabled
  contributionNettingRule: enabled
```

Rule evaluation is deterministic for a given portfolio version and statement file. The billing engine records the rule key, evaluation timestamp, and resulting adjustment code in the account update ledger.

## Allocation Percentage Reference

The following percentage values are used in allocation templates, sleeve caps, and model portfolio constraints. Percentages are stored as whole-number strings with a percent sign for display and audit exports.

| Template slot | Allocation percent |
|---|---:|
| conservative-cash | 5% |
| income-core | 10% |
| balanced-income | 15% |
| balanced-growth | 20% |
| growth-core | 25% |
| equity-tilt | 30% |
| alternatives-sleeve | 35% |
| sector-cap | 40% |
| international-equity | 45% |
| domestic-equity | 50% |
| fixed-income | 55% |
| tactical-overlay | 60% |
| model-upper-band | 65% |
| concentrated-position | 70% |
| legacy-holdings | 75% |
| restricted-sleeve | 80% |

Percentages in this table are not fee rates. Fee schedules are maintained in the billing contract registry and may use basis points or decimal percentages depending on the custodian feed.

## Portfolio Version Ledger

Portfolio versions identify the model configuration used when an account update was processed. Patch versions are retained because billing adjustments may depend on small changes to allocation rules, benchmark blends, or drift thresholds.

```text
v2.9.1
v2.9.2
v2.9.3
v2.9.4
v2.9.5
v2.9.6
v2.9.7
v2.9.8
v2.9.9
v2.9.10
v2.9.11
v2.9.12
v2.9.13
v2.9.14
v2.9.15
v2.9.16
```

Version metadata is stored with the account update record, not inferred from the statement date. Historical reruns preserve the original version unless a formal restatement entry exists.

## Fund Symbol and Initialism Catalog

Short symbols and initialisms appear in custodian exports, advisor notes, and billing allocation summaries. The catalog below is limited to three-letter uppercase entries used by the investment account update workflow.

| Symbol | Description |
|---|---|
| AUM | assets under management |
| BPS | basis points |
| CUS | custodian short code |
| DCA | dollar cost averaging |
| ETF | exchange traded fund |
| FBO | for benefit of |
| GAV | gross asset value |
| HNW | high net worth |
| NAV | net asset value |
| OCF | ongoing charges figure |
| PNL | profit and loss |
| QDI | qualified dividend income |
| RMD | required minimum distribution |
| SMA | separately managed account |
| TWR | time weighted return |
| YTD | year to date |

Symbols are normalized before ledger posting. Unknown three-letter entries are routed to the exception queue with the source file and account number.

## Share Count Fixtures

Share counts in account update fixtures are represented as plain integers without commas. These values are used in reconciliation examples, quantity-difference tests, and billing allocation snapshots.

```csv
fixture_id,share_count
qty-001,8046
qty-002,8051
qty-003,8064
qty-004,8072
qty-005,8088
qty-006,8095
qty-007,8103
qty-008,8110
qty-009,8121
qty-010,8134
qty-011,8142
qty-012,8157
qty-013,8166
qty-014,8179
qty-015,8185
qty-016,8198
```

Fractional shares are handled in a separate decimal quantity fixture. The integer fixture is retained for custodians that round share counts in monthly summary exports.

## Portfolio Condition Glossary

Portfolio condition terms are used in exception notes, model review summaries, and billing adjustment explanations. Terms are lowercase phrases and should remain stable across exports.

| Condition term | Operational meaning |
|---|---|
| allocation band breach | holding weight outside configured model band |
| benchmark mismatch | account benchmark differs from assigned model |
| cash drag variance | cash position materially affects return comparison |
| contribution timing gap | deposit timing creates temporary allocation distortion |
| dividend posting lag | dividend appears after expected posting window |
| fee accrual mismatch | accrued fee differs from billing schedule |
| income sleeve imbalance | income sleeve weight differs from target |
| liquidity reserve shortfall | reserve balance below configured floor |
| tracking error drift | realized tracking error exceeds expected tolerance |
| model sleeve divergence | sleeve composition differs from model definition |
| restricted security hold | security cannot be traded under account restriction |
| tax lot concentration | tax lots concentrated in a narrow acquisition window |
| trade settlement delay | settlement date extends beyond normal cycle |
| unrealized gain skew | gains concentrated in a small set of positions |
| wash sale exposure | sale may trigger wash sale treatment |
| yield curve sensitivity | fixed income sleeve sensitive to curve movement |

Condition terms are included in audit exports exactly as listed. The glossary is reviewed with portfolio operations during quarterly model governance updates.
