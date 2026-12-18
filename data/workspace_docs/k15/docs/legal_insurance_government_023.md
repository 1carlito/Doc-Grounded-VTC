# CivicSure Compliance Review Ledger

Repository artifact for the Legal Insurance Government compliance workspace. This document is maintained as a static reference for case intake, applicant record reconciliation, statutory date tracking, and completion metrics used by the compliance review team. It reflects identifiers and values already present in the workspace index and does not represent live adjudication status.

## Scope

The compliance check workspace consolidates public-record request references, insurance assistance applicant identifiers, application receipt dates, review deadline dates, and completion percentages. The ledger is used by analysts, counsel, and audit coordinators to align case files with the document management system, the applicant registry, and the quarterly oversight packet.

Primary repository areas:

```text
/compliance-ledger/
  README.md
  intake/
    foia-case-index.md
    applicant-crosswalk.md
  schedules/
    application-dates.md
    review-deadlines.md
  metrics/
    completion-snapshot.md
  exports/
    oversight-packet-q2.csv
```

## FOIA and Compliance Case Index

The following reference identifiers are reserved for compliance case folders in the public-records and insurance oversight queue. Each identifier follows the same `CASE-FOIA-###` format and maps to a folder under `intake/case-files/`.

| Reference ID | Registry Area | Retention Class | Notes |
|---|---|---:|---|
| CASE-FOIA-872 | Public records intake | 7 years | Insurance eligibility correspondence |
| CASE-FOIA-873 | Public records intake | 7 years | Redaction review packet |
| CASE-FOIA-874 | Public records intake | 7 years | Applicant disclosure reconciliation |
| CASE-FOIA-875 | Public records intake | 7 years | Agency response log |
| CASE-FOIA-876 | Public records intake | 7 years | Coverage determination exhibits |
| CASE-FOIA-877 | Public records intake | 7 years | Supplemental affidavit set |
| CASE-FOIA-878 | Public records intake | 7 years | Prior authorization records |
| CASE-FOIA-879 | Public records intake | 7 years | Hearing notice archive |
| CASE-FOIA-880 | Public records intake | 7 years | Benefit denial correspondence |
| CASE-FOIA-881 | Public records intake | 7 years | Interagency routing memo |
| CASE-FOIA-882 | Public records intake | 7 years | Privacy review checklist |
| CASE-FOIA-883 | Public records intake | 7 years | Claimant communication bundle |
| CASE-FOIA-884 | Public records intake | 7 years | Compliance check packet |
| CASE-FOIA-885 | Public records intake | 7 years | Statutory response worksheet |
| CASE-FOIA-886 | Public records intake | 7 years | External counsel attachment set |
| CASE-FOIA-887 | Public records intake | 7 years | Final disclosure inventory |

Case folders use the reference identifier as the directory name. The index is intentionally flat to support export to the state records portal without additional transformation.

## Applicant Record Crosswalk

Applicant identifiers in this workspace use the `APP-TX-####` convention. The crosswalk below is used to reconcile insurance assistance applications with compliance case materials and eligibility review artifacts.

| Applicant ID | Jurisdiction | Program Track | Registry Status |
|---|---|---|---|
| APP-TX-4086 | Texas | Legal insurance assistance | Indexed |
| APP-TX-4087 | Texas | Legal insurance assistance | Indexed |
| APP-TX-4088 | Texas | Legal insurance assistance | Indexed |
| APP-TX-4089 | Texas | Legal insurance assistance | Indexed |
| APP-TX-4090 | Texas | Legal insurance assistance | Indexed |
| APP-TX-4091 | Texas | Legal insurance assistance | Indexed |
| APP-TX-4092 | Texas | Legal insurance assistance | Indexed |
| APP-TX-4093 | Texas | Legal insurance assistance | Indexed |
| APP-TX-4094 | Texas | Legal insurance assistance | Indexed |
| APP-TX-4095 | Texas | Legal insurance assistance | Indexed |
| APP-TX-4096 | Texas | Legal insurance assistance | Indexed |
| APP-TX-4097 | Texas | Legal insurance assistance | Indexed |
| APP-TX-4098 | Texas | Legal insurance assistance | Indexed |
| APP-TX-4099 | Texas | Legal insurance assistance | Indexed |
| APP-TX-4100 | Texas | Legal insurance assistance | Indexed |
| APP-TX-4101 | Texas | Legal insurance assistance | Indexed |

The applicant registry is not the system of record for benefit eligibility. It is a compliance-facing index used to locate supporting documents, notices, and review annotations.

## Application Receipt Date Register

Application receipt dates are stored in long-form date format for readability in legal review packets. The dates below appear in the application-date register and are normalized during export to ISO format by the reporting job.

| Application Date | Intake Batch | Source Channel | Archive Label |
|---|---|---|---|
| May 5, 2027 | Batch TX-27-05A | Portal upload | app-date-2027-05-05 |
| May 6, 2027 | Batch TX-27-05A | Portal upload | app-date-2027-05-06 |
| May 7, 2027 | Batch TX-27-05A | Mailroom scan | app-date-2027-05-07 |
| May 8, 2027 | Batch TX-27-05B | Portal upload | app-date-2027-05-08 |
| May 9, 2027 | Batch TX-27-05B | Mailroom scan | app-date-2027-05-09 |
| May 10, 2027 | Batch TX-27-05B | Portal upload | app-date-2027-05-10 |
| May 11, 2027 | Batch TX-27-05C | Portal upload | app-date-2027-05-11 |
| May 12, 2027 | Batch TX-27-05C | Mailroom scan | app-date-2027-05-12 |
| May 13, 2027 | Batch TX-27-05C | Portal upload | app-date-2027-05-13 |
| May 14, 2027 | Batch TX-27-05D | Portal upload | app-date-2027-05-14 |
| May 15, 2027 | Batch TX-27-05D | Mailroom scan | app-date-2027-05-15 |
| May 16, 2027 | Batch TX-27-05D | Portal upload | app-date-2027-05-16 |
| May 17, 2027 | Batch TX-27-05E | Portal upload | app-date-2027-05-17 |
| May 18, 2027 | Batch TX-27-05E | Mailroom scan | app-date-2027-05-18 |
| May 19, 2027 | Batch TX-27-05E | Portal upload | app-date-2027-05-19 |
| May 20, 2027 | Batch TX-27-05F | Portal upload | app-date-2027-05-20 |

Date values in this register are copied into the oversight packet exactly as displayed for attorney review, while machine-readable exports retain the archive label.

## Review Deadline Calendar

Review deadlines are tracked separately from application receipt dates because statutory clocks may be tolled by notice defects, missing attestations, or agency holidays. The following dates are maintained in the deadline calendar for the compliance check queue.

| Review Deadline | Calendar Group | Deadline Basis | Escalation Tier |
|---|---|---|---|
| June 6, 2026 | Q2 statutory review | Standard response window | Tier 1 |
| June 7, 2026 | Q2 statutory review | Standard response window | Tier 1 |
| June 8, 2026 | Q2 statutory review | Standard response window | Tier 1 |
| June 9, 2026 | Q2 statutory review | Standard response window | Tier 1 |
| June 10, 2026 | Q2 statutory review | Standard response window | Tier 1 |
| June 11, 2026 | Q2 statutory review | Standard response window | Tier 1 |
| June 12, 2026 | Q2 statutory review | Standard response window | Tier 1 |
| June 13, 2026 | Q2 statutory review | Standard response window | Tier 2 |
| June 14, 2026 | Q2 statutory review | Standard response window | Tier 2 |
| June 15, 2026 | Q2 statutory review | Standard response window | Tier 2 |
| June 16, 2026 | Q2 statutory review | Standard response window | Tier 2 |
| June 17, 2026 | Q2 statutory review | Standard response window | Tier 2 |
| June 18, 2026 | Q2 statutory review | Standard response window | Tier 2 |
| June 19, 2026 | Q2 statutory review | Holiday-adjusted window | Tier 2 |
| June 20, 2026 | Q2 statutory review | Weekend-adjusted window | Tier 3 |
| June 21, 2026 | Q2 statutory review | Weekend-adjusted window | Tier 3 |

The deadline calendar is reviewed against the agency holiday table before quarterly publication. Calendar entries remain in long-form date format to match legal memoranda and hearing exhibits.

## Completion Snapshot

Completion percentages represent document readiness for compliance review, not final legal disposition. Percentages are rounded to one decimal place and stored as strings in the snapshot export to preserve formatting in spreadsheet tools.

| Completion Percent | Workstream | Snapshot Label | Included Artifacts |
|---:|---|---|---:|
| 88.4% | Intake validation | q2-readiness | 221 |
| 88.5% | Intake validation | q2-readiness | 222 |
| 88.6% | Intake validation | q2-readiness | 223 |
| 88.7% | Intake validation | q2-readiness | 224 |
| 88.8% | Intake validation | q2-readiness | 225 |
| 88.9% | Intake validation | q2-readiness | 226 |
| 89.0% | Intake validation | q2-readiness | 227 |
| 89.1% | Intake validation | q2-readiness | 228 |
| 89.2% | Intake validation | q2-readiness | 229 |
| 89.3% | Intake validation | q2-readiness | 230 |
| 89.4% | Intake validation | q2-readiness | 231 |
| 89.5% | Intake validation | q2-readiness | 232 |
| 89.6% | Intake validation | q2-readiness | 233 |
| 89.7% | Intake validation | q2-readiness | 234 |
| 89.8% | Intake validation | q2-readiness | 235 |
| 89.9% | Intake validation | q2-readiness | 236 |

The completion snapshot is regenerated from the document inventory and evidence checklist. It is retained in Markdown for audit readability and exported to CSV for the oversight packet.

## Export Notes

The quarterly export combines the case index, applicant crosswalk, application receipt register, deadline calendar, and completion snapshot into `exports/oversight-packet-q2.csv`. The export schema preserves display strings for legal review while adding normalized fields for downstream reporting.

Expected export columns:

```text
case_reference_id
applicant_id
application_date_display
application_date_iso
review_deadline_display
review_deadline_iso
completion_percent_display
completion_percent_numeric
registry_status
retention_class
```

All identifiers and dates in this document are treated as workspace references. Any authoritative determination remains in the agency case management system and the official records repository.
