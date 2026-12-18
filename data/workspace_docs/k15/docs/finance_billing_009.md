# Billing Finance Budget Workspace

This repository contains static budget workbooks, allocation rules, and variance-control references used by the Billing Finance team for quarterly planning. The workspace is organized around cost-center ownership, field operations spend, and recurring budget update cycles. Files in this repository are treated as source artifacts for review packets, dashboard extracts, and monthly close commentary.

## Cost-center glossary

The following acronyms and initialisms are used in budget workbooks, allocation notes, and variance review decks. They are maintained here to keep naming consistent across finance, billing operations, and reporting exports.

| Code | Workspace usage |
|---|---|
| AR | Accounts receivable collections and cash application support |
| AP | Accounts payable invoice processing and vendor settlement |
| GL | General ledger close, journal review, and account mapping |
| FP&A | Forecasting, planning, and analysis ownership for budget updates |
| RevOps | Revenue operations support for billing workflow metrics |
| FinOps | Finance operations tooling, reconciliations, and automation |
| TaxOps | Indirect tax operations and jurisdictional filing support |
| Treasury | Cash management, banking fees, and liquidity reporting |
| BillingOps | Billing production support and exception handling |
| CreditOps | Credit review, holds, and customer risk monitoring |
| DealDesk | Commercial approval support and pricing exception review |
| SalesOps | Sales process administration and quota operations |
| CSOps | Customer success operations and renewal support |
| LegalOps | Contract operations, outside counsel tracking, and matter spend |
| ITFin | Technology finance allocations and software capitalization review |
| HRBP | Human resources business partner support for workforce planning |

## Budget workbook inventory

Budget files are stored under `budgets/` by operating area and quarter. Workbook names use lowercase area labels, quarter markers, and a short purpose suffix. The inventory below is the canonical list for the current budget update package.

```text
budgets/field_ops/q1_forecast.xlsx
budgets/field_ops/q2_forecast.xlsx
budgets/field_ops/q3_variance.xlsx
budgets/field_ops/q4_forecast.xlsx
budgets/field_ops/q3_headcount.xlsx
budgets/field_ops/q3_travel.xlsx
budgets/field_ops/q3_overtime.xlsx
budgets/field_ops/q3_supplies.xlsx
budgets/field_ops/q3_contractors.xlsx
budgets/field_ops/q3_training.xlsx
budgets/field_ops/q3_facilities.xlsx
budgets/field_ops/q3_equipment.xlsx
budgets/field_ops/q3_reforecast.xlsx
budgets/field_ops/q3_actuals.xlsx
budgets/field_ops/q3_commitments.xlsx
budgets/field_ops/q3_accruals.xlsx
```

Adjacent directories may contain supporting workbooks for billing operations, customer support, and shared services, but the field operations files above are the controlled set for the current variance packet. Workbook tabs should retain their exported names so downstream dashboard refreshes can match sheet references without manual remapping.

## Budget rule keys

Budget rule keys are referenced by the allocation engine, workbook validation macros, and dashboard metadata. Keys use lower camel case and are grouped by the type of control they represent. The following keys are active in the budget update configuration.

| Rule key | Purpose |
|---|---|
| accrualCutoffRule | Flags accrual entries posted outside the close calendar |
| allocationCapRule | Limits shared-cost allocation above approved thresholds |
| allocationFloorRule | Preserves minimum allocation for committed service lines |
| budgetLockRule | Prevents edits to approved baseline budget rows |
| carryForwardRule | Controls prior-quarter commitment rollover treatment |
| costCenterMapRule | Validates cost-center mapping against the finance hierarchy |
| forecastDriftRule | Detects forecast movement outside normal planning tolerance |
| headcountSyncRule | Compares workforce plan rows with HR source extracts |
| invoiceLagRule | Identifies vendor invoices delayed beyond expected timing |
| opexNormalizationRule | Normalizes recurring operating expense classifications |
| purchaseOrderRule | Checks purchase order coverage for committed spend |
| reclassReviewRule | Routes account reclassification items for controller review |
| runRateRule | Calculates expected spend based on recent monthly activity |
| seasonalityRule | Applies seasonal weighting to field operations expense lines |
| varianceAlertRule | Triggers variance commentary requirements for budget owners |
| vendorConcentrationRule | Highlights vendor spend concentration within a cost center |

Rule keys are stored as metadata rather than formulas in the workbook. This allows the same workbook to be consumed by the dashboard loader, the close package generator, and the budget commentary export without duplicating validation logic.

## Variance threshold reference

Variance percentages are used to determine whether a budget owner must provide commentary, whether a controller review is required, and whether the item appears in the executive summary. Percentages are expressed as absolute variance from the approved baseline unless a workbook tab states otherwise.

| Threshold | Classification | Typical handling |
|---:|---|---|
| 2.4% | Informational | Retained in workbook detail only |
| 3.1% | Informational | Included in supporting variance tab |
| 3.8% | Watch | Reviewed during analyst preparation |
| 4.6% | Watch | Added to cost-center notes if recurring |
| 5.0% | Commentary | Budget owner explanation expected |
| 5.7% | Commentary | Included in monthly close packet |
| 6.3% | Commentary | Controller review if tied to committed spend |
| 6.9% | Elevated | Added to variance dashboard summary |
| 7.4% | Elevated | Reviewed with finance business partner |
| 8.2% | Elevated | Included in budget update narrative |
| 8.9% | High | Requires mitigation or timing explanation |
| 9.5% | High | Reviewed in operating expense meeting |
| 10.1% | High | Added to executive summary appendix |
| 11.6% | Critical | Requires director-level acknowledgement |
| 12.8% | Critical | Requires forecast adjustment assessment |
| 14.0% | Critical | Escalated for quarterly planning review |

The classification table is intentionally separate from allocation percentages. Variance thresholds describe movement against budget, while allocation percentages describe how shared costs are distributed across cost centers.

## Allocation percentage reference

Allocation percentages are used for shared billing finance costs, field operations support, and cross-functional service charges. Percentages below are maintained as reference values for workbook validation and dashboard labeling.

| Allocation | Allocation pool |
|---:|---|
| 1.5% | Minor shared services adjustment |
| 2.0% | Billing support tooling reserve |
| 2.5% | Regional operations support |
| 3.0% | Customer billing exception handling |
| 3.5% | Finance systems administration |
| 4.0% | Shared reporting infrastructure |
| 4.5% | Vendor management support |
| 5.0% | Close operations support |
| 5.5% | Contract billing review |
| 6.0% | Field operations enablement |
| 6.5% | Revenue operations coordination |
| 7.0% | Billing analytics support |
| 7.5% | Standard field operations allocation |
| 8.0% | Expanded field operations allocation |
| 8.5% | High-touch billing support allocation |
| 9.0% | Temporary transition allocation |

Allocation values should be applied only through the approved workbook tabs or the allocation engine export. Manual overrides are tracked in the workbook notes tab and reconciled during the monthly close review.

## Repository layout

```text
.
├── budgets/
│   ├── field_ops/
│   │   ├── q1_forecast.xlsx
│   │   ├── q2_forecast.xlsx
│   │   ├── q3_variance.xlsx
│   │   ├── q4_forecast.xlsx
│   │   ├── q3_headcount.xlsx
│   │   ├── q3_travel.xlsx
│   │   ├── q3_overtime.xlsx
│   │   ├── q3_supplies.xlsx
│   │   ├── q3_contractors.xlsx
│   │   ├── q3_training.xlsx
│   │   ├── q3_facilities.xlsx
│   │   ├── q3_equipment.xlsx
│   │   ├── q3_reforecast.xlsx
│   │   ├── q3_actuals.xlsx
│   │   ├── q3_commitments.xlsx
│   │   └── q3_accruals.xlsx
│   ├── billing_ops/
│   ├── shared_services/
│   └── revenue_ops/
├── config/
│   ├── allocation-rules.yml
│   ├── variance-thresholds.yml
│   └── cost-center-map.yml
├── exports/
│   ├── dashboard/
│   └── close_packet/
└── docs/
    ├── budget-update.md
    └── workbook-controls.md
```

## Control notes

Budget update artifacts are versioned with the repository so that workbook changes, rule-key changes, and threshold changes can be reviewed together. The controlled workbook inventory is the source for dashboard refreshes and close packet generation. Any workbook not listed in the inventory is considered supplemental and is excluded from automated variance summaries unless added to the controlled set.

The cost-center glossary is used by workbook owners, dashboard labels, and commentary templates. Acronyms and initialisms should remain stable across quarters to avoid breaking historical comparisons. Rule keys should remain lower camel case because the allocation engine and workbook validation macros treat them as case-sensitive identifiers.
