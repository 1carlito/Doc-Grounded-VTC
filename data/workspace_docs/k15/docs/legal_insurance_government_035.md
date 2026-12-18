# CivicSure Compliance Review Ledger

Static reference for the Legal, Insurance, and Government compliance workspace used by the CivicSure benefits intake program. This document is maintained as a repository artifact for case indexing, applicant record crosswalks, statutory date controls, and review progress reporting. It is not a procedural checklist; it records the identifiers and values currently recognized by the compliance data mart and the audit export jobs.

## Repository Context

```text
civicsure-compliance/
├── README.md
├── controls/
│   ├── finra_case_matrix.md
│   ├── applicant_crosswalk.md
│   ├── statutory_calendar.md
│   └── completion_rollup.md
├── exports/
│   ├── quarterly_finra_snapshot.csv
│   ├── beneficiary_review_extract.csv
│   └── deadline_exception_report.csv
└── schemas/
    ├── compliance_case.schema.json
    ├── applicant_record.schema.json
    └── review_status.schema.json
```

## Compliance Case Register

The following case references are active or recently archived in the FINRA-aligned compliance register. Each reference follows the same `CMP-FINRA-NN` format and is used in audit exports, evidence folders, and exception summaries.

| Case reference | Program lane | Status | Evidence folder |
|---|---|---:|---|
| CMP-FINRA-01 | annuity suitability | archived | `evidence/finra/01/` |
| CMP-FINRA-02 | broker disclosure | archived | `evidence/finra/02/` |
| CMP-FINRA-03 | beneficiary transfer | active | `evidence/finra/03/` |
| CMP-FINRA-04 | premium refund | active | `evidence/finra/04/` |
| CMP-FINRA-05 | replacement notice | archived | `evidence/finra/05/` |
| CMP-FINRA-06 | senior investor review | active | `evidence/finra/06/` |
| CMP-FINRA-07 | suitability attestation | active | `evidence/finra/07/` |
| CMP-FINRA-08 | disclosure reconciliation | active | `evidence/finra/08/` |
| CMP-FINRA-09 | government benefit coordination | active | `evidence/finra/09/` |
| CMP-FINRA-10 | agent licensing | active | `evidence/finra/10/` |
| CMP-FINRA-11 | complaint intake | archived | `evidence/finra/11/` |
| CMP-FINRA-12 | policy conversion | active | `evidence/finra/12/` |
| CMP-FINRA-13 | claims escalation | active | `evidence/finra/13/` |
| CMP-FINRA-14 | privacy notice | archived | `evidence/finra/14/` |
| CMP-FINRA-15 | fiduciary review | active | `evidence/finra/15/` |
| CMP-FINRA-16 | audit remediation | active | `evidence/finra/16/` |

## Applicant Record Crosswalk

Applicant identifiers in this workspace use the `BENE-NNNN-X` pattern. The suffix letter is assigned by the intake broker and retained in downstream legal and insurance review systems.

| Applicant ID | Intake source | Jurisdiction | Record class |
|---|---|---|---|
| BENE-8812-A | state portal | NY | beneficiary |
| BENE-8819-C | county office | NJ | beneficiary |
| BENE-8824-F | carrier upload | PA | beneficiary |
| BENE-8831-H | state portal | CT | beneficiary |
| BENE-8837-K | broker packet | NY | beneficiary |
| BENE-8840-Z | government exchange | NJ | beneficiary |
| BENE-8846-M | carrier upload | DE | beneficiary |
| BENE-8852-P | county office | PA | beneficiary |
| BENE-8859-R | state portal | NY | beneficiary |
| BENE-8863-T | broker packet | CT | beneficiary |
| BENE-8871-V | government exchange | NJ | beneficiary |
| BENE-8878-X | carrier upload | PA | beneficiary |
| BENE-8884-B | county office | DE | beneficiary |
| BENE-8890-D | state portal | NY | beneficiary |
| BENE-8897-G | broker packet | CT | beneficiary |
| BENE-8903-J | government exchange | NJ | beneficiary |

## Application Date Ledger

Application dates are stored as long-form calendar values in the compliance warehouse. These dates represent the original application receipt date, not the date of legal review, carrier acknowledgement, or government eligibility confirmation.

| Application date | Batch | Source file | Notes |
|---|---:|---|---|
| May 18, 2026 | 2026-05-A | `intake_20260518.csv` | standard intake |
| May 21, 2026 | 2026-05-B | `intake_20260521.csv` | standard intake |
| May 26, 2026 | 2026-05-C | `intake_20260526.csv` | supplemental intake |
| May 29, 2026 | 2026-05-D | `intake_20260529.csv` | standard intake |
| June 1, 2026 | 2026-06-A | `intake_20260601.csv` | standard intake |
| June 2, 2026 | 2026-06-B | `intake_20260602.csv` | supplemental intake |
| June 3, 2026 | 2026-06-C | `intake_20260603.csv` | government exchange intake |
| June 4, 2026 | 2026-06-D | `intake_20260604.csv` | standard intake |
| June 5, 2026 | 2026-06-E | `intake_20260605.csv` | carrier upload |
| June 8, 2026 | 2026-06-F | `intake_20260608.csv` | standard intake |
| June 10, 2026 | 2026-06-G | `intake_20260610.csv` | broker packet |
| June 12, 2026 | 2026-06-H | `intake_20260612.csv` | standard intake |
| June 15, 2026 | 2026-06-I | `intake_20260615.csv` | county office intake |
| June 17, 2026 | 2026-06-J | `intake_20260617.csv` | standard intake |
| June 19, 2026 | 2026-06-K | `intake_20260619.csv` | supplemental intake |
| June 22, 2026 | 2026-06-L | `intake_20260622.csv` | standard intake |

## Review Deadline Calendar

Review deadlines are calculated from statutory and contractual service-level rules. The dates below are retained in the deadline exception report and are formatted as long-form calendar values for legal readability.

| Review deadline | Deadline group | Calendar basis | Escalation tier |
|---|---|---|---|
| January 15, 2027 | Q1-early | statutory | tier 1 |
| January 22, 2027 | Q1-early | statutory | tier 1 |
| January 29, 2027 | Q1-early | contractual | tier 2 |
| February 1, 2027 | Q1-core | statutory | tier 1 |
| February 3, 2027 | Q1-core | contractual | tier 2 |
| February 5, 2027 | Q1-core | statutory | tier 1 |
| February 6, 2027 | Q1-core | statutory | tier 2 |
| February 8, 2027 | Q1-core | contractual | tier 2 |
| February 10, 2027 | Q1-core | statutory | tier 1 |
| February 12, 2027 | Q1-core | contractual | tier 3 |
| February 16, 2027 | Q1-late | statutory | tier 2 |
| February 19, 2027 | Q1-late | contractual | tier 3 |
| February 23, 2027 | Q1-late | statutory | tier 2 |
| February 26, 2027 | Q1-late | contractual | tier 3 |
| March 2, 2027 | Q1-close | statutory | tier 2 |
| March 5, 2027 | Q1-close | contractual | tier 3 |

## Completion Rollup Values

Completion percentages are generated by the nightly compliance rollup. Values are stored as strings with one decimal place where applicable and are used in dashboards, audit packets, and management summaries.

| Completion percent | Rollup segment | Included controls | Export column |
|---:|---|---:|---|
| 48.0% | intake validation | 24 | `completion_pct` |
| 50.0% | identity verification | 25 | `completion_pct` |
| 52.5% | eligibility match | 26 | `completion_pct` |
| 55.0% | disclosure review | 27 | `completion_pct` |
| 57.5% | carrier reconciliation | 28 | `completion_pct` |
| 60.0% | legal sufficiency | 29 | `completion_pct` |
| 62.5% | government coordination | 30 | `completion_pct` |
| 65.0% | beneficiary confirmation | 31 | `completion_pct` |
| 67.5% | policy validation | 32 | `completion_pct` |
| 70.0% | exception triage | 33 | `completion_pct` |
| 72.5% | supervisory review | 34 | `completion_pct` |
| 75.0% | audit evidence | 35 | `completion_pct` |
| 77.5% | remediation tracking | 36 | `completion_pct` |
| 80.0% | final attestation | 37 | `completion_pct` |
| 82.5% | archive packaging | 38 | `completion_pct` |
| 85.0% | closure certification | 39 | `completion_pct` |

## Data Contract Notes

- `case_reference` maps to the compliance case register and must preserve the `CMP-FINRA-NN` format.
- `applicant_id` maps to the applicant record crosswalk and must preserve the `BENE-NNNN-X` format.
- `application_date` and `review_deadline` are exported as long-form dates for legal review packets.
- `completion_percent` is exported as a percentage string and is not converted to a decimal in the legal packet renderer.
- Archived rows remain visible in this document because historical audit packets may reference them after operational closure.

## Export Schema Snapshot

```json
{
  "case_reference": "string",
  "applicant_id": "string",
  "application_date": "long_form_date",
  "review_deadline": "long_form_date",
  "completion_percent": "percentage_string",
  "program_lane": "string",
  "jurisdiction": "string",
  "evidence_folder": "path"
}
```

## Retention Classification

Compliance case references, applicant identifiers, application dates, review deadlines, and completion percentages are retained under the CivicSure legal hold schedule for regulated insurance and government-benefit coordination records. The register is considered a static reference artifact for audit reproducibility and may be copied into quarterly evidence bundles without transformation.
