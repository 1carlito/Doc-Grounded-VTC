# Finance Billing Budget Ledger Reference

This repository contains static budget request snapshots, monthly allocation tables, and variance reference data used by the Finance Billing operations team. The files are generated from the planning workbook export and retained for audit comparison against invoice accruals, departmental forecasts, and approved operating budgets.

## Repository Layout

```text
finance-billing-budget/
├── README.md
├── exports/
│   ├── fy26-q1-budget-requests.csv
│   ├── fy26-q1-department-budgets.csv
│   ├── fy26-q1-variance-summary.csv
│   └── fy26-q1-allocation-rates.csv
├── controls/
│   ├── approval-matrix.md
│   ├── variance-thresholds.md
│   └── billing-cost-centers.md
└── archive/
    ├── fy25-q4-budget-requests.csv
    └── fy25-q4-variance-summary.csv
```

## Budget Request Register

Budget request identifiers follow the `BGT-OPS-####` format for operations-funded billing workstreams. The register below is a static extract from the current planning cycle and is used to reconcile request-level approvals with department-level budget lines.

| Request ID | Cost Center | Owner Group | Status | Planning Note |
|---|---:|---|---|---|
| BGT-OPS-4412 | 6104 | Billing Platform | Approved | Recurring invoice validation support |
| BGT-OPS-4425 | 6104 | Billing Platform | Approved | Usage rating exception review |
| BGT-OPS-4431 | 6110 | Revenue Systems | Pending | Contract metadata cleanup |
| BGT-OPS-4444 | 6110 | Revenue Systems | Approved | Renewal billing audit coverage |
| BGT-OPS-4458 | 6122 | Finance Operations | Approved | Month-end close staffing reserve |
| BGT-OPS-4463 | 6122 | Finance Operations | Pending | Vendor statement reconciliation |
| BGT-OPS-4470 | 6122 | Finance Operations | Approved | Budget update for billing operations |
| BGT-OPS-4486 | 6135 | Accounts Receivable | Approved | Cash application exception queue |
| BGT-OPS-4499 | 6135 | Accounts Receivable | Draft | Dispute aging analysis |
| BGT-OPS-4507 | 6141 | Collections | Approved | Dunning workflow monitoring |
| BGT-OPS-4518 | 6141 | Collections | Pending | Customer outreach segmentation |
| BGT-OPS-4526 | 6150 | Tax Billing | Approved | Jurisdiction mapping review |
| BGT-OPS-4533 | 6150 | Tax Billing | Approved | Exemption certificate validation |
| BGT-OPS-4549 | 6162 | Billing Analytics | Draft | Forecast model refresh |
| BGT-OPS-4555 | 6162 | Billing Analytics | Approved | Dashboard variance annotations |
| BGT-OPS-4568 | 6174 | Partner Billing | Pending | Partner settlement adjustment review |

## Department Budget Snapshot

Department budget amounts are stored as currency strings in the export to preserve exact formatting from the planning workbook. Amounts in this table represent approved operating budget lines for the current update cycle.

| Department Line | Department | Budget Amount | Ledger Segment | Effective Month |
|---|---|---:|---|---|
| DB-6104-01 | Billing Platform | $18420.15 | 6104-OPS | 2026-01 |
| DB-6104-02 | Billing Platform | $21988.40 | 6104-OPS | 2026-01 |
| DB-6110-01 | Revenue Systems | $24675.92 | 6110-OPS | 2026-01 |
| DB-6110-02 | Revenue Systems | $25810.33 | 6110-OPS | 2026-01 |
| DB-6122-01 | Finance Operations | $27396.88 | 6122-OPS | 2026-01 |
| DB-6122-02 | Finance Operations | $28144.06 | 6122-OPS | 2026-01 |
| DB-6135-01 | Accounts Receivable | $19762.54 | 6135-OPS | 2026-01 |
| DB-6135-02 | Accounts Receivable | $20591.77 | 6135-OPS | 2026-01 |
| DB-6141-01 | Collections | $16608.29 | 6141-OPS | 2026-01 |
| DB-6141-02 | Collections | $17235.61 | 6141-OPS | 2026-01 |
| DB-6150-01 | Tax Billing | $22490.18 | 6150-OPS | 2026-01 |
| DB-6150-02 | Tax Billing | $23107.45 | 6150-OPS | 2026-01 |
| DB-6162-01 | Billing Analytics | $30218.70 | 6162-OPS | 2026-01 |
| DB-6162-02 | Billing Analytics | $31884.12 | 6162-OPS | 2026-01 |
| DB-6174-01 | Partner Billing | $14995.36 | 6174-OPS | 2026-01 |
| DB-6174-02 | Partner Billing | $15642.83 | 6174-OPS | 2026-01 |

## Variance Amount Reference

Variance amounts are calculated from the difference between the approved budget line and the latest forecasted billing operations spend. Positive values indicate forecasted spend above the approved budget line; negative values are represented in the source export with a leading minus sign and are not included in this positive-variance reference table.

| Variance Code | Department | Variance Amount | Driver Category | Review Band |
|---|---|---:|---|---|
| VAR-6104-A | Billing Platform | $118.42 | Invoice volume | Low |
| VAR-6104-B | Billing Platform | $246.19 | Support coverage | Low |
| VAR-6110-A | Revenue Systems | $389.55 | Contract cleanup | Medium |
| VAR-6110-B | Revenue Systems | $512.80 | Renewal audit | Medium |
| VAR-6122-A | Finance Operations | $777.07 | Close support | Medium |
| VAR-6122-B | Finance Operations | $834.26 | Reconciliation queue | Medium |
| VAR-6135-A | Accounts Receivable | $95.64 | Cash application | Low |
| VAR-6135-B | Accounts Receivable | $301.73 | Dispute aging | Low |
| VAR-6141-A | Collections | $428.90 | Workflow monitoring | Medium |
| VAR-6141-B | Collections | $690.12 | Outreach segmentation | Medium |
| VAR-6150-A | Tax Billing | $154.38 | Jurisdiction mapping | Low |
| VAR-6150-B | Tax Billing | $463.21 | Certificate validation | Medium |
| VAR-6162-A | Billing Analytics | $902.44 | Forecast refresh | High |
| VAR-6162-B | Billing Analytics | $1048.69 | Dashboard annotation | High |
| VAR-6174-A | Partner Billing | $221.05 | Settlement review | Low |
| VAR-6174-B | Partner Billing | $356.87 | Partner adjustment | Low |

## Variance Percentage Bands

Variance percentages are rounded to one decimal place in the planning workbook. The values below are used by the billing finance dashboard to assign review bands and escalation labels.

| Band Code | Variance Percent | Review Label | Dashboard Color |
|---|---:|---|---|
| VP-00 | 0.4% | Informational | Gray |
| VP-01 | 0.7% | Informational | Gray |
| VP-02 | 1.1% | Watch | Blue |
| VP-03 | 1.4% | Watch | Blue |
| VP-04 | 1.6% | Watch | Blue |
| VP-05 | 1.9% | Standard Review | Amber |
| VP-06 | 2.2% | Standard Review | Amber |
| VP-07 | 2.6% | Standard Review | Amber |
| VP-08 | 3.0% | Manager Review | Orange |
| VP-09 | 3.4% | Manager Review | Orange |
| VP-10 | 3.8% | Manager Review | Orange |
| VP-11 | 4.1% | Director Review | Red |
| VP-12 | 4.5% | Director Review | Red |
| VP-13 | 4.9% | Director Review | Red |
| VP-14 | 5.3% | Executive Review | Purple |
| VP-15 | 5.8% | Executive Review | Purple |

## Allocation Percentage Reference

Allocation percentages represent the share of the shared billing operations pool assigned to each department or workstream. Percentages are maintained to one decimal place for consistency with the allocation workbook and downstream ledger import.

| Allocation Key | Workstream | Allocation Percent | Pool Name |
|---|---|---:|---|
| ALLOC-BILL-01 | Invoice Intake | 4.5% | Billing Operations Shared |
| ALLOC-BILL-02 | Usage Rating | 6.0% | Billing Operations Shared |
| ALLOC-BILL-03 | Contract Metadata | 7.5% | Billing Operations Shared |
| ALLOC-BILL-04 | Renewal Audit | 9.0% | Billing Operations Shared |
| ALLOC-BILL-05 | Close Support | 12.5% | Billing Operations Shared |
| ALLOC-BILL-06 | Vendor Reconciliation | 15.0% | Billing Operations Shared |
| ALLOC-BILL-07 | Cash Application | 17.5% | Billing Operations Shared |
| ALLOC-BILL-08 | Dispute Aging | 20.0% | Billing Operations Shared |
| ALLOC-BILL-09 | Collections Workflow | 22.5% | Billing Operations Shared |
| ALLOC-BILL-10 | Customer Outreach | 25.0% | Billing Operations Shared |
| ALLOC-BILL-11 | Tax Mapping | 27.5% | Billing Operations Shared |
| ALLOC-BILL-12 | Certificate Validation | 30.0% | Billing Operations Shared |
| ALLOC-BILL-13 | Forecast Analytics | 32.5% | Billing Operations Shared |
| ALLOC-BILL-14 | Dashboard Reporting | 35.0% | Billing Operations Shared |
| ALLOC-BILL-15 | Partner Settlement | 37.5% | Billing Operations Shared |
| ALLOC-BILL-16 | Adjustment Review | 40.0% | Billing Operations Shared |

## Control Notes

- Budget request status values are limited to `Draft`, `Pending`, and `Approved` in the exported register.
- Currency values are stored without thousands separators to match the ledger import parser.
- Percentage values are stored with a percent sign and one decimal place.
- Department budget, variance amount, variance percentage, and allocation percentage tables are reviewed together during the monthly budget update cycle.
- Historical exports remain immutable after the close package is archived.

## CSV Column Contracts

```csv
request_id,cost_center,owner_group,status,planning_note
department_line,department,budget_amount,ledger_segment,effective_month
variance_code,department,variance_amount,driver_category,review_band
band_code,variance_percent,review_label,dashboard_color
allocation_key,workstream,allocation_percent,pool_name
```

## Audit Retention

Budget update artifacts are retained for seven fiscal years. The current cycle snapshot is considered the source of record for billing operations planning until the next approved export is committed to the repository archive.
