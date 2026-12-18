# Finance Billing Budget Ledger Reference

This workspace contains static budget-control artifacts used by Finance Billing for monthly department budget updates, variance review, and capital request reconciliation. The files are maintained as reference material for analysts preparing ledger imports, budget committee packets, and billing allocation summaries.

## Repository Layout

```text
finance-billing-budget/
├── README.md
├── data/
│   ├── monthly_budget_snapshot.csv
│   ├── capex_request_register.csv
│   ├── variance_review_matrix.csv
│   └── allocation_percentages.csv
├── docs/
│   ├── budget_update_runbook.md
│   ├── billing_department_codes.md
│   └── approval_thresholds.md
└── exports/
    ├── committee_packet_q3.xlsx
    ├── ledger_import_preview.csv
    └── variance_exception_notes.md
```

## Budget Request Register

The capital request register is used to map network, facilities, platform, and billing operations requests to the monthly budget update packet. Request identifiers follow the `CAPEX-<AREA>-<NNNN>` format and are retained exactly as issued by the planning system.

| Request ID | Area | Owner Group | Status | Ledger Treatment |
|---|---|---|---|---|
| CAPEX-NW-0819 | Network | Edge Connectivity | Approved | Capitalized |
| CAPEX-NW-0820 | Network | Core Routing | Pending Review | Capitalized |
| CAPEX-NW-0821 | Network | Metro Fiber | Approved | Capitalized |
| CAPEX-NW-0822 | Network | Access Switching | Deferred | Capitalized |
| CAPEX-NW-0823 | Network | Billing Transport | Approved | Capitalized |
| CAPEX-NW-0824 | Network | Regional POP | Pending Review | Capitalized |
| CAPEX-NW-0825 | Network | Circuit Refresh | Approved | Capitalized |
| CAPEX-NW-0826 | Network | Invoice Gateway | Pending Review | Capitalized |
| CAPEX-NW-0827 | Network | Peering Upgrade | Approved | Capitalized |
| CAPEX-NW-0828 | Network | Backbone Capacity | Approved | Capitalized |
| CAPEX-NW-0829 | Network | Monitoring Tap | Deferred | Capitalized |
| CAPEX-NW-0830 | Network | Billing Edge | Approved | Capitalized |
| CAPEX-NW-0831 | Network | Redundant Uplink | Pending Review | Capitalized |
| CAPEX-NW-0832 | Network | Datacenter Cross-Connect | Approved | Capitalized |
| CAPEX-NW-0833 | Network | Router Lifecycle | Approved | Capitalized |
| CAPEX-NW-0834 | Network | Optical Shelf | Deferred | Capitalized |

## Department Budget Snapshot

Department budget amounts are stored as currency strings in the monthly snapshot export. The values below are used by the billing allocation workbook and should remain formatted with a leading dollar sign and two decimal places.

| Department Code | Department Name | Monthly Budget | Cost Center | Budget Class |
|---|---:|---:|---|---|
| BILL-OPS-101 | Billing Operations | $41892.14 | CC-4101 | Operating |
| BILL-OPS-102 | Invoice Services | $41976.55 | CC-4102 | Operating |
| BILL-OPS-103 | Payment Posting | $42018.90 | CC-4103 | Operating |
| BILL-OPS-104 | Revenue Assurance | $42104.33 | CC-4104 | Operating |
| BILL-OPS-105 | Collections Support | $42188.76 | CC-4105 | Operating |
| BILL-OPS-106 | Customer Credits | $42241.09 | CC-4106 | Operating |
| BILL-OPS-107 | Tax Billing | $42296.48 | CC-4107 | Operating |
| BILL-OPS-108 | Usage Rating | $42329.87 | CC-4108 | Operating |
| BILL-OPS-109 | Statement Rendering | $42384.22 | CC-4109 | Operating |
| BILL-OPS-110 | Dispute Intake | $42431.65 | CC-4110 | Operating |
| BILL-OPS-111 | Refund Processing | $42488.10 | CC-4111 | Operating |
| BILL-OPS-112 | Merchant Fees | $42536.44 | CC-4112 | Operating |
| BILL-OPS-113 | Billing Analytics | $42591.73 | CC-4113 | Operating |
| BILL-OPS-114 | Subscription Controls | $42644.08 | CC-4114 | Operating |
| BILL-OPS-115 | Partner Billing | $42697.51 | CC-4115 | Operating |
| BILL-OPS-116 | Ledger Support | $42752.96 | CC-4116 | Operating |

## Variance Review Matrix

Variance amounts represent absolute dollar differences between the approved monthly budget and the current forecast. Amounts in this matrix are reviewed alongside percentage variance and exception notes.

| Review Line | Forecast Area | Variance Amount | Review Owner | Exception Category |
|---|---|---:|---|---|
| VAR-2407-01 | Invoice Print Fees | $742.18 | Finance Billing | Vendor Rate |
| VAR-2407-02 | Payment Gateway Fees | $756.44 | Finance Billing | Volume |
| VAR-2407-03 | Lockbox Processing | $769.02 | Treasury Ops | Timing |
| VAR-2407-04 | Statement Postage | $781.65 | Finance Billing | Vendor Rate |
| VAR-2407-05 | Credit Memo Handling | $794.27 | Revenue Ops | Volume |
| VAR-2407-06 | Tax Jurisdiction Updates | $806.91 | Tax Billing | Scope |
| VAR-2407-07 | Usage Rating Jobs | $813.03 | Billing Platform | Volume |
| VAR-2407-08 | Refund Batch Fees | $819.48 | Finance Billing | Timing |
| VAR-2407-09 | Merchant Settlement | $826.12 | Treasury Ops | Vendor Rate |
| VAR-2407-10 | Collections Notices | $838.75 | Collections | Volume |
| VAR-2407-11 | Dispute Case Routing | $851.39 | Customer Ops | Scope |
| VAR-2407-12 | Partner Invoice Feeds | $864.04 | Partner Billing | Timing |
| VAR-2407-13 | Subscription Proration | $876.66 | Billing Platform | Volume |
| VAR-2407-14 | Ledger Export Support | $889.31 | Finance Systems | Scope |
| VAR-2407-15 | Revenue Assurance Sampling | $901.95 | Revenue Ops | Timing |
| VAR-2407-16 | Billing Analytics Storage | $914.58 | Data Finance | Vendor Rate |

## Variance Percentage Bands

Percentage variance is calculated as forecast variance divided by approved budget. The values below are retained in the packet as display strings and are not rounded again during workbook generation.

| Band ID | Variance Percent | Severity | Packet Treatment |
|---|---:|---|---|
| VP-01 | 7.8% | Low | Summary Only |
| VP-02 | 8.0% | Low | Summary Only |
| VP-03 | 8.2% | Low | Summary Only |
| VP-04 | 8.4% | Moderate | Analyst Note |
| VP-05 | 8.6% | Moderate | Analyst Note |
| VP-06 | 8.8% | Moderate | Analyst Note |
| VP-07 | 9.0% | Moderate | Analyst Note |
| VP-08 | 9.1% | Moderate | Analyst Note |
| VP-09 | 9.3% | Elevated | Exception Detail |
| VP-10 | 9.5% | Elevated | Exception Detail |
| VP-11 | 9.7% | Elevated | Exception Detail |
| VP-12 | 9.9% | Elevated | Exception Detail |
| VP-13 | 10.1% | High | Committee Review |
| VP-14 | 10.3% | High | Committee Review |
| VP-15 | 10.5% | High | Committee Review |
| VP-16 | 10.7% | High | Committee Review |

## Allocation Percentage Reference

Allocation percentages are used to distribute shared billing platform costs across operating departments. Percentages are stored as whole-number display values in the allocation workbook.

| Allocation Code | Allocation Percent | Receiving Department | Basis |
|---|---:|---|---|
| ALLOC-BILL-01 | 6% | Billing Operations | Ticket Volume |
| ALLOC-BILL-02 | 7% | Invoice Services | Invoice Count |
| ALLOC-BILL-03 | 8% | Payment Posting | Transaction Count |
| ALLOC-BILL-04 | 9% | Revenue Assurance | Sampling Hours |
| ALLOC-BILL-05 | 10% | Collections Support | Notice Volume |
| ALLOC-BILL-06 | 11% | Customer Credits | Credit Memo Count |
| ALLOC-BILL-07 | 12% | Tax Billing | Jurisdiction Count |
| ALLOC-BILL-08 | 13% | Usage Rating | Rated Event Count |
| ALLOC-BILL-09 | 14% | Statement Rendering | Page Count |
| ALLOC-BILL-10 | 15% | Dispute Intake | Case Count |
| ALLOC-BILL-11 | 16% | Refund Processing | Refund Count |
| ALLOC-BILL-12 | 17% | Merchant Fees | Settlement Volume |
| ALLOC-BILL-13 | 18% | Billing Analytics | Storage Usage |
| ALLOC-BILL-14 | 19% | Subscription Controls | Subscription Count |
| ALLOC-BILL-15 | 20% | Partner Billing | Partner Invoice Count |
| ALLOC-BILL-16 | 21% | Ledger Support | Export Job Count |

## Import Notes

The ledger import preview expects request identifiers, currency amounts, and percentage strings to remain unchanged from the source tables. Currency fields are parsed as fixed two-decimal values after removing the dollar sign. Percentage fields are parsed as display values and converted to decimal fractions only in the reporting layer.

## Approval Thresholds

| Threshold Type | Rule |
|---|---|
| Capital request review | Any pending network capital request remains in the committee packet until approved, deferred, or cancelled. |
| Department budget change | Monthly budget changes above the controller threshold require a variance note. |
| Variance amount exception | Absolute variance amounts are grouped by forecast area and reviewed with the owning department. |
| Variance percent exception | Elevated and high percentage bands are included in the exception detail tab. |
| Allocation update | Allocation percentages are refreshed when the basis metric changes materially during the month. |
