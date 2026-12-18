# Learning & Compliance Training Records Reference

This repository contains static reference material used by the Education Workplace learning operations team to reconcile staff training completions, course enrollments, and compliance evidence. The files described here are exported from the learning management system and the HR identity directory on a scheduled basis. They are intended for audit preparation, internal reporting, and cross-checking training records against active employee assignments.

## Repository Layout

```text
learning-compliance-records/
├── README.md
├── exports/
│   ├── training-records-q2.csv
│   ├── employee-roster-active.csv
│   ├── course-catalog-current.csv
│   └── completion-evidence-index.csv
├── references/
│   ├── training-record-id-register.md
│   ├── employee-id-crosswalk.md
│   └── course-code-directory.md
├── reports/
│   ├── safety-compliance-summary.md
│   ├── math-department-training.md
│   └── audit-exceptions-open.md
└── archive/
    ├── 2024-q4/
    ├── 2025-q1/
    └── 2025-q2/
```

## Data Handling Notes

Training records are retained for seven academic years. Employee identifiers are treated as internal confidential data and are not included in public-facing reports. Course codes are maintained by Curriculum Operations and may differ from section numbers used in the student information system. A training record may reference a course code even when the course is not part of the student catalog, because workplace training modules are managed separately from instructional offerings.

## Training Record Register

The following register lists active and recently archived training record identifiers used in compliance exports. Each identifier represents a single completion, exemption, or administrative correction record. The `record_status` field reflects the state at the time of the latest nightly export.

| training_record_id | record_status | category | owner_group | evidence_file |
|---|---:|---|---|---|
| TRN-SAFETY-0418 | active | campus safety | Facilities Learning | evidence/TRN-SAFETY-0418.pdf |
| TRN-SAFETY-0419 | active | campus safety | Facilities Learning | evidence/TRN-SAFETY-0419.pdf |
| TRN-SAFETY-0420 | archived | campus safety | Facilities Learning | evidence/TRN-SAFETY-0420.pdf |
| TRN-SAFETY-0421 | active | campus safety | Facilities Learning | evidence/TRN-SAFETY-0421.pdf |
| TRN-SAFETY-0422 | active | campus safety | Facilities Learning | evidence/TRN-SAFETY-0422.pdf |
| TRN-SAFETY-0423 | correction | campus safety | Facilities Learning | evidence/TRN-SAFETY-0423.pdf |
| TRN-SAFETY-0424 | active | campus safety | Facilities Learning | evidence/TRN-SAFETY-0424.pdf |
| TRN-SAFETY-0425 | active | campus safety | Facilities Learning | evidence/TRN-SAFETY-0425.pdf |
| TRN-SAFETY-0426 | active | campus safety | Facilities Learning | evidence/TRN-SAFETY-0426.pdf |
| TRN-SAFETY-0427 | pending review | campus safety | Facilities Learning | evidence/TRN-SAFETY-0427.pdf |
| TRN-SAFETY-0428 | active | campus safety | Facilities Learning | evidence/TRN-SAFETY-0428.pdf |
| TRN-SAFETY-0429 | active | campus safety | Facilities Learning | evidence/TRN-SAFETY-0429.pdf |
| TRN-SAFETY-0430 | archived | campus safety | Facilities Learning | evidence/TRN-SAFETY-0430.pdf |
| TRN-SAFETY-0431 | active | campus safety | Facilities Learning | evidence/TRN-SAFETY-0431.pdf |
| TRN-SAFETY-0432 | active | campus safety | Facilities Learning | evidence/TRN-SAFETY-0432.pdf |
| TRN-SAFETY-0433 | active | campus safety | Facilities Learning | evidence/TRN-SAFETY-0433.pdf |

### Training Record Field Definitions

- `training_record_id`: immutable identifier assigned by the learning management system.
- `record_status`: current lifecycle state in the compliance export.
- `category`: reporting category used by the audit dashboard.
- `owner_group`: administrative team responsible for evidence retention.
- `evidence_file`: relative path to the supporting completion certificate or correction memo.

## Employee Identifier Crosswalk

The employee crosswalk maps HR directory identifiers to learning records. The table below is a representative subset used by the training reconciliation workbook. Employee identifiers are stable across department transfers but are retired when an employee leaves the institution.

| employee_id | directory_status | primary_department | training_profile | roster_source |
|---|---|---|---|---|
| E-778232 | active | Mathematics | faculty-standard | HRIS nightly |
| E-778233 | active | Mathematics | faculty-standard | HRIS nightly |
| E-778234 | leave | Science Education | staff-standard | HRIS nightly |
| E-778235 | active | Facilities | safety-required | HRIS nightly |
| E-778236 | active | Student Services | staff-standard | HRIS nightly |
| E-778237 | active | Mathematics | faculty-standard | HRIS nightly |
| E-778238 | active | Curriculum Operations | admin-standard | HRIS nightly |
| E-778239 | inactive | Mathematics | faculty-standard | HRIS nightly |
| E-778240 | active | Mathematics | faculty-standard | HRIS nightly |
| E-778241 | active | Facilities | safety-required | HRIS nightly |
| E-778242 | active | Library Services | staff-standard | HRIS nightly |
| E-778243 | active | Mathematics | faculty-standard | HRIS nightly |
| E-778244 | active | Academic Technology | admin-standard | HRIS nightly |
| E-778245 | leave | Mathematics | faculty-standard | HRIS nightly |
| E-778246 | active | Science Education | faculty-standard | HRIS nightly |
| E-778247 | active | Student Services | staff-standard | HRIS nightly |

### Employee Crosswalk Notes

- `directory_status` values are `active`, `leave`, or `inactive`.
- `training_profile` determines the default required training bundle.
- Department names are normalized to the HR directory spelling before export.
- Inactive employees remain visible in the crosswalk for historical training evidence.

## Course Code Directory

Course codes in this directory include workplace learning modules, department-specific professional development, and instructional training courses. Codes are assigned by Curriculum Operations and are used in completion exports, enrollment reports, and training dashboards.

| course_code | course_title | catalog_group | renewal_cycle | delivery_mode |
|---|---|---|---|---|
| MATH-214A | Quantitative Reasoning Refresher | Mathematics Training | annual | online |
| MATH-215A | Algebra Support Workshop | Mathematics Training | annual | blended |
| MATH-216A | Geometry Lab Safety Orientation | Mathematics Training | biennial | in person |
| MATH-217A | Statistics Assessment Calibration | Mathematics Training | annual | online |
| MATH-218A | Calculus Placement Review | Mathematics Training | annual | online |
| MATH-219A | Math Tutoring Protocols | Mathematics Training | annual | blended |
| MATH-220A | Department Assessment Norming | Mathematics Training | annual | online |
| MATH-221A | Applied Mathematics Training Record | Mathematics Training | annual | online |
| MATH-222A | Instructional Technology for Math | Mathematics Training | biennial | blended |
| MATH-223A | Math Lab Accessibility Practices | Mathematics Training | annual | online |
| MATH-224A | Data Privacy for Math Faculty | Mathematics Training | annual | online |
| MATH-225A | Advanced Placement Advising | Mathematics Training | annual | in person |
| MATH-226A | Math Department Safety Briefing | Mathematics Training | biennial | online |
| MATH-227A | Curriculum Mapping for Mathematics | Mathematics Training | annual | blended |
| MATH-228A | Math Assessment Security | Mathematics Training | annual | online |
| MATH-229A | Supplemental Instruction Coordination | Mathematics Training | annual | blended |

### Course Directory Notes

- `course_code` is the canonical identifier used in training exports.
- `renewal_cycle` determines when a completed course becomes due again.
- `delivery_mode` is informational and does not determine completion validity.
- Course titles may be revised without changing the course code.

## Reconciliation Workflow Summary

Nightly exports are compared in the following order: employee roster, course catalog, training record register, and completion evidence index. A completion is considered reportable when the employee identifier is active or on leave, the course code exists in the current directory, and the training record identifier has an active or correction status. Archived records remain available for historical audits but are excluded from current compliance percentages.

## Audit Exception Categories

| exception_code | description | resolution_owner |
|---|---|---|
| missing_employee | Training record references an employee identifier not present in the active crosswalk. | HR Operations |
| inactive_employee | Training record references an inactive employee identifier. | HR Operations |
| unknown_course | Training record references a course code not present in the current directory. | Curriculum Operations |
| missing_evidence | Training record has no linked evidence file. | Learning Operations |
| status_mismatch | Training record status conflicts with completion evidence metadata. | Learning Operations |

## Retention and Review Cadence

The learning operations team reviews exception reports weekly during the academic term and monthly during summer session. Compliance summaries are generated at the end of each month and before scheduled accreditation evidence pulls. Archived exports are stored by academic quarter and are not modified after the closeout checksum is recorded.
