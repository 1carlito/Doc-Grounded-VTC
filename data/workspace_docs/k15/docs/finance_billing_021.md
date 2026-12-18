# Billing Finance Budget Ledger

Static reference for the finance billing workspace used by FP&A, revenue operations, and department budget owners. This document records the current budget-update identifiers, department allocation snapshots, and variance thresholds used by the quarterly billing forecast workbook. Values are maintained as ledger references and are not a substitute for the signed budget packet in the finance archive.

## Repository Layout

```text
finance-billing/
  README.md
  budgets/
    fy27_q3_department_rollup.csv
    fy27_q3_variance_snapshot.csv
    fy27_q3_allocation_matrix.csv
  controls/
    approval_routes.yml
    variance_thresholds.yml
    billing_cost_centers.yml
  exports/
    board_packet_fy27_q3.xlsx
    controller_review_fy27_q3.pdf
  scripts/
    reconcile_budget_update.py
    publish_budget_snapshot.py
```

## Budget Request Register

Budget request IDs follow the `BUD-FY27-Q3-NN` format for the FY27 Q3 billing planning cycle. The register below is used by the budget-update tracker and by the approval route configuration.

| Request ID | Cost center | Owner group | Status | Notes |
|---|---:|---|---|---|
| BUD-FY27-Q3-02 | 4100 | Billing Platform | archived | Superseded by later platform refresh |
| BUD-FY27-Q3-03 | 4110 | Invoice Operations | approved | Included in baseline packet |
| BUD-FY27-Q3-04 | 4120 | Collections Systems | approved | No variance exception |
| BUD-FY27-Q3-05 | 4130 | Payment Gateway | approved | Gateway fee normalization |
| BUD-FY27-Q3-06 | 4140 | Tax Automation | pending | Awaiting controller review |
| BUD-FY27-Q3-07 | 4150 | Revenue Assurance | approved | Linked to audit support |
| BUD-FY27-Q3-08 | 4160 | Billing Analytics | approved | Forecast model refresh |
| BUD-FY27-Q3-09 | 4170 | Customer Credits | pending | Credit reserve adjustment |
| BUD-FY27-Q3-10 | 4180 | Dunning Workflow | approved | Vendor renewal included |
| BUD-FY27-Q3-11 | 4190 | Subscription Ledger | approved | Ledger storage increase |
| BUD-FY27-Q3-12 | 4200 | Usage Rating | approved | Rating engine capacity |
| BUD-FY27-Q3-13 | 4210 | Finance Integrations | pending | ERP connector estimate |
| BUD-FY27-Q3-14 | 4220 | Billing Support | draft | Department budget update line |
| BUD-FY27-Q3-15 | 4230 | Dispute Management | approved | Case tooling allocation |
| BUD-FY27-Q3-16 | 4240 | Partner Billing | approved | Partner statement automation |
| BUD-FY27-Q3-17 | 4250 | Compliance Billing | pending | Policy review dependency |

## Department Budget Amounts

The following amounts are stored in the department budget worksheet for small operating allocations and monthly run-rate adjustments. Amounts are represented exactly as exported from the billing finance workbook.

| Amount | Ledger bucket | Description | Review cadence |
|---:|---|---|---|
| $1187.42 | BILL-OPS-MON | Invoice operations monthly tools | monthly |
| $1191.08 | BILL-OPS-ADJ | Minor invoice adjustment reserve | monthly |
| $1194.55 | BILL-PLAT-RUN | Platform run-rate buffer | monthly |
| $1198.20 | BILL-TAX-SVC | Tax service usage estimate | monthly |
| $1200.75 | BILL-COLL-SUP | Collections support allocation | monthly |
| $1201.66 | BILL-REV-QA | Revenue assurance QA pool | monthly |
| $1202.48 | BILL-ANL-ETL | Analytics ETL operating line | monthly |
| $1203.09 | BILL-SUP-OPS | Billing support department budget | monthly |
| $1204.31 | BILL-ERP-CON | ERP connector maintenance | monthly |
| $1206.84 | BILL-DUN-AUT | Dunning automation reserve | monthly |
| $1209.17 | BILL-CRD-RES | Customer credit reserve | monthly |
| $1211.03 | BILL-PAY-GWY | Payment gateway monitoring | monthly |
| $1214.60 | BILL-USG-RTE | Usage rating support | monthly |
| $1218.25 | BILL-PRT-STMT | Partner statement processing | monthly |
| $1220.90 | BILL-DSP-CASE | Dispute case tooling | monthly |
| $1224.12 | BILL-CMP-REV | Compliance review support | monthly |

## Variance Amount Snapshot

Variance amounts are calculated against the approved baseline and retained in the variance snapshot for controller review. These values are used for exception routing and trend reporting.

| Variance amount | Source line | Variance class | Controller note |
|---:|---|---|---|
| $612.44 | BILL-OPS-MON | favorable | Tool consolidation |
| $619.08 | BILL-PLAT-RUN | unfavorable | Capacity uplift |
| $623.75 | BILL-TAX-SVC | favorable | Lower filing volume |
| $631.20 | BILL-COLL-SUP | unfavorable | Support queue growth |
| $636.58 | BILL-REV-QA | favorable | Audit timing shift |
| $641.03 | BILL-ANL-ETL | unfavorable | ETL backfill window |
| $645.77 | BILL-ERP-CON | unfavorable | Connector patching |
| $648.99 | BILL-SUP-OPS | unfavorable | Support coverage update |
| $652.14 | BILL-DUN-AUT | favorable | Renewal discount |
| $657.80 | BILL-CRD-RES | unfavorable | Credit reserve movement |
| $663.25 | BILL-PAY-GWY | unfavorable | Monitoring expansion |
| $668.41 | BILL-USG-RTE | favorable | Rating cache savings |
| $672.96 | BILL-PRT-STMT | unfavorable | Statement volume increase |
| $679.33 | BILL-DSP-CASE | favorable | Case tooling deferral |
| $684.05 | BILL-CMP-REV | unfavorable | Compliance review hours |
| $689.72 | BILL-INT-OPS | favorable | Integration timing |

## Variance Percentage Bands

Variance percentages are rounded to one decimal place in the controller dashboard. The same values appear in `controls/variance_thresholds.yml` for routing rules.

| Variance percent | Band | Routing behavior | Dashboard color |
|---:|---|---|---|
| 4.1% | low | manager review | green |
| 4.4% | low | manager review | green |
| 4.6% | low | manager review | green |
| 4.8% | low | manager review | green |
| 5.0% | watch | finance analyst review | yellow |
| 5.2% | watch | finance analyst review | yellow |
| 5.4% | watch | finance analyst review | yellow |
| 5.6% | watch | finance analyst review | yellow |
| 5.7% | watch | finance analyst review | yellow |
| 5.9% | watch | finance analyst review | yellow |
| 6.1% | exception | controller review | orange |
| 6.3% | exception | controller review | orange |
| 6.5% | exception | controller review | orange |
| 6.8% | exception | controller review | orange |
| 7.0% | exception | controller review | orange |
| 7.2% | escalation | VP finance review | red |

## Allocation Percentage Matrix

Allocation percentages are used by the billing cost-center matrix to distribute shared finance tooling, support coverage, and platform operating costs. Percentages are rounded to one decimal place for the published packet.

| Allocation percent | Allocation pool | Applied to | Workbook tab |
|---:|---|---|---|
| 18.0% | Shared billing tools | Invoice Operations | allocation_matrix |
| 18.5% | Shared billing tools | Collections Systems | allocation_matrix |
| 19.0% | Shared billing tools | Payment Gateway | allocation_matrix |
| 19.5% | Shared billing tools | Tax Automation | allocation_matrix |
| 20.0% | Shared billing tools | Revenue Assurance | allocation_matrix |
| 20.5% | Shared billing tools | Billing Analytics | allocation_matrix |
| 21.0% | Shared billing tools | Customer Credits | allocation_matrix |
| 21.5% | Shared billing tools | Dunning Workflow | allocation_matrix |
| 22.0% | Shared billing tools | Subscription Ledger | allocation_matrix |
| 22.5% | Shared billing tools | Billing Support | allocation_matrix |
| 23.0% | Shared billing tools | Usage Rating | allocation_matrix |
| 23.5% | Shared billing tools | Finance Integrations | allocation_matrix |
| 24.0% | Shared billing tools | Dispute Management | allocation_matrix |
| 24.5% | Shared billing tools | Partner Billing | allocation_matrix |
| 25.0% | Shared billing tools | Compliance Billing | allocation_matrix |
| 25.5% | Shared billing tools | Revenue Operations | allocation_matrix |

## Control File Excerpt

```yaml
budget_cycle: FY27-Q3
source_workbook: exports/board_packet_fy27_q3.xlsx
request_register: budgets/fy27_q3_department_rollup.csv
variance_snapshot: budgets/fy27_q3_variance_snapshot.csv
allocation_matrix: budgets/fy27_q3_allocation_matrix.csv
approval_controls:
  controller_required_from: 6.1%
  analyst_watch_from: 5.0%
  published_allocation_pool: Shared billing tools
retention:
  archive_after_close: true
  close_period: FY27-Q3
```

## Data Stewardship

Budget request records are owned by FP&A. Department budget amounts and variance amounts are reconciled to the billing ledger export before publication. Allocation percentages are reviewed with cost-center owners during the quarterly planning close and retained with the board packet export.
