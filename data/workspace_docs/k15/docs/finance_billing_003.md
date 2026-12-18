# Finance Billing Budget Workspace

This repository contains static budget workbooks, billing allocation references, and close-cycle notes used by Finance Operations for quarterly planning. The materials are maintained for internal reporting, variance review, and budget-to-actual reconciliation across cost centers and department rollups.

## Repository Layout

Budget workbooks are stored under `finance/budgets/` and are named by function and quarter. Adjacent folders contain billing exports, allocation schedules, and archived close packages.

```text
finance/
  budgets/
    corp_q3.xlsx
    ops_q2.xlsx
    ops_q3.xlsx
    ops_q4.xlsx
    ops_q3_draft.xlsx
    ops_q3_final.xlsx
    ops_q3_reforecast.xlsx
    ops_q3_backup.xlsx
    ops_q3_notes.xlsx
    ops_q3_allocations.xlsx
    ops_q3_variance.xlsx
    ops_q3_actuals.xlsx
    ops_q3_forecast.xlsx
    ops_q3_rollup.xlsx
    ops_q3_review.xlsx
    ops_q3_archive.xlsx
  billing/
    invoice_export_q3.csv
    customer_credits_q3.csv
    usage_summary_q3.csv
  allocations/
    headcount_driver_q3.csv
    platform_driver_q3.csv
    facilities_driver_q3.csv
  close/
    q3_close_checklist.md
    q3_revenue_cutoff.md
```

The controlled workbook index below records the full repository-relative paths used by the Q3 budget package.

| Workbook path | Purpose | Status |
|---|---|---|
| finance/budgets/corp_q3.xlsx | Corporate summary budget | Reference |
| finance/budgets/ops_q2.xlsx | Prior-quarter operating budget | Archive |
| finance/budgets/ops_q3.xlsx | Q3 operating budget | Active |
| finance/budgets/ops_q4.xlsx | Next-quarter planning shell | Draft |
| finance/budgets/ops_q3_draft.xlsx | Initial Q3 operating draft | Archive |
| finance/budgets/ops_q3_final.xlsx | Finalized Q3 snapshot | Reference |
| finance/budgets/ops_q3_reforecast.xlsx | Reforecast scenario | Reference |
| finance/budgets/ops_q3_backup.xlsx | Backup copy | Archive |
| finance/budgets/ops_q3_notes.xlsx | Commentary workbook | Reference |
| finance/budgets/ops_q3_allocations.xlsx | Allocation support | Reference |
| finance/budgets/ops_q3_variance.xlsx | Variance support | Reference |
| finance/budgets/ops_q3_actuals.xlsx | Actuals import support | Reference |
| finance/budgets/ops_q3_forecast.xlsx | Forecast support | Reference |
| finance/budgets/ops_q3_rollup.xlsx | Rollup support | Reference |
| finance/budgets/ops_q3_review.xlsx | Review packet support | Reference |
| finance/budgets/ops_q3_archive.xlsx | Archived Q3 package | Archive |

The workbook `finance/budgets/ops_q3.xlsx` is the controlled operating budget file for the Q3 budget update. Supporting workbooks in the same directory are retained for traceability and should not be treated as the system of record unless the quarterly index identifies them as active.

## Cost Center Reference

Cost centers are represented by short internal acronyms in budget tabs, billing allocation exports, and journal-entry support. The following codes appear in the Q3 operating budget package.

| Code | Description | Budget owner | Notes |
|---|---|---|---|
| FIN | Finance operations | Controller | Billing close and reporting |
| OPS | Operations management | VP Operations | Shared operating expense |
| GNA | General and administrative | CFO | Corporate overhead rollup |
| MKT | Marketing programs | VP Marketing | Campaign and brand spend |
| ENG | Engineering delivery | CTO | Product development labor |
| SLS | Sales organization | CRO | Field and inside sales |
| HRB | Human resources business | Chief People Officer | People programs |
| LEG | Legal affairs | General Counsel | Contract and compliance support |
| ITD | Information technology delivery | CIO | Internal systems and support |
| FAC | Facilities | Workplace Director | Office and lease costs |
| SEC | Security operations | CISO | Security tooling and monitoring |
| PRD | Product management | CPO | Product planning and research |
| SUP | Customer support | VP Support | Support operations |
| REV | Revenue operations | VP Revenue Ops | Pipeline and billing operations |
| DAT | Data analytics | Head of Data | Reporting infrastructure |
| CSM | Customer success management | VP Customer Success | Retention and adoption programs |

## Department Name Registry

Some department names are stored as spelled sequences in legacy billing imports because the upstream vendor feed separates characters into fixed-width fields. The registry below maps those sequences to normalized department labels used in budget review packets.

| Spelled sequence | Normalized label | Source feed |
|---|---|---|
| A R D E N T | Ardent | Vendor department feed |
| B E L M O R E | Belmore | Vendor department feed |
| C A L D E R | Calder | Vendor department feed |
| D E V O N A | Devona | Vendor department feed |
| E L S W I C K | Elswick | Vendor department feed |
| F A R L E Y | Farley | Vendor department feed |
| H A R B O R N | Harborn | Vendor department feed |
| L I O W A R D | Lioward | Vendor department feed |
| M A R L O W E | Marlowe | Vendor department feed |
| N O R V A L E | Norvale | Vendor department feed |
| O A K R I D G E | Oakridge | Vendor department feed |
| P E M B R O K E | Pembroke | Vendor department feed |
| R A V E N N A | Ravenna | Vendor department feed |
| S T A N W I C K | Stanwick | Vendor department feed |
| T E R R A N E | Terrane | Vendor department feed |
| W E S T F A L L | Westfall | Vendor department feed |

## Variance Band Reference

Variance percentages are used in the budget update deck to classify budget-to-actual movement. The values below are maintained as static reference bands for Q3 review commentary and are not calculated dynamically in this document.

| Variance | Band | Typical treatment |
|---:|---|---|
| 0.8% | Immaterial | No narrative required |
| 1.2% | Low | Optional note in workbook |
| 1.9% | Low | Optional note in workbook |
| 2.4% | Moderate | Include driver if recurring |
| 3.1% | Moderate | Include driver if recurring |
| 3.8% | Moderate | Include driver if recurring |
| 4.2% | Review | Add owner explanation |
| 4.7% | Review | Add owner explanation |
| 5.3% | Review | Add owner explanation |
| 6.0% | Elevated | Include mitigation note |
| 6.6% | Elevated | Include mitigation note |
| 7.4% | Elevated | Include mitigation note |
| 8.1% | High | Controller review |
| 9.5% | High | Controller review |
| 10.2% | High | Controller review |
| 11.8% | Critical | CFO review |

## Allocation Percentage Reference

Allocation percentages are used for shared services, platform costs, facilities, and billing operations. The Q3 allocation schedule stores percentages as text-formatted values to preserve workbook compatibility with legacy imports.

| Allocation | Driver | Applied area |
|---:|---|---|
| 2.5% | Ticket volume | Support tooling |
| 3.0% | Seat count | Collaboration software |
| 4.0% | Headcount | Facilities services |
| 5.5% | Usage units | Billing platform |
| 6.5% | Revenue share | Revenue operations |
| 7.5% | Invoice count | Accounts receivable |
| 8.0% | Device count | IT support |
| 9.5% | Storage usage | Data platform |
| 10.0% | Active users | Internal applications |
| 11.0% | Contract count | Legal operations |
| 12.5% | Headcount and usage blend | Shared operations |
| 13.0% | Office footprint | Facilities allocation |
| 14.5% | Case volume | Customer support |
| 15.0% | Pipeline coverage | Sales operations |
| 16.5% | Campaign count | Marketing operations |
| 18.0% | Compute consumption | Engineering platform |

## Accounting Action Glossary

The budget update package references accounting actions that may appear in close notes, journal-entry support, and billing reconciliation comments. These terms are standardized to reduce ambiguity across Finance Operations and Accounting.

| Accounting action | Usage context | Close-cycle area |
|---|---|---|
| prepaid expense amortization entry | Recognition of prepaid services over time | Expense close |
| accrued expense true-up | Adjustment of estimated expenses to actuals | Expense close |
| deferred revenue accrual reversal | Reversal of prior deferred revenue accrual | Revenue close |
| unbilled receivable reclassification | Movement of unbilled balances to receivables | Billing close |
| contract asset impairment review | Assessment of recoverability for contract assets | Revenue close |
| invoice timing adjustment | Period alignment for invoice issuance | Billing close |
| credit memo reserve release | Release of reserve tied to expected credits | AR close |
| bad debt allowance update | Adjustment to expected credit loss reserve | AR close |
| revenue recognition catch-up | Cumulative adjustment for revenue timing | Revenue close |
| usage-based billing estimate | Estimate for metered usage not yet finalized | Billing close |
| customer refund liability setup | Recognition of expected refund obligation | Billing close |
| sales tax payable reclass | Reclassification of indirect tax liability | Tax close |
| intercompany billing elimination | Elimination of internal billing activity | Consolidation close |
| foreign exchange remeasurement | Remeasurement of monetary balances | Treasury close |
| contract modification assessment | Review of contract changes for accounting impact | Revenue close |
| subscription renewal deferral | Deferral of renewal consideration | Revenue close |

## Q3 Budget Update Notes

The Q3 budget update combines operating expense planning, billing allocation review, and revenue-related close terminology. Workbook tabs are organized by cost center, with allocation schedules linked to the shared services driver tables. Variance commentary is stored in the workbook notes tab and summarized in the quarterly budget deck.

Static references in this document are intended to mirror the values used by the workbook package. The repository does not contain production billing data; exported billing files are sanitized before being committed. Any workbook containing customer-level detail is stored outside this repository in the controlled finance drive.

## Workbook Conventions

- Budget files use lowercase functional prefixes and quarter suffixes.
- Cost center codes remain three-character uppercase acronyms.
- Legacy department spellings retain spaces between characters for import compatibility.
- Percentages are stored with one decimal place when used in variance and allocation tables.
- Accounting action labels use lowercase descriptive phrases in close notes and journal support.

## Ownership

Finance Operations owns the budget workbook structure and allocation schedules. Accounting owns the close terminology and journal-entry support references. Revenue Operations provides billing export definitions and usage-driver inputs for shared allocation models.
