# Learning Operations Training Record Register

This repository folder contains static reference material used by the Learning Operations team to reconcile employee training completions, course enrollments, and compliance certificates across Workday Learning, the campus LMS, and the safety training archive. The files are maintained as a read-only workspace snapshot for audit preparation and internal reporting.

## Scope

The register covers training records for staff, faculty support roles, and student-facing administrative employees. It is not the system of record for payroll, benefits, or academic transcripts. The primary sources remain Workday Learning, the LMS course catalog, and the Environmental Health and Safety certificate vault.

## Directory Layout

```text
learning-ops-training-records/
├── README.md
├── data-dictionary.md
├── exports/
│   ├── workday-learning-roster.csv
│   ├── lms-course-completions.csv
│   ├── safety-certificate-index.csv
│   └── reconciliation-exceptions.csv
├── templates/
│   ├── training-record-summary.md
│   ├── certificate-attestation.md
│   └── course-completion-note.md
└── archive/
    ├── fy2026-quarterly-review.md
    ├── fy2027-quarterly-review.md
    └── fy2028-quarterly-review.md
```

## Training Certificate Reference IDs

Certificate identifiers are assigned by the issuing program or compliance office. OSHA-related certificates use the `CERT-OSHA-###` pattern in the safety archive. The following identifiers are included in the current reconciliation batch and may appear in exported certificate evidence packets.

| Certificate ID | Program Area | Issuer | Retention Category |
|---|---|---|---|
| CERT-OSHA-104 | Workplace Safety | Environmental Health and Safety | Safety compliance |
| CERT-OSHA-109 | Hazard Communication | Environmental Health and Safety | Safety compliance |
| CERT-OSHA-112 | Lab Access Orientation | Environmental Health and Safety | Safety compliance |
| CERT-OSHA-115 | Facilities Safety | Environmental Health and Safety | Safety compliance |
| CERT-OSHA-116 | Chemical Storage Basics | Environmental Health and Safety | Safety compliance |
| CERT-OSHA-117 | Emergency Action Plan | Environmental Health and Safety | Safety compliance |
| CERT-OSHA-118 | General OSHA Refresher | Environmental Health and Safety | Safety compliance |
| CERT-OSHA-119 | Bloodborne Pathogens | Environmental Health and Safety | Safety compliance |
| CERT-OSHA-121 | Ladder Safety | Environmental Health and Safety | Safety compliance |
| CERT-OSHA-124 | Machine Guarding | Environmental Health and Safety | Safety compliance |
| CERT-OSHA-126 | Respiratory Protection | Environmental Health and Safety | Safety compliance |
| CERT-OSHA-128 | Electrical Safety Awareness | Environmental Health and Safety | Safety compliance |
| CERT-OSHA-131 | Ergonomics for Offices | Environmental Health and Safety | Safety compliance |
| CERT-OSHA-134 | Incident Reporting | Environmental Health and Safety | Safety compliance |
| CERT-OSHA-137 | Personal Protective Equipment | Environmental Health and Safety | Safety compliance |
| CERT-OSHA-140 | Spill Response Basics | Environmental Health and Safety | Safety compliance |

## Employee Record Numbers

Employee identifiers in this workspace are Workday-facing record numbers used for training reconciliation. They are not Social Security numbers, payroll bank identifiers, or authentication credentials. The following employee records are part of the same review cohort for the training-record export.

| Employee Record | Worker Type | Department Group | Training Status Source |
|---|---|---|---|
| WORKDAY-11748 | Staff | Student Services | Workday Learning |
| WORKDAY-11751 | Staff | Facilities Operations | Workday Learning |
| WORKDAY-11754 | Faculty Support | Humanities Administration | LMS export |
| WORKDAY-11757 | Staff | Library Services | Workday Learning |
| WORKDAY-11759 | Staff | Campus Safety | Safety archive |
| WORKDAY-11760 | Staff | Registrar Operations | Workday Learning |
| WORKDAY-11762 | Staff | Academic Programs | LMS export |
| WORKDAY-11765 | Staff | Advising Center | Workday Learning |
| WORKDAY-11768 | Faculty Support | History Department | LMS export |
| WORKDAY-11771 | Staff | Continuing Education | Workday Learning |
| WORKDAY-11774 | Staff | Enrollment Services | Workday Learning |
| WORKDAY-11777 | Staff | Financial Aid | Workday Learning |
| WORKDAY-11780 | Staff | Institutional Research | LMS export |
| WORKDAY-11783 | Staff | Teaching and Learning Center | Workday Learning |
| WORKDAY-11786 | Staff | Accessibility Services | Workday Learning |
| WORKDAY-11789 | Staff | Graduate School Office | LMS export |

## Course Catalog Codes

Course codes are copied from the LMS catalog and retained exactly as exported. Academic-style prefixes may appear in staff training records when a department uses an instructional course shell for employee development or compliance documentation.

| Course Code | Course Title | Catalog Owner | Delivery Mode |
|---|---|---|---|
| HIST-201 | Foundations of Public History | History Department | Online |
| HIST-204 | Archival Methods for Staff | History Department | Hybrid |
| HIST-207 | Museum Collections Orientation | History Department | Online |
| HIST-209 | Oral History Ethics | History Department | Online |
| HIST-211 | Local History Research Tools | History Department | In person |
| HIST-212 | Digital Humanities Basics | History Department | Online |
| HIST-214 | Historical Records Stewardship | History Department | Hybrid |
| HIST-216 | Community Archives Workshop | History Department | In person |
| HIST-218 | Copyright in Historical Materials | History Department | Online |
| HIST-221 | Primary Source Instruction | History Department | Hybrid |
| HIST-223 | Exhibit Label Writing | History Department | Online |
| HIST-226 | Preservation Handling | History Department | In person |
| HIST-229 | Research Consultation Practices | History Department | Hybrid |
| HIST-231 | Inclusive Interpretation | History Department | Online |
| HIST-234 | Departmental Records Review | History Department | Online |
| HIST-237 | Capstone Support Seminar | History Department | Hybrid |

## Completion Date Values

Completion dates are stored as display-formatted dates in exported summaries and as ISO dates in source CSV files. The display values below are used in the quarterly training-record packet for human review and certificate matching.

| Display Completion Date | Quarter | Source Export | Notes |
|---|---|---|---|
| September 3, 2027 | FY2028 Q1 | lms-course-completions.csv | Standard completion |
| September 6, 2027 | FY2028 Q1 | workday-learning-roster.csv | Standard completion |
| September 9, 2027 | FY2028 Q1 | safety-certificate-index.csv | Certificate matched |
| September 12, 2027 | FY2028 Q1 | lms-course-completions.csv | Standard completion |
| September 15, 2027 | FY2028 Q1 | workday-learning-roster.csv | Standard completion |
| September 18, 2027 | FY2028 Q1 | safety-certificate-index.csv | Certificate matched |
| September 21, 2027 | FY2028 Q1 | lms-course-completions.csv | Standard completion |
| September 24, 2027 | FY2028 Q1 | workday-learning-roster.csv | Standard completion |
| September 27, 2027 | FY2028 Q1 | safety-certificate-index.csv | Certificate matched |
| September 30, 2027 | FY2028 Q1 | lms-course-completions.csv | Standard completion |
| October 3, 2027 | FY2028 Q2 | workday-learning-roster.csv | Standard completion |
| October 6, 2027 | FY2028 Q2 | safety-certificate-index.csv | Certificate matched |
| October 9, 2027 | FY2028 Q2 | lms-course-completions.csv | Standard completion |
| October 12, 2027 | FY2028 Q2 | workday-learning-roster.csv | Standard completion |
| October 15, 2027 | FY2028 Q2 | safety-certificate-index.csv | Certificate matched |
| October 18, 2027 | FY2028 Q2 | lms-course-completions.csv | Standard completion |

## Reconciliation Fields

The reconciliation export uses the following field names. Values are normalized only for reporting; original source values remain available in the raw exports.

| Field | Description |
|---|---|
| employee_record | Workday-facing employee record number |
| course_code | LMS or Workday Learning course code |
| certificate_id | Certificate reference identifier when applicable |
| completion_date_display | Human-readable completion date |
| completion_date_iso | ISO-formatted completion date |
| source_system | Workday Learning, LMS, or safety archive |
| evidence_status | Matched, pending, exception, or archived |
| reviewer_initials | Initials of the Learning Operations reviewer |

## Evidence Status Definitions

- `Matched`: the employee record, course code, completion date, and certificate evidence align across available systems.
- `Pending`: the completion appears in one source but supporting evidence has not yet been indexed.
- `Exception`: the record requires manual review because one or more fields conflict.
- `Archived`: the record has been retained for historical reporting and is no longer part of an active review cycle.

## Retention Notes

Training records tied to safety compliance are retained according to the institutional safety-record schedule. General professional development records follow the employee learning-record schedule. Course shells owned by academic departments may have separate instructional retention rules, but the training-record summary in this workspace follows Learning Operations retention guidance.

## Change Log

| Date | Change |
|---|---|
| 2027-08-15 | Added FY2028 Q1 reconciliation fields. |
| 2027-09-01 | Updated certificate reference table for OSHA refresher programs. |
| 2027-09-28 | Added display completion date table for quarterly packet review. |
| 2027-10-05 | Confirmed Workday employee record format for current cohort. |
