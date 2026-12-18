# PreAuth Desk Reference

Static workspace reference for the healthcare administration preauthorization queue. This document is maintained as a local artifact for intake coordinators, benefits analysts, and utilization review staff who reconcile payer portal entries with the internal case ledger. It is not a clinical guideline and does not replace payer policy, medical necessity criteria, or contract language.

## Repository Layout

```text
preauth-desk/
  README.md
  intake/
    payer-roster.md
    case-ledger-q4-2026.md
    member-crosswalk.md
  coding/
    procedure-code-index.md
    bundled-services.md
  finance/
    estimate-schedule.md
    allowed-amount-notes.md
  calendar/
    service-date-holds.md
  exports/
    payer-upload-template.csv
```

## Intake Ledger: Orthopedic Preauthorization Batch

The following identifiers are used in the Q4 orthopedic preauthorization batch ledger. Entries may represent draft, submitted, pending-clinical, approved, denied, or withdrawn cases depending on the payer portal status at the time of export. The identifier format is retained exactly as received from the payer or clearinghouse.

| Preauthorization ID | Payer Line | Queue Status | Intake Lane |
|---|---|---|---|
| PA-2026-704 | Medicaid Advantage | pending-clinical | ortho-joint |
| PA-2026-718 | Medicaid Advantage | submitted | ortho-joint |
| PA-2026-722 | Commercial PPO | draft | ortho-joint |
| PA-2026-731 | Medicaid Advantage | pending-clinical | ortho-joint |
| PA-2026-736 | Commercial PPO | approved | ortho-joint |
| PA-2026-742 | Medicare Advantage | submitted | ortho-joint |
| PA-2026-755 | Medicaid Advantage | denied | ortho-joint |
| PA-2026-761 | Commercial HMO | pending-peer-review | ortho-joint |
| PA-2026-774 | Medicare Advantage | approved | ortho-joint |
| PA-2026-789 | Medicaid Advantage | submitted | ortho-joint |
| PA-2026-803 | Commercial PPO | withdrawn | ortho-joint |
| PA-2026-817 | Medicaid Advantage | pending-clinical | ortho-joint |
| PA-2026-829 | Medicare Advantage | submitted | ortho-joint |
| PA-2026-846 | Commercial HMO | approved | ortho-joint |
| PA-2026-852 | Medicaid Advantage | draft | ortho-joint |
| PA-2026-869 | Commercial PPO | pending-clinical | ortho-joint |

## Member Crosswalk

Member identifiers in this workspace are payer-facing account or record numbers. They are stored separately from internal medical record numbers and should be matched against name, date of birth, and payer plan before any outbound submission. The values below are sample ledger rows from the same intake batch.

| Member ID | Plan Segment | Eligibility Source | Crosswalk State |
|---|---|---|---|
| MCD-0007641 | Medicaid Advantage | portal | verified |
| MCD-0007658 | Medicaid Advantage | portal | verified |
| MCD-0007663 | Medicaid Advantage | clearinghouse | needs-review |
| MCD-0007679 | Medicaid Advantage | portal | verified |
| MCD-0007690 | Medicaid Advantage | portal | inactive-review |
| MCD-0007704 | Medicaid Advantage | clearinghouse | verified |
| MCD-0007712 | Medicaid Advantage | portal | verified |
| MCD-0007726 | Medicaid Advantage | portal | needs-review |
| MCD-0007731 | Medicaid Advantage | clearinghouse | verified |
| MCD-0007748 | Medicaid Advantage | portal | verified |
| MCD-0007760 | Medicaid Advantage | portal | coordination-review |
| MCD-0007775 | Medicaid Advantage | clearinghouse | verified |
| MCD-0007789 | Medicaid Advantage | portal | verified |
| MCD-0007802 | Medicaid Advantage | portal | inactive-review |
| MCD-0007816 | Medicaid Advantage | clearinghouse | verified |
| MCD-0007830 | Medicaid Advantage | portal | needs-review |

## Procedure Code Index

Procedure codes are represented in the local index with the payer prefix retained for clarity. The index is used for routing, benefit category selection, and attachment checklist generation. Code descriptions are abbreviated for administrative use and are not intended for billing education.

| Procedure Code | Administrative Description | Attachment Set |
|---|---|---|
| CPT-20610 | major joint injection | office-note |
| CPT-20985 | computer-assisted surgical navigation | operative-plan |
| CPT-23472 | shoulder arthroplasty | imaging-and-history |
| CPT-24363 | elbow arthroplasty | imaging-and-history |
| CPT-25447 | wrist arthroplasty/reconstruction | imaging-and-history |
| CPT-27130 | total hip arthroplasty | imaging-and-history |
| CPT-27134 | revision total hip arthroplasty | imaging-and-history |
| CPT-27446 | unicompartmental knee arthroplasty | imaging-and-history |
| CPT-27447 | total knee arthroplasty | imaging-and-history |
| CPT-27486 | revision total knee arthroplasty | imaging-and-history |
| CPT-27487 | revision total knee arthroplasty complex | imaging-and-history |
| CPT-29881 | knee arthroscopy meniscectomy | office-note |
| CPT-29888 | arthroscopic ACL reconstruction | imaging-and-history |
| CPT-63047 | lumbar decompression | spine-review |
| CPT-64483 | transforaminal epidural injection | pain-review |
| CPT-64721 | carpal tunnel release | office-note |

## Service Date Holds

Service dates are tracked in long-form calendar notation to match payer portal exports and appointment scheduling reports. Dates in this table are administrative placeholders for authorization timing, not confirmation of clinical readiness or facility availability.

| Service Date | Scheduling Bucket | Authorization Timing Note |
|---|---|---|
| September 18, 2026 | late-Q3 overflow | standard review window |
| September 25, 2026 | late-Q3 overflow | standard review window |
| October 1, 2026 | Q4 week 1 | expedited review possible |
| October 2, 2026 | Q4 week 1 | standard review window |
| October 4, 2026 | Q4 week 1 | weekend facility hold |
| October 6, 2026 | Q4 week 2 | standard review window |
| October 9, 2026 | Q4 week 2 | standard review window |
| October 13, 2026 | Q4 week 3 | clinical packet due |
| October 16, 2026 | Q4 week 3 | standard review window |
| October 20, 2026 | Q4 week 4 | payer holiday proximity |
| October 23, 2026 | Q4 week 4 | standard review window |
| October 27, 2026 | Q4 week 5 | standard review window |
| October 30, 2026 | Q4 week 5 | month-end review |
| November 3, 2026 | Q4 week 6 | standard review window |
| November 6, 2026 | Q4 week 6 | standard review window |
| November 10, 2026 | Q4 week 7 | clinical packet due |

## Estimate Schedule

Estimated costs are stored as currency strings from the benefits worksheet. These values may reflect allowed amount estimates, patient responsibility projections, or bundled administrative estimates depending on the payer contract. Final adjudication may differ.

| Estimated Cost | Estimate Type | Finance Note |
|---:|---|---|
| $1425.60 | allowed estimate | contract schedule A |
| $1512.75 | patient responsibility projection | deductible remaining |
| $1638.20 | allowed estimate | contract schedule B |
| $1744.95 | bundled estimate | implant carveout review |
| $1820.10 | allowed estimate | contract schedule A |
| $1899.50 | patient responsibility projection | coinsurance applied |
| $1968.04 | allowed estimate | contract schedule B |
| $2042.88 | bundled estimate | facility component included |
| $2115.30 | allowed estimate | contract schedule C |
| $2260.45 | patient responsibility projection | deductible remaining |
| $2388.90 | bundled estimate | implant carveout review |
| $2499.99 | allowed estimate | contract schedule C |
| $2575.25 | patient responsibility projection | coinsurance applied |
| $2684.70 | bundled estimate | facility component included |
| $2798.15 | allowed estimate | contract schedule D |
| $2910.40 | patient responsibility projection | deductible remaining |

## Case Assembly Notes

A complete orthopedic preauthorization packet generally includes the payer request form, member eligibility confirmation, procedure code selection, diagnosis support, conservative treatment history, imaging report, and provider order. The local ledger separates administrative identifiers from clinical attachments so that staff can reconcile payer portal status without duplicating protected health information in operational notes.

Status values in the intake ledger are normalized for reporting. A payer portal may display equivalent wording such as received, in review, additional information requested, medical director review, approved, not certified, or cancelled. The normalized status should be updated only from a source document or portal export retained in the case folder.

## Export Columns

```csv
preauthorization_id,member_id,procedure_code,service_date,estimated_cost,payer_line,queue_status,intake_lane
```

The export template preserves the exact text formatting shown in the ledger tables. Currency values remain strings, long-form dates remain long-form dates, and payer-facing identifiers are not converted to numeric fields. Spreadsheet applications may strip leading zeroes from member identifiers if the column is not imported as text.

## Retention and Audit

Administrative preauthorization artifacts are retained according to the organization retention schedule and payer contract requirements. Local working files should contain only the minimum necessary information for queue management. Clinical documentation belongs in the designated document management system, not in this reference workspace.

Change history for this document is maintained through repository commits. Batch tables are refreshed from approved operational exports and should not be treated as a live payer portal connection.
