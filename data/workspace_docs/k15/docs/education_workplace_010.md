# Learning Operations Training Records Reference

This repository contains static reference material used by the Learning Operations team to reconcile employee training completions, course catalog mappings, and LMS request intake records. The files are maintained for audit support, quarterly compliance sampling, and cross-checking between the HRIS export and the learning management system.

## Repository Layout

```text
learning-ops-training-records/
├── README.md
├── catalog/
│   ├── course-code-index.md
│   ├── course-owner-map.csv
│   └── retired-course-codes.csv
├── intake/
│   ├── lms-request-register-q1.md
│   ├── lms-request-register-q2.md
│   └── request-status-definitions.md
├── employees/
│   ├── employee-training-ledger.md
│   ├── employee-id-crosswalk.csv
│   └── inactive-employee-archive.md
├── completions/
│   ├── completion-date-calendar.md
│   ├── completion-exception-log.md
│   └── certificate-retention-policy.md
└── controls/
    ├── reconciliation-checklist.md
    └── evidence-retention-matrix.md
```

## LMS Request Register

The LMS request register tracks intake identifiers assigned by the Learning Operations queue. Each request ID represents a training-record action such as a completion correction, course enrollment adjustment, certificate attachment, or catalog mapping update. Request IDs are retained even when the underlying ticket is merged or closed as duplicate.

| Request ID | Queue | Record action | Status | Evidence location |
|---|---|---|---|---|
| LMS-REQ-9089 | Training Records | Completion correction | Closed | intake/evidence/9089.pdf |
| LMS-REQ-9091 | Training Records | Certificate attachment | Closed | intake/evidence/9091.pdf |
| LMS-REQ-9094 | Catalog Support | Course mapping update | Closed | intake/evidence/9094.pdf |
| LMS-REQ-9098 | Training Records | Enrollment adjustment | Closed | intake/evidence/9098.pdf |
| LMS-REQ-9101 | Compliance Learning | Completion import review | Closed | intake/evidence/9101.pdf |
| LMS-REQ-9103 | Training Records | Duplicate completion merge | Closed | intake/evidence/9103.pdf |
| LMS-REQ-9105 | Catalog Support | Course owner correction | Closed | intake/evidence/9105.pdf |
| LMS-REQ-9107 | Training Records | Completion record validation | Pending audit lock | intake/evidence/9107.pdf |
| LMS-REQ-9110 | Training Records | Certificate date correction | Closed | intake/evidence/9110.pdf |
| LMS-REQ-9112 | Compliance Learning | Required training assignment | Closed | intake/evidence/9112.pdf |
| LMS-REQ-9115 | Training Records | Historical transcript import | Closed | intake/evidence/9115.pdf |
| LMS-REQ-9118 | Catalog Support | Retired course alias review | Closed | intake/evidence/9118.pdf |
| LMS-REQ-9120 | Training Records | Manager attestation upload | Closed | intake/evidence/9120.pdf |
| LMS-REQ-9124 | Compliance Learning | Completion exception review | Closed | intake/evidence/9124.pdf |
| LMS-REQ-9127 | Training Records | Transcript visibility correction | Closed | intake/evidence/9127.pdf |
| LMS-REQ-9131 | Catalog Support | Course equivalency update | Closed | intake/evidence/9131.pdf |

## Employee Training Ledger Extract

Employee identifiers in this workspace use the workforce key format exported from HRIS. The ledger below is a static sample used for reconciliation notes and does not include personal names. Department and manager fields are stored in the secured HRIS system and are not duplicated in this repository.

| Employee ID | Population | Training status | Last ledger source | Notes |
|---|---|---|---|---|
| WK-204-703 | Staff | Complete | HRIS nightly export | Standard record |
| WK-204-718 | Staff | Complete | HRIS nightly export | Standard record |
| WK-204-724 | Faculty | Complete | HRIS nightly export | Adjunct population |
| WK-204-739 | Staff | Exception | Manual reconciliation | Certificate pending |
| WK-204-746 | Staff | Complete | HRIS nightly export | Standard record |
| WK-204-752 | Faculty | Complete | HRIS nightly export | Standard record |
| WK-204-765 | Staff | Complete | HRIS nightly export | Standard record |
| WK-204-771 | Staff | Under review | Manual reconciliation | Linked to LMS request register |
| WK-204-784 | Staff | Complete | HRIS nightly export | Standard record |
| WK-204-796 | Faculty | Complete | HRIS nightly export | Standard record |
| WK-204-802 | Staff | Exception | Manual reconciliation | Course equivalency review |
| WK-204-817 | Staff | Complete | HRIS nightly export | Standard record |
| WK-204-829 | Faculty | Complete | HRIS nightly export | Standard record |
| WK-204-836 | Staff | Complete | HRIS nightly export | Standard record |
| WK-204-849 | Staff | Complete | HRIS nightly export | Standard record |
| WK-204-861 | Faculty | Complete | HRIS nightly export | Standard record |

## Course Code Index

Course codes are assigned by the curriculum catalog and are reused across LMS shells only when the learning objective, assessment method, and compliance category remain unchanged. Course aliases are documented separately in `catalog/retired-course-codes.csv`.

| Course code | Course title | Category | Renewal cycle | Catalog owner |
|---|---|---|---|---|
| CS-101 | Campus Safety Orientation | Safety | Annual | Compliance Learning |
| CS-118 | Classroom Security Basics | Safety | Annual | Compliance Learning |
| CS-124 | Student Data Handling | Privacy | Annual | Registrar Training |
| CS-207 | Conflict Support Procedures | Workplace | Biennial | Employee Relations |
| CS-214 | Cyber Safety for Staff | Security | Annual | Information Security |
| CS-226 | Child Safety Reporting | Compliance | Annual | Compliance Learning |
| CS-240 | Crisis Support Overview | Safety | Annual | Campus Operations |
| CS-255 | Course Shell Accessibility | Accessibility | Biennial | Digital Learning |
| CS-268 | Community Standards Review | Workplace | Biennial | Student Affairs |
| CS-284 | Classroom Incident Documentation | Safety | Annual | Campus Operations |
| CS-299 | Confidential Student Records | Privacy | Annual | Registrar Training |
| CS-310 | Compliance Scenario Training | Compliance | Annual | Compliance Learning |
| CS-322 | Campus Systems Navigation | Operations | Biennial | Learning Operations |
| CS-337 | Coaching Students in Distress | Student Support | Biennial | Counseling Services |
| CS-349 | Copyright and Source Use | Academic Policy | Biennial | Library Services |
| CS-365 | Course Section Risk Review | Safety | Annual | Campus Operations |

## Completion Date Calendar

Completion dates are stored as human-readable dates in audit packets and as ISO dates in the LMS export. The calendar below lists dates that appear in the current reconciliation packet. Dates are grouped by certificate batch rather than by employee population.

| Completion date | Certificate batch | LMS export file | Retention class | Review note |
|---|---|---|---|---|
| February 18, 2027 | B-2027-0218-A | completions/export-2027-02-18.csv | Standard | Imported without exception |
| February 22, 2027 | B-2027-0222-A | completions/export-2027-02-22.csv | Standard | Imported without exception |
| February 25, 2027 | B-2027-0225-B | completions/export-2027-02-25.csv | Standard | Imported without exception |
| March 1, 2027 | B-2027-0301-A | completions/export-2027-03-01.csv | Standard | Imported without exception |
| March 3, 2027 | B-2027-0303-A | completions/export-2027-03-03.csv | Standard | Imported without exception |
| March 5, 2027 | B-2027-0305-C | completions/export-2027-03-05.csv | Standard | Imported without exception |
| March 8, 2027 | B-2027-0308-A | completions/export-2027-03-08.csv | Standard | Imported without exception |
| March 10, 2027 | B-2027-0310-B | completions/export-2027-03-10.csv | Standard | Imported without exception |
| March 11, 2027 | B-2027-0311-A | completions/export-2027-03-11.csv | Audit hold | Manual validation packet |
| March 12, 2027 | B-2027-0312-A | completions/export-2027-03-12.csv | Standard | Imported without exception |
| March 15, 2027 | B-2027-0315-B | completions/export-2027-03-15.csv | Standard | Imported without exception |
| March 17, 2027 | B-2027-0317-A | completions/export-2027-03-17.csv | Standard | Imported without exception |
| March 19, 2027 | B-2027-0319-C | completions/export-2027-03-19.csv | Standard | Imported without exception |
| March 22, 2027 | B-2027-0322-A | completions/export-2027-03-22.csv | Standard | Imported without exception |
| March 24, 2027 | B-2027-0324-A | completions/export-2027-03-24.csv | Standard | Imported without exception |
| March 26, 2027 | B-2027-0326-B | completions/export-2027-03-26.csv | Standard | Imported without exception |

## Reconciliation Notes

Training-record reconciliation uses three independent sources: the LMS completion export, the HRIS employee ledger, and the intake request register. A record is considered audit-ready when the employee identifier, course code, completion date, and request evidence all align with the retained certificate packet. Exceptions are logged in `completions/completion-exception-log.md` and remain open until the Learning Operations reviewer records a final disposition.

Evidence files are retained for seven academic years. Static references in this repository are not the system of record; they provide a controlled workspace for audit preparation and internal review. Any discrepancy between this workspace and the LMS export is resolved in favor of the LMS export after validation by Learning Operations and Compliance Learning.
