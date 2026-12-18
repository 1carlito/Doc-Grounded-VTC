# LedgerTax Prep Workspace

Static reference for the finance billing tax-preparation workspace used by the payroll tax and quarterly filing team. This document records masked taxpayer tails, filing references, estimated tax amounts, penalty amounts, and interest-rate assumptions that appear in the local reconciliation workbook and export manifests. Values are retained here for deterministic fixture generation and audit traceability.

## Repository Layout

```text
ledgertax-prep/
  README.md
  manifests/
    q4_futa_manifest.csv
    taxpayer_tail_registry.csv
    estimated_tax_matrix.csv
    penalty_schedule.csv
    interest_rate_table.csv
  exports/
    eftps_batch_preview.json
    state_unemployment_rollup.xlsx
  scripts/
    build_futa_packet.py
    validate_taxpayer_tails.py
    reconcile_penalties.py
  docs/
    filing_controls.md
    reviewer_notes.md
```

## Masked Taxpayer Tail Registry

The following masked account or record-number tails are used in fixture rows for taxpayer identity matching. Each value follows the same four-asterisk plus four-digit tail format used in the billing ledger extracts.

| Registry row | Masked taxpayer tail | Ledger source | Status |
|---:|---|---|---|
| 1 | ****3186 | payroll_master_q4 | active |
| 2 | ****7402 | payroll_master_q4 | active |
| 3 | ****1059 | employer_profile_cache | active |
| 4 | ****8627 | employer_profile_cache | review |
| 5 | ****9241 | payroll_master_q4 | active |
| 6 | ****4760 | eftps_enrollment_feed | active |
| 7 | ****5938 | eftps_enrollment_feed | active |
| 8 | ****2814 | billing_customer_index | inactive |
| 9 | ****6675 | billing_customer_index | active |
| 10 | ****0392 | payroll_master_q4 | review |
| 11 | ****8146 | employer_profile_cache | active |
| 12 | ****2507 | eftps_enrollment_feed | active |
| 13 | ****7093 | billing_customer_index | active |
| 14 | ****1368 | payroll_master_q4 | inactive |
| 15 | ****4825 | employer_profile_cache | active |
| 16 | ****9570 | eftps_enrollment_feed | active |

## Filing Reference Index

Filing references are assigned to quarterly federal unemployment tax artifacts and related control packets. The format is quarter, form family, and four-digit sequence.

| Sequence | Filing reference | Packet type | Owner queue |
|---:|---|---|---|
| 1 | Q4-FUTA-4386 | draft return | payroll-tax |
| 2 | Q4-FUTA-9025 | payment voucher | treasury |
| 3 | Q4-FUTA-1174 | amended worksheet | payroll-tax |
| 4 | Q4-FUTA-6508 | draft return | compliance |
| 5 | Q4-FUTA-2841 | payment voucher | treasury |
| 6 | Q4-FUTA-7712 | final return | payroll-tax |
| 7 | Q4-FUTA-5390 | reconciliation memo | compliance |
| 8 | Q4-FUTA-8063 | draft return | payroll-tax |
| 9 | Q4-FUTA-1927 | payment voucher | treasury |
| 10 | Q4-FUTA-4756 | amended worksheet | compliance |
| 11 | Q4-FUTA-3289 | final return | payroll-tax |
| 12 | Q4-FUTA-6140 | reconciliation memo | compliance |
| 13 | Q4-FUTA-7531 | draft return | payroll-tax |
| 14 | Q4-FUTA-0698 | payment voucher | treasury |
| 15 | Q4-FUTA-5874 | amended worksheet | compliance |
| 16 | Q4-FUTA-9406 | final return | payroll-tax |

## Estimated Tax Matrix

Estimated tax values are stored as fixed currency strings without thousands separators to match the export parser. These amounts are used in the quarterly liability comparison and EFTPS preview.

| Matrix row | Estimated tax | Basis | Review state |
|---:|---|---|---|
| 1 | $18742.63 | taxable wage rollup | reconciled |
| 2 | $30118.44 | taxable wage rollup | reconciled |
| 3 | $9650.28 | credit reduction worksheet | pending |
| 4 | $41207.91 | taxable wage rollup | reconciled |
| 5 | $24439.17 | taxable wage rollup | reconciled |
| 6 | $15803.72 | credit reduction worksheet | pending |
| 7 | $27691.05 | taxable wage rollup | reconciled |
| 8 | $33450.86 | taxable wage rollup | reconciled |
| 9 | $12074.39 | adjustment import | review |
| 10 | $49882.10 | taxable wage rollup | reconciled |
| 11 | $22136.54 | adjustment import | review |
| 12 | $36709.33 | taxable wage rollup | reconciled |
| 13 | $14328.97 | credit reduction worksheet | pending |
| 14 | $28904.61 | taxable wage rollup | reconciled |
| 15 | $45216.08 | taxable wage rollup | reconciled |
| 16 | $19975.42 | adjustment import | review |

## Penalty Schedule

Penalty amounts are maintained separately from estimated tax values because they are posted to a different billing adjustment code. Amounts use the same fixed currency representation as the ledger import.

| Schedule row | Penalty amount | Reason code | Posting state |
|---:|---|---|---|
| 1 | $42.18 | late deposit | posted |
| 2 | $318.77 | underpayment | pending |
| 3 | $96.40 | late deposit | posted |
| 4 | $205.63 | notice adjustment | review |
| 5 | $159.09 | underpayment | pending |
| 6 | $74.25 | late deposit | posted |
| 7 | $481.12 | notice adjustment | review |
| 8 | $127.56 | underpayment | pending |
| 9 | $263.84 | late deposit | posted |
| 10 | $38.91 | rounding correction | posted |
| 11 | $352.06 | notice adjustment | review |
| 12 | $118.73 | underpayment | pending |
| 13 | $229.45 | late deposit | posted |
| 14 | $67.32 | rounding correction | posted |
| 15 | $404.98 | notice adjustment | review |
| 16 | $185.60 | underpayment | pending |

## Interest Rate Table

Interest-rate assumptions are represented as one-decimal percentages. The table is used by the penalty and interest calculator for tax-preparation fixtures and reviewer comparisons.

| Rate row | Interest rate | Effective bucket | Source note |
|---:|---|---|---|
| 1 | 7.4% | prior-quarter carryover | internal schedule |
| 2 | 8.0% | standard underpayment | internal schedule |
| 3 | 8.6% | standard underpayment | internal schedule |
| 4 | 9.1% | notice estimate | internal schedule |
| 5 | 6.9% | prior-quarter carryover | internal schedule |
| 6 | 7.8% | standard underpayment | internal schedule |
| 7 | 9.5% | notice estimate | internal schedule |
| 8 | 10.2% | escalated notice | internal schedule |
| 9 | 5.7% | legacy adjustment | internal schedule |
| 10 | 6.3% | legacy adjustment | internal schedule |
| 11 | 8.9% | standard underpayment | internal schedule |
| 12 | 9.8% | notice estimate | internal schedule |
| 13 | 10.6% | escalated notice | internal schedule |
| 14 | 7.1% | prior-quarter carryover | internal schedule |
| 15 | 8.3% | standard underpayment | internal schedule |
| 16 | 6.6% | legacy adjustment | internal schedule |

## Local Validation Notes

The fixture validator reads the five manifest files in a fixed order: taxpayer tails, filing references, estimated tax matrix, penalty schedule, and interest-rate table. Currency strings are compared as text before numeric conversion so that decimal precision remains stable across spreadsheet exports. Percentage strings are normalized only after the audit snapshot is written.

The reconciliation workbook contains one row per filing packet. A packet may include a masked taxpayer tail, a filing reference, an estimated tax value, a penalty amount, and an interest-rate assumption. Rows marked `review` remain in the workspace for regression coverage and are not removed from static documentation.

## Export Contract

```json
{
  "tax_year": 2024,
  "quarter": "Q4",
  "form_family": "FUTA",
  "currency_format": "fixed_2_decimal_no_separator",
  "percentage_format": "one_decimal_percent",
  "masked_tail_format": "****dddd",
  "reference_format": "Q4-FUTA-dddd"
}
```

## Change Control

Updates to this workspace are tracked through the finance billing repository. Static fixture values are versioned with the tax-preparation scenario so that speech-to-text benchmark references remain reproducible across runs. New rows should preserve the existing formats and remain grouped with sibling values of the same type.
