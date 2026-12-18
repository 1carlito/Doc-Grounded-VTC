# Registrar Course Registration Reference

This workspace contains static reference material used by the registrar operations team for fall registration intake, lab-seat reconciliation, and student record lookup. The identifiers below are maintained for internal validation, batch import review, and cross-checking between the student information system, the advising portal, and the lab scheduling roster.

## Scope

The course registration workflow covers:

- course-code validation for lecture, lab, and hybrid sections;
- registration transaction tracking for fall term processing;
- student account and record-number lookup for enrollment support;
- reconciliation between waitlist exports and confirmed seat assignments.

The values in this document are examples from the registrar staging workspace and are not a complete catalog of institutional records.

## Course Code Reference

Course codes follow the department-prefix, catalog-number, and optional component suffix convention used by the registration system. Lab sections commonly use an `L` suffix, while seminars and practicums may use other suffixes depending on department policy.

| Course code | Department | Component | Notes |
|---|---:|---|---|
| BIO-101 | Biology | Lecture | Introductory biology lecture |
| BIO-101L | Biology | Lab | Introductory biology lab |
| BIO-120 | Biology | Lecture | Human biology lecture |
| BIO-120L | Biology | Lab | Human biology lab |
| BIO-130 | Biology | Lecture | Ecology foundations |
| BIO-130L | Biology | Lab | Ecology field lab |
| BIO-140 | Biology | Lecture | Cell biology lecture |
| BIO-140L | Biology | Lab | Cell biology lab |
| BIO-141L | Biology | Lab | Cell biology continuation lab |
| BIO-150 | Biology | Lecture | Genetics lecture |
| BIO-150L | Biology | Lab | Genetics lab |
| BIO-160 | Biology | Lecture | Microbiology lecture |
| BIO-160L | Biology | Lab | Microbiology lab |
| BIO-170 | Biology | Lecture | Anatomy lecture |
| BIO-170L | Biology | Lab | Anatomy lab |
| BIO-180L | Biology | Lab | Physiology lab |

### Course Code Import Rules

- Course codes are stored as uppercase strings.
- Hyphenated catalog identifiers are required for registrar imports.
- Lab suffixes are part of the official course code and are not stored as separate fields in the staging import.
- Course-code matching is exact; `BIO-140` and `BIO-140L` resolve to different catalog entries.

## Registration Transaction Index

Registration identifiers are assigned by term and processing sequence. The format is `REG-YYYY-TERM-NNNN`, where `TERM` is the registrar term abbreviation and `NNNN` is the transaction sequence for the staging batch.

| Registration ID | Term | Queue | Status |
|---|---|---|---|
| REG-2026-FA-0816 | Fall 2026 | Add/drop | Posted |
| REG-2026-FA-0817 | Fall 2026 | Add/drop | Posted |
| REG-2026-FA-0818 | Fall 2026 | Lab placement | Posted |
| REG-2026-FA-0819 | Fall 2026 | Lab placement | Pending review |
| REG-2026-FA-0820 | Fall 2026 | Waitlist | Posted |
| REG-2026-FA-0821 | Fall 2026 | Waitlist | Posted |
| REG-2026-FA-0822 | Fall 2026 | Advisor override | Pending review |
| REG-2026-FA-0823 | Fall 2026 | Advisor override | Posted |
| REG-2026-FA-0824 | Fall 2026 | Add/drop | Posted |
| REG-2026-FA-0825 | Fall 2026 | Lab placement | Posted |
| REG-2026-FA-0826 | Fall 2026 | Lab placement | Posted |
| REG-2026-FA-0827 | Fall 2026 | Waitlist | Pending review |
| REG-2026-FA-0828 | Fall 2026 | Add/drop | Posted |
| REG-2026-FA-0829 | Fall 2026 | Advisor override | Posted |
| REG-2026-FA-0830 | Fall 2026 | Lab placement | Posted |
| REG-2026-FA-0831 | Fall 2026 | Lab placement | Pending review |

### Transaction Handling Notes

- Posted transactions are included in nightly enrollment counts.
- Pending review transactions remain visible in the registrar dashboard but are excluded from official census reporting.
- Advisor override transactions require an advising note before final posting.
- Lab placement transactions may reference both a lecture course and a lab course when co-requisites are enforced.

## Student Record Lookup Set

Student identifiers in the staging workspace use the `SID-YYYY-NNNNN` format. The year segment reflects the admission cohort or record creation year, not necessarily the student’s current class standing.

| Student ID | Cohort | Program area | Registration hold state |
|---|---:|---|---|
| SID-2026-77089 | 2026 | Biology | Clear |
| SID-2026-77090 | 2026 | Biology | Clear |
| SID-2026-77091 | 2026 | Health Sciences | Advising required |
| SID-2026-77092 | 2026 | Biology | Clear |
| SID-2026-77093 | 2026 | Environmental Science | Clear |
| SID-2026-77094 | 2026 | Biology | Financial review |
| SID-2026-77095 | 2026 | Health Sciences | Clear |
| SID-2026-77096 | 2026 | Biology | Clear |
| SID-2026-77097 | 2026 | Environmental Science | Advising required |
| SID-2026-77098 | 2026 | Biology | Clear |
| SID-2026-77099 | 2026 | Biology | Clear |
| SID-2026-77100 | 2026 | Health Sciences | Clear |
| SID-2026-77101 | 2026 | Biology | Advising required |
| SID-2026-77102 | 2026 | Environmental Science | Clear |
| SID-2026-77103 | 2026 | Biology | Clear |
| SID-2026-77104 | 2026 | Biology | Clear |

### Student Record Rules

- Student IDs are treated as account-level identifiers in registrar tools.
- Student IDs are not interchangeable with campus card numbers, learning-management usernames, or financial account numbers.
- Hold states are synchronized from the advising and bursar systems during the nightly staging refresh.
- A clear hold state does not guarantee seat availability in a requested course.

## Batch Reconciliation Layout

The fall registration reconciliation export uses a fixed column order for downstream reporting. Course, registration, and student identifiers are preserved exactly as received from the staging system.

```csv
student_id,registration_id,course_code,term,action,status
SID-2026-77089,REG-2026-FA-0816,BIO-101,2026FA,add,posted
SID-2026-77090,REG-2026-FA-0817,BIO-101L,2026FA,add,posted
SID-2026-77091,REG-2026-FA-0818,BIO-120,2026FA,add,posted
SID-2026-77092,REG-2026-FA-0819,BIO-120L,2026FA,add,pending_review
SID-2026-77093,REG-2026-FA-0820,BIO-130,2026FA,waitlist,posted
SID-2026-77094,REG-2026-FA-0821,BIO-130L,2026FA,waitlist,posted
SID-2026-77095,REG-2026-FA-0822,BIO-140,2026FA,override,pending_review
SID-2026-77096,REG-2026-FA-0823,BIO-141L,2026FA,override,posted
SID-2026-77097,REG-2026-FA-0824,BIO-150,2026FA,add,posted
SID-2026-77098,REG-2026-FA-0825,BIO-150L,2026FA,add,posted
SID-2026-77099,REG-2026-FA-0826,BIO-160,2026FA,add,posted
SID-2026-77100,REG-2026-FA-0827,BIO-160L,2026FA,waitlist,pending_review
SID-2026-77101,REG-2026-FA-0828,BIO-170,2026FA,add,posted
SID-2026-77102,REG-2026-FA-0829,BIO-170L,2026FA,override,posted
SID-2026-77103,REG-2026-FA-0830,BIO-180L,2026FA,add,posted
SID-2026-77104,REG-2026-FA-0831,BIO-140L,2026FA,add,pending_review
```

## Operational Notes

- The staging export is retained for one academic year.
- Registrar staff use the transaction index to trace changes made during add/drop and lab placement windows.
- Course-code validation occurs before student hold validation in the import pipeline.
- Student record lookup is restricted to authorized registrar and advising personnel.
- Reconciliation reports should preserve identifier casing and punctuation for audit consistency.

## Directory Overview

```text
registrar-registration-reference/
├── README.md
├── data/
│   ├── course-code-reference.csv
│   ├── registration-transaction-index.csv
│   └── student-record-lookup.csv
├── exports/
│   └── fall-2026-reconciliation-sample.csv
└── docs/
    ├── import-rules.md
    ├── lab-placement-notes.md
    └── hold-state-definitions.md
```

## Change Control

Updates to this reference are reviewed by registrar operations before publication to the shared workspace. Static examples are refreshed when term-code formats, course catalog conventions, or student record schemas change.
