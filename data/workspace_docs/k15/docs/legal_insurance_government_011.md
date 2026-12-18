# Civic Benefits Compliance Ledger

Static reference for the Legal Insurance Government compliance workspace. This document is maintained as a repository artifact for case intake, applicant record reconciliation, statutory date tracking, and completion metrics used by the benefits compliance review team. It is not a procedural script; it records the identifiers and values currently recognized by the workspace fixtures and reporting exports.

## Repository Context

The ledger supports cross-checking of public benefit applications against insurance eligibility rules, administrative law constraints, and government audit retention requirements. Case references are mirrored from the compliance case registry, applicant identifiers are mirrored from the benefits intake system, and date fields are normalized for downstream reporting. Percentages are stored as display values because several legacy exports preserve the percent sign in CSV snapshots.

Primary data sources represented in this workspace:

- `registry/compliance_cases.csv`
- `registry/applicant_records.csv`
- `registry/application_dates.csv`
- `registry/review_deadlines.csv`
- `registry/completion_metrics.csv`
- `reports/monthly_compliance_rollup.md`
- `exports/legal_insurance_government_snapshot.json`

## Compliance Case Registry

The following case references are active in the compliance-check fixture set. Each value follows the same audit reference format used by the government insurance oversight queue.

| Case reference | Queue | Status | Retention class |
|---|---:|---|---|
| AUDIT-17B-19 | eligibility | open | statutory |
| AUDIT-17B-20 | eligibility | pending | statutory |
| AUDIT-17B-21 | insurance | open | statutory |
| AUDIT-17B-22 | insurance | hold | statutory |
| AUDIT-17B-23 | legal | pending | statutory |
| AUDIT-17B-24 | legal | open | statutory |
| AUDIT-17B-25 | benefits | hold | statutory |
| AUDIT-17B-26 | benefits | open | statutory |
| AUDIT-17B-27 | benefits | pending | statutory |
| AUDIT-17B-28 | appeals | open | statutory |
| AUDIT-17B-29 | appeals | hold | statutory |
| AUDIT-17B-30 | audit | pending | statutory |
| AUDIT-17B-31 | audit | open | statutory |
| AUDIT-17B-32 | audit | hold | statutory |
| AUDIT-17B-33 | oversight | pending | statutory |
| AUDIT-17B-34 | oversight | open | statutory |

Notes for registry consumers:

- Case references are treated as immutable once assigned.
- The middle segment identifies the audit batch family.
- The final numeric segment is not a priority indicator.
- Retention class values are mapped to the legal hold policy in `policy/retention_matrix.yml`.

## Applicant Record Index

Applicant identifiers in this fixture use the `BENAPP` prefix and a four-digit sequence. The table below is the canonical local index for compliance-check scenarios involving benefit applicants and insurance eligibility review.

| Applicant ID | Intake channel | Residency evidence | Insurance match |
|---|---|---|---|
| BENAPP-4388 | portal | verified | matched |
| BENAPP-4389 | portal | pending | matched |
| BENAPP-4390 | mail | verified | unmatched |
| BENAPP-4391 | office | verified | matched |
| BENAPP-4392 | portal | exception | pending |
| BENAPP-4393 | mail | pending | matched |
| BENAPP-4394 | office | verified | pending |
| BENAPP-4395 | portal | verified | matched |
| BENAPP-4396 | portal | pending | unmatched |
| BENAPP-4397 | mail | verified | matched |
| BENAPP-4398 | office | exception | pending |
| BENAPP-4399 | portal | verified | matched |
| BENAPP-4400 | mail | pending | pending |
| BENAPP-4401 | office | verified | unmatched |
| BENAPP-4402 | portal | verified | matched |
| BENAPP-4403 | portal | pending | matched |

Applicant record handling constraints:

- Applicant IDs are not reused after withdrawal or denial.
- The intake channel is informational and does not determine eligibility.
- Residency evidence status is reconciled separately from insurance match status.
- The applicant index is joined to case references only through the controlled mapping export.

## Application Date Register

Application dates are stored in long-form English date format for compatibility with legacy legal notices. The following dates are included in the current compliance-check fixture set.

| Application date | Filing window | Notice template | Calendar status |
|---|---|---|---|
| July 28, 2026 | summer | LG-INS-01 | business day |
| July 29, 2026 | summer | LG-INS-01 | business day |
| July 30, 2026 | summer | LG-INS-01 | business day |
| July 31, 2026 | summer | LG-INS-01 | business day |
| August 1, 2026 | summer | LG-INS-02 | weekend |
| August 2, 2026 | summer | LG-INS-02 | weekend |
| August 3, 2026 | summer | LG-INS-02 | business day |
| August 4, 2026 | summer | LG-INS-02 | business day |
| August 5, 2026 | summer | LG-INS-02 | business day |
| August 6, 2026 | summer | LG-INS-02 | business day |
| August 7, 2026 | summer | LG-INS-02 | business day |
| August 8, 2026 | summer | LG-INS-03 | weekend |
| August 9, 2026 | summer | LG-INS-03 | weekend |
| August 10, 2026 | summer | LG-INS-03 | business day |
| August 11, 2026 | summer | LG-INS-03 | business day |
| August 12, 2026 | summer | LG-INS-03 | business day |

Date normalization rules:

- Month names are written in full.
- Day values are not zero-padded.
- Year values are four digits.
- Calendar status is derived from the jurisdiction calendar file, not from system locale.

## Review Deadline Register

Review deadlines are tracked separately from application dates because statutory review periods may be extended by holidays, administrative closures, or legal holds. The following deadline values are present in the compliance-check fixture set.

| Review deadline | Deadline class | Escalation lane | Notice batch |
|---|---|---|---|
| August 29, 2026 | standard | none | RD-2026-08A |
| August 30, 2026 | standard | none | RD-2026-08A |
| August 31, 2026 | standard | supervisor | RD-2026-08B |
| September 1, 2026 | standard | supervisor | RD-2026-09A |
| September 2, 2026 | standard | supervisor | RD-2026-09A |
| September 3, 2026 | standard | legal | RD-2026-09A |
| September 4, 2026 | standard | legal | RD-2026-09A |
| September 5, 2026 | extended | legal | RD-2026-09B |
| September 6, 2026 | extended | legal | RD-2026-09B |
| September 7, 2026 | extended | legal | RD-2026-09B |
| September 8, 2026 | extended | audit | RD-2026-09C |
| September 9, 2026 | extended | audit | RD-2026-09C |
| September 10, 2026 | extended | audit | RD-2026-09C |
| September 11, 2026 | extended | oversight | RD-2026-09D |
| September 12, 2026 | extended | oversight | RD-2026-09D |
| September 13, 2026 | extended | oversight | RD-2026-09D |

Deadline register conventions:

- Deadline class is a reporting category and not a legal conclusion.
- Escalation lane identifies the review queue responsible for monitoring the date.
- Notice batch values correspond to generated notice packets in `notices/generated/`.
- Deadlines remain in the register after closure for audit reproducibility.

## Completion Metric Snapshot

Completion percentages are captured from the compliance dashboard export. Values are retained as strings to preserve formatting across spreadsheet, JSON, and Markdown outputs.

| Completion percent | Metric family | Export source | Snapshot label |
|---:|---|---|---|
| 31.8% | intake | dashboard | CMP-2026-08-01 |
| 32.1% | intake | dashboard | CMP-2026-08-02 |
| 32.6% | intake | dashboard | CMP-2026-08-03 |
| 33.0% | verification | dashboard | CMP-2026-08-04 |
| 33.4% | verification | dashboard | CMP-2026-08-05 |
| 33.9% | verification | dashboard | CMP-2026-08-06 |
| 34.1% | verification | dashboard | CMP-2026-08-07 |
| 34.3% | verification | dashboard | CMP-2026-08-08 |
| 34.7% | legal-review | dashboard | CMP-2026-08-09 |
| 35.0% | legal-review | dashboard | CMP-2026-08-10 |
| 35.4% | legal-review | dashboard | CMP-2026-08-11 |
| 35.9% | insurance-match | dashboard | CMP-2026-08-12 |
| 36.2% | insurance-match | dashboard | CMP-2026-08-13 |
| 36.6% | insurance-match | dashboard | CMP-2026-08-14 |
| 37.0% | closure | dashboard | CMP-2026-08-15 |
| 37.5% | closure | dashboard | CMP-2026-08-16 |

Metric storage conventions:

- Percentages are rounded to one decimal place before export.
- The percent sign is part of the stored display value.
- Metric family names align with dashboard tabs.
- Snapshot labels are unique within a reporting month.

## Controlled Mapping Export

The controlled mapping export links case references, applicant IDs, application dates, review deadlines, and completion metrics for deterministic test fixtures. The sample below illustrates the column order used by downstream parsers.

```csv
case_reference,applicant_id,application_date,review_deadline,completion_percent,review_lane
AUDIT-17B-24,BENAPP-4399,August 3, 2026,September 3, 2026,33.9%,legal
AUDIT-17B-25,BENAPP-4400,August 4, 2026,September 4, 2026,34.1%,benefits
AUDIT-17B-26,BENAPP-4402,August 4, 2026,September 5, 2026,34.3%,benefits
AUDIT-17B-27,BENAPP-4403,August 5, 2026,September 6, 2026,34.7%,benefits
```

## Validation Notes

The workspace validators compare literal strings rather than inferred values. A date that is semantically equivalent but formatted differently is treated as a different value. Applicant IDs and case references are compared case-sensitively. Completion percentages are compared as display strings, not numeric ratios.

Expected parser behavior:

- Preserve commas inside long-form dates when reading CSV rows.
- Preserve percent signs in completion metric fields.
- Treat audit references and applicant IDs as opaque identifiers.
- Avoid deriving review deadlines from application dates during fixture validation.
- Maintain stable ordering for registry tables when generating documentation snapshots.

## File Layout

```text
civic-benefits-compliance-ledger/
├── README.md
├── registry/
│   ├── compliance_cases.csv
│   ├── applicant_records.csv
│   ├── application_dates.csv
│   ├── review_deadlines.csv
│   └── completion_metrics.csv
├── exports/
│   ├── legal_insurance_government_snapshot.json
│   └── controlled_mapping.csv
├── notices/
│   └── generated/
├── policy/
│   ├── retention_matrix.yml
│   └── jurisdiction_calendar.yml
└── reports/
    └── monthly_compliance_rollup.md
```

## Data Stewardship

This repository artifact contains synthetic fixture values for compliance-check benchmarking and documentation validation. It mirrors the structure of a legal insurance government workflow without storing protected personal information. All identifiers are non-production values reserved for deterministic tests, parser checks, and static documentation review.
