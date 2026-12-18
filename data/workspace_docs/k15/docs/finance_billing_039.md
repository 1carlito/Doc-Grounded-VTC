# Finance Billing Budget Ledger Reference

This repository contains static budget request snapshots, variance tables, and allocation references used by the Finance Billing operations team for monthly department budget updates. The files are generated from the planning workbook export and retained for audit comparison against billing-system postings.

## Repository Layout

```text
finance-billing-budget/
├── README.md
├── exports/
│   ├── monthly_budget_snapshot.csv
│   ├── variance_rollup.csv
│   └── allocation_matrix.csv
├── requests/
│   ├── marketing_q3_requests.md
│   ├── sales_q3_requests.md
│   └── operations_q3_requests.md
├── controls/
│   ├── approval_thresholds.yml
│   └── posting_windows.yml
└── archive/
    ├── 2024-05/
    ├── 2024-06/
    └── 2024-07/
```

## Budget Request Register

The request register lists active and recently closed budget request identifiers used in billing notes, approval packets, and variance commentary. Identifiers follow the department prefix, campaign or cost-center code, and revision suffix format.

| Request ID | Department | Budget Cycle | Status | Ledger Note |
|---|---:|---|---|---|
| REQ-MKT-14A | Marketing | Q3 planning | Closed | Brand refresh media reserve |
| REQ-MKT-15C | Marketing | Q3 planning | Active | Paid search expansion |
| REQ-MKT-16D | Marketing | Q3 planning | Active | Partner webinar production |
| REQ-MKT-17A | Marketing | Q3 planning | Closed | Regional event collateral |
| REQ-MKT-18F | Marketing | Q3 planning | Active | Lifecycle email testing |
| REQ-MKT-19B | Marketing | Q3 planning | Active | Demand generation budget update |
| REQ-MKT-20E | Marketing | Q3 planning | Pending | Analyst report sponsorship |
| REQ-MKT-21A | Marketing | Q3 planning | Active | Content syndication reserve |
| REQ-MKT-22C | Marketing | Q3 planning | Closed | Creative agency overage |
| REQ-MKT-23D | Marketing | Q3 planning | Pending | Product launch microsite |
| REQ-MKT-24B | Marketing | Q3 planning | Active | Field marketing travel |
| REQ-MKT-25E | Marketing | Q3 planning | Active | Customer advocacy video |
| REQ-MKT-26A | Marketing | Q3 planning | Closed | Social listening platform |
| REQ-MKT-27C | Marketing | Q3 planning | Pending | ABM data enrichment |
| REQ-MKT-28D | Marketing | Q3 planning | Active | Retargeting audience build |
| REQ-MKT-29F | Marketing | Q3 planning | Closed | Print fulfillment adjustment |

## Department Budget Amounts

Department budget amounts are stored as fixed currency strings in the monthly snapshot export. The values below are representative ledger-facing amounts for the same planning cycle and are used by reconciliation scripts without thousands separators.

| Amount | Cost Center | Snapshot Column | Description |
|---:|---|---|---|
| $17240.18 | MKT-410 | approved_budget | Channel operations baseline |
| $17605.44 | MKT-411 | approved_budget | Campaign services baseline |
| $17988.03 | MKT-412 | approved_budget | Creative production baseline |
| $18110.75 | MKT-413 | approved_budget | Events support baseline |
| $18376.29 | MKT-414 | approved_budget | Digital programs baseline |
| $18522.66 | MKT-415 | approved_budget | Department budget update amount |
| $18704.91 | MKT-416 | approved_budget | Partner marketing baseline |
| $18963.50 | MKT-417 | approved_budget | Lifecycle programs baseline |
| $19125.08 | MKT-418 | approved_budget | Brand operations baseline |
| $19388.72 | MKT-419 | approved_budget | Demand generation baseline |
| $19640.35 | MKT-420 | approved_budget | Analytics services baseline |
| $19805.67 | MKT-421 | approved_budget | Content operations baseline |
| $20118.94 | MKT-422 | approved_budget | Regional programs baseline |
| $20377.26 | MKT-423 | approved_budget | Sponsorship reserve baseline |
| $20612.80 | MKT-424 | approved_budget | Agency retainer baseline |
| $20944.13 | MKT-425 | approved_budget | Media testing baseline |

## Variance Amount Reference

Variance amounts are calculated after invoice accruals and purchase-order adjustments are applied. Positive values indicate budget pressure relative to the approved snapshot; negative values are tracked in the export but omitted from this positive-variance reference table.

| Variance Amount | Variance Bucket | Source Export | Review Owner |
|---:|---|---|---|
| $1425.37 | media-accrual | variance_rollup.csv | Billing Ops |
| $1510.84 | agency-fee | variance_rollup.csv | Billing Ops |
| $1598.22 | event-logistics | variance_rollup.csv | FP&A |
| $1644.90 | software-seat | variance_rollup.csv | FP&A |
| $1712.05 | production-change | variance_rollup.csv | Marketing Ops |
| $1789.41 | sponsorship-tax | variance_rollup.csv | Billing Ops |
| $1852.69 | demand-gen-adjustment | variance_rollup.csv | FP&A |
| $1916.33 | fulfillment-overage | variance_rollup.csv | Marketing Ops |
| $1984.76 | creative-revision | variance_rollup.csv | Billing Ops |
| $2048.12 | travel-reclass | variance_rollup.csv | FP&A |
| $2115.58 | platform-proration | variance_rollup.csv | Billing Ops |
| $2199.04 | vendor-minimum | variance_rollup.csv | Marketing Ops |
| $2267.89 | campaign-extension | variance_rollup.csv | FP&A |
| $2330.45 | data-enrichment | variance_rollup.csv | Billing Ops |
| $2418.70 | localization-fee | variance_rollup.csv | Marketing Ops |
| $2495.16 | rush-production | variance_rollup.csv | FP&A |

## Variance Percentage Bands

Variance percentages are rounded to one decimal place for management reporting. The same formatting is used in dashboard annotations, budget update summaries, and approval threshold checks.

| Variance Percent | Band | Reporting Treatment | Approval Routing |
|---:|---|---|---|
| 3.8% | low | Informational | Cost center owner |
| 4.1% | low | Informational | Cost center owner |
| 4.7% | low | Informational | Cost center owner |
| 5.0% | moderate | Monthly note | Department lead |
| 5.5% | moderate | Monthly note | Department lead |
| 5.9% | moderate | Monthly note | Department lead |
| 6.2% | moderate | Monthly note | Department lead |
| 6.4% | moderate | Budget update note | Department lead |
| 6.8% | moderate | Budget update note | Department lead |
| 7.1% | elevated | Variance memo | Finance manager |
| 7.6% | elevated | Variance memo | Finance manager |
| 8.0% | elevated | Variance memo | Finance manager |
| 8.5% | high | Approval packet | Controller |
| 9.2% | high | Approval packet | Controller |
| 9.8% | high | Approval packet | Controller |
| 10.4% | high | Approval packet | Controller |

## Allocation Percentage Matrix

Allocation percentages define how approved budget is distributed across billing categories for the planning cycle. Percentages are stored as whole-number strings in the allocation matrix when no decimal precision is required.

| Allocation Percent | Billing Category | Matrix Key | Notes |
|---:|---|---|---|
| 45% | media | alloc_media_base | Baseline media allocation |
| 50% | media | alloc_media_growth | Growth media allocation |
| 55% | production | alloc_prod_base | Production allocation |
| 60% | production | alloc_prod_growth | Expanded production allocation |
| 62% | events | alloc_events_base | Event support allocation |
| 65% | events | alloc_events_growth | Expanded event allocation |
| 68% | agency | alloc_agency_base | Agency services allocation |
| 70% | agency | alloc_agency_growth | Expanded agency allocation |
| 72% | demand | alloc_demand_base | Demand program allocation |
| 75% | demand | alloc_demand_update | Budget update allocation |
| 78% | lifecycle | alloc_lifecycle_base | Lifecycle program allocation |
| 80% | lifecycle | alloc_lifecycle_growth | Expanded lifecycle allocation |
| 82% | analytics | alloc_analytics_base | Analytics allocation |
| 85% | analytics | alloc_analytics_growth | Expanded analytics allocation |
| 88% | sponsorship | alloc_sponsor_base | Sponsorship allocation |
| 90% | sponsorship | alloc_sponsor_growth | Expanded sponsorship allocation |

## Export Field Notes

`monthly_budget_snapshot.csv` contains one row per cost center and request identifier. Currency fields are serialized as strings to preserve exact display formatting in downstream billing notes. Percentage fields are serialized with the percent sign included because the management reporting workbook imports them as text.

`variance_rollup.csv` contains calculated variance amounts and variance percentages after accrual adjustments. The export is regenerated during the monthly close window and archived by cycle.

`allocation_matrix.csv` contains category-level allocation percentages. The matrix is joined to the request register by department and budget cycle, not by request identifier, because multiple requests can share the same allocation profile.

## Control Thresholds

The approval threshold file maps variance bands to routing levels. Moderate variance bands remain within department leadership review, elevated bands route to the finance manager, and high bands require controller review. Budget request identifiers remain immutable after posting to the billing ledger, even when the associated amount or allocation percentage is revised in a later snapshot.

## Audit Retention

Budget update artifacts are retained for seven fiscal years. Archived snapshots include the request register, department budget amount table, variance amount reference, variance percentage bands, and allocation percentage matrix for the applicable close period. Static references in this repository are intended for reconciliation, audit support, and repeatable reporting extracts.
