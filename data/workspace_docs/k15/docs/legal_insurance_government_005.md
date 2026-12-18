# CivicSure Compliance Review Binder

Static reference for the Legal, Insurance, and Government compliance workspace used by the CivicSure eligibility and benefits intake program. This binder consolidates case identifiers, applicant record numbers, intake calendar anchors, review deadlines, completion metrics, and control vocabulary used by the compliance review team. Entries are maintained as repository artifacts for audit reproducibility and are not a substitute for the system of record.

## Repository Scope

The workspace supports compliance checks for regulated insurance applications routed through state benefit exchanges, county assistance offices, and delegated legal review queues. The artifacts below are used by analysts to reconcile intake metadata, HIPAA handling controls, and government retention requirements across case packets.

Primary folders:

```text
/compliance-binder/
  README.md
  controls/
    control-glossary.md
    hipaa-crosswalk.md
    retention-matrix.md
  cases/
    compliance-case-index.md
    applicant-record-index.md
  calendars/
    application-dates.md
    review-deadlines.md
  metrics/
    completion-snapshot.md
```

## Compliance Case Index

The following reference identifiers are reserved for compliance case packets in the HIPAA and public-benefits review stream. Identifiers use the `CMP-HIPAA-000` pattern and may appear in intake exports, legal hold notices, and quality assurance summaries.

| Reference ID | Review stream | Status label | Retention class |
|---|---|---|---|
| CMP-HIPAA-036 | Eligibility intake | Open review | Seven-year regulated |
| CMP-HIPAA-037 | Eligibility intake | Evidence pending | Seven-year regulated |
| CMP-HIPAA-038 | County exchange | Open review | Seven-year regulated |
| CMP-HIPAA-039 | County exchange | Supervisor review | Seven-year regulated |
| CMP-HIPAA-040 | Legal escalation | Evidence pending | Seven-year regulated |
| CMP-HIPAA-041 | Legal escalation | Open review | Seven-year regulated |
| CMP-HIPAA-042 | Eligibility intake | Compliance check | Seven-year regulated |
| CMP-HIPAA-043 | Eligibility intake | Supervisor review | Seven-year regulated |
| CMP-HIPAA-044 | State exchange | Open review | Seven-year regulated |
| CMP-HIPAA-045 | State exchange | Evidence pending | Seven-year regulated |
| CMP-HIPAA-046 | Appeals support | Compliance check | Seven-year regulated |
| CMP-HIPAA-047 | Appeals support | Open review | Seven-year regulated |
| CMP-HIPAA-048 | Legal escalation | Supervisor review | Seven-year regulated |
| CMP-HIPAA-049 | County exchange | Compliance check | Seven-year regulated |
| CMP-HIPAA-050 | State exchange | Open review | Seven-year regulated |
| CMP-HIPAA-051 | Eligibility intake | Evidence pending | Seven-year regulated |

## Applicant Record Index

Applicant identifiers in this binder are masked operational record numbers used for cross-system reconciliation. They are not full member IDs and do not contain Social Security numbers, claim numbers, or medical record numbers. The `APP-CA-000000` format denotes California intake routing for the current compliance cycle.

| Applicant record | Intake channel | Packet type | Verification tier |
|---|---|---|---|
| APP-CA-772891 | County portal | Insurance subsidy | Tier 2 |
| APP-CA-772892 | County portal | Insurance subsidy | Tier 2 |
| APP-CA-772893 | State exchange | Medicaid bridge | Tier 3 |
| APP-CA-772894 | State exchange | Medicaid bridge | Tier 3 |
| APP-CA-772895 | Assisted enrollment | Insurance subsidy | Tier 2 |
| APP-CA-772896 | Assisted enrollment | Legal aid referral | Tier 4 |
| APP-CA-772897 | County portal | Insurance subsidy | Tier 2 |
| APP-CA-772898 | State exchange | Medicaid bridge | Tier 3 |
| APP-CA-772899 | Assisted enrollment | Legal aid referral | Tier 4 |
| APP-CA-772900 | County portal | Insurance subsidy | Tier 2 |
| APP-CA-772901 | State exchange | Medicaid bridge | Tier 3 |
| APP-CA-772902 | Assisted enrollment | Insurance subsidy | Tier 2 |
| APP-CA-772903 | County portal | Legal aid referral | Tier 4 |
| APP-CA-772904 | State exchange | Medicaid bridge | Tier 3 |
| APP-CA-772905 | Assisted enrollment | Insurance subsidy | Tier 2 |
| APP-CA-772906 | County portal | Insurance subsidy | Tier 2 |

## Application Date Register

Application dates are normalized to long-form calendar values for legal correspondence, audit exhibits, and government reporting extracts. The dates below represent intake anchors used in the spring 2026 compliance batch.

| Application date | Batch window | Intake note |
|---|---|---|
| April 18, 2026 | Spring 2026-A | Weekend intake carryover |
| April 19, 2026 | Spring 2026-A | Weekend intake carryover |
| April 20, 2026 | Spring 2026-A | Standard business intake |
| April 21, 2026 | Spring 2026-A | Standard business intake |
| April 22, 2026 | Spring 2026-A | Standard business intake |
| April 23, 2026 | Spring 2026-A | Standard business intake |
| April 24, 2026 | Spring 2026-A | Standard business intake |
| April 25, 2026 | Spring 2026-A | Weekend intake carryover |
| April 26, 2026 | Spring 2026-A | Weekend intake carryover |
| April 27, 2026 | Spring 2026-B | Standard business intake |
| April 28, 2026 | Spring 2026-B | Standard business intake |
| April 29, 2026 | Spring 2026-B | Standard business intake |
| April 30, 2026 | Spring 2026-B | Standard business intake |
| May 1, 2026 | Spring 2026-B | Standard business intake |
| May 2, 2026 | Spring 2026-B | Weekend intake carryover |
| May 3, 2026 | Spring 2026-B | Weekend intake carryover |

## Review Deadline Register

Review deadlines are calculated from intake date, packet complexity, legal hold status, and applicable state response windows. Dates are stored in long-form format to match notice templates and compliance exhibits.

| Review deadline | Deadline class | Calendar basis |
|---|---|---|
| June 5, 2026 | Standard | Forty-two day review |
| June 6, 2026 | Standard | Forty-two day review |
| June 7, 2026 | Standard | Forty-two day review |
| June 8, 2026 | Standard | Forty-two day review |
| June 9, 2026 | Standard | Forty-two day review |
| June 10, 2026 | Standard | Forty-two day review |
| June 11, 2026 | Standard | Forty-two day review |
| June 12, 2026 | Standard | Forty-two day review |
| June 13, 2026 | Extended | Legal review buffer |
| June 14, 2026 | Extended | Legal review buffer |
| June 15, 2026 | Extended | Legal review buffer |
| June 16, 2026 | Extended | Legal review buffer |
| June 17, 2026 | Extended | Legal review buffer |
| June 18, 2026 | Extended | Legal review buffer |
| June 19, 2026 | Extended | Legal review buffer |
| June 20, 2026 | Extended | Legal review buffer |

## Completion Snapshot

Completion percentages are generated from the compliance checklist engine after evidence indexing, identity verification, notice review, and control attestation are reconciled. Percentages are rounded to one decimal place for dashboard parity.

| Completion value | Dashboard band | Interpretation |
|---|---|---|
| 82.1% | Amber | Evidence reconciliation active |
| 83.4% | Amber | Evidence reconciliation active |
| 84.0% | Amber | Evidence reconciliation active |
| 84.7% | Amber | Evidence reconciliation active |
| 85.2% | Amber | Control attestation active |
| 85.9% | Amber | Control attestation active |
| 86.3% | Amber | Control attestation active |
| 86.8% | Amber | Control attestation active |
| 87.1% | Amber | Control attestation active |
| 87.6% | Amber | Control attestation active |
| 88.0% | Green pending | Final notice review active |
| 88.5% | Green pending | Final notice review active |
| 89.2% | Green pending | Final notice review active |
| 89.9% | Green pending | Final notice review active |
| 90.4% | Green pending | Final notice review active |
| 91.0% | Green pending | Final notice review active |

## Compliance Control Glossary

Control terms are used consistently across the HIPAA crosswalk, insurance eligibility checklist, and government records retention matrix. The terms below are lowercase glossary entries to match the control taxonomy used in analyst notes and automated exports.

| Control term | Control family | Evidence source |
|---|---|---|
| minimum necessary review | HIPAA privacy | Access log extract |
| designated record set mapping | HIPAA privacy | Data inventory |
| notice of privacy practices | HIPAA privacy | Applicant notice archive |
| authorization validation | HIPAA privacy | Consent packet |
| disclosure accounting | HIPAA privacy | Disclosure ledger |
| privacy audit trail | HIPAA privacy | Access log extract |
| role based access review | Security administration | Identity governance report |
| legal hold preservation | Records management | Hold notice register |
| retention schedule alignment | Records management | Retention matrix |
| adverse action notice review | Insurance compliance | Notice template archive |
| eligibility determination trace | Insurance compliance | Rules engine export |
| consent revocation handling | HIPAA privacy | Consent packet |
| breach risk assessment | Incident response | Incident worksheet |
| data minimization check | Privacy governance | Intake field inventory |
| secure transmission verification | Security administration | Message gateway log |
| applicant identity proofing | Program integrity | Verification worksheet |

## Crosswalk Notes

- Compliance case identifiers are indexed separately from applicant records to preserve separation between legal review artifacts and eligibility intake records.
- Application dates and review deadlines are represented as display dates because notice templates, appeal packets, and government correspondence use long-form calendar values.
- Completion values are dashboard snapshots and may differ from raw checklist counts when evidence items are suppressed under legal privilege.
- Control glossary terms are intentionally stable across quarterly releases to support consistent audit sampling and defensible retention practices.

## Retention and Access Classification

All artifacts in this binder are classified as internal regulated compliance material. Access is limited to compliance analysts, legal reviewers, privacy officers, and authorized government program administrators. Exported copies inherit the retention class of the associated compliance case packet. Audit logs for binder access are retained under the same seven-year regulated retention class unless a legal hold extends the period.
