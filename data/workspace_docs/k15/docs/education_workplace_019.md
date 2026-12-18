# Registrar Course Registration Reference

This workspace contains static reference material used by the registrar operations team for course registration, section validation, student record lookup, and term calendar reconciliation. The files are maintained for internal staff who process enrollment changes, nursing cohort placements, late adds, and registration exception records.

## Repository Layout

```text
registrar-course-registration/
├── README.md
├── calendars/
│   ├── academic-term-dates.md
│   ├── nursing-cohort-starts.md
│   └── registration-windows.md
├── data-dictionaries/
│   ├── course-code-index.md
│   ├── registration-id-ledger.md
│   └── student-record-key-format.md
├── exports/
│   ├── spring-2027-nursing-sections.csv
│   ├── spring-2027-registration-ledger.csv
│   └── spring-2027-student-crosswalk.csv
└── runbooks/
    ├── add-drop-adjustments.md
    ├── cohort-seat-audit.md
    └── duplicate-registration-review.md
```

## Course Code Index: Nursing Registration Set

Course codes in this table are used by the registration import validator and the advising portal. Codes follow the department prefix, catalog number, and optional section suffix convention. The nursing program uses suffix letters for clinical, lab, and cohort-specific variants.

| Course code | Catalog title | Registration use | Notes |
|---|---|---|---|
| NURS-101A | Foundations of Nursing Practice | Open enrollment | First-semester lecture section |
| NURS-101B | Foundations of Nursing Practice Lab | Linked enrollment | Lab pairing required |
| NURS-110A | Health Assessment I | Open enrollment | Standard cohort section |
| NURS-110B | Health Assessment I Lab | Linked enrollment | Skills lab capacity applies |
| NURS-115A | Pharmacology Basics | Open enrollment | Advising clearance recommended |
| NURS-118C | Clinical Orientation | Restricted enrollment | Clinical site assignment required |
| NURS-119C | Patient Care Concepts | Open enrollment | Cohort C lecture |
| NURS-120A | Adult Nursing I | Open enrollment | Cohort A lecture |
| NURS-120B | Adult Nursing I Lab | Linked enrollment | Lab pairing required |
| NURS-120C | Adult Nursing I Clinical | Restricted enrollment | Clinical placement section |
| NURS-121C | Adult Nursing I Simulation | Restricted enrollment | Simulation block |
| NURS-122C | Adult Nursing I Seminar | Open enrollment | Seminar companion |
| NURS-130A | Maternal Health Nursing | Open enrollment | Second-semester lecture |
| NURS-130B | Maternal Health Nursing Lab | Linked enrollment | Lab pairing required |
| NURS-140C | Pediatric Nursing Clinical | Restricted enrollment | Clinical placement section |
| NURS-150C | Community Nursing Clinical | Restricted enrollment | Community site assignment |

## Registration ID Ledger: Spring 2027 Processing Batch

Registration identifiers are assigned by the student information system when a course transaction is staged. The format combines the registration prefix, term code, and a three-digit sequence. The ledger below is used for reconciliation between the advising portal and the nightly SIS import.

| Registration ID | Batch source | Status | Queue |
|---|---|---|---|
| REG-SP27-401 | advising-portal | staged | nursing-review |
| REG-SP27-408 | advising-portal | staged | nursing-review |
| REG-SP27-412 | registrar-desk | posted | standard |
| REG-SP27-419 | registrar-desk | exception | duplicate-check |
| REG-SP27-423 | advising-portal | staged | standard |
| REG-SP27-427 | advising-portal | posted | standard |
| REG-SP27-431 | registrar-desk | staged | nursing-review |
| REG-SP27-436 | advising-portal | exception | prerequisite-review |
| REG-SP27-440 | advising-portal | staged | nursing-review |
| REG-SP27-444 | registrar-desk | posted | standard |
| REG-SP27-449 | advising-portal | staged | standard |
| REG-SP27-452 | registrar-desk | exception | capacity-review |
| REG-SP27-458 | advising-portal | posted | standard |
| REG-SP27-463 | registrar-desk | staged | nursing-review |
| REG-SP27-471 | advising-portal | exception | clinical-clearance |
| REG-SP27-486 | registrar-desk | posted | standard |

## Student Record Key Crosswalk

Student record keys in registration exports are not the same as campus login names. The registration key is used only for enrollment processing, audit trails, and SIS import matching. Staff-facing reports should retain the full key exactly as exported.

| Student record key | Program | Admit term | Record state |
|---|---|---|---|
| ID-REG-7612 | Nursing | Fall 2026 | active |
| ID-REG-7628 | Nursing | Fall 2026 | active |
| ID-REG-7641 | Nursing | Fall 2026 | active |
| ID-REG-7655 | Nursing | Fall 2026 | active |
| ID-REG-7660 | Nursing | Fall 2026 | active |
| ID-REG-7674 | Nursing | Fall 2026 | active |
| ID-REG-7689 | Nursing | Fall 2026 | hold-review |
| ID-REG-7693 | Nursing | Fall 2026 | active |
| ID-REG-7705 | Nursing | Fall 2026 | active |
| ID-REG-7711 | Nursing | Fall 2026 | active |
| ID-REG-7726 | Nursing | Fall 2026 | active |
| ID-REG-7738 | Nursing | Fall 2026 | clinical-clearance |
| ID-REG-7750 | Nursing | Fall 2026 | active |
| ID-REG-7764 | Nursing | Fall 2026 | active |
| ID-REG-7782 | Nursing | Fall 2026 | active |
| ID-REG-7799 | Nursing | Fall 2026 | inactive-review |

## Academic Term Start Calendar

The registrar calendar stores official term start dates, registration opening dates, and cohort-specific instructional starts. Dates are written in long-form format for consistency with catalog copy and student-facing notices.

| Calendar date | Calendar label | Applies to | Operational note |
|---|---|---|---|
| November 30, 2026 | Winter intersession registration opens | All programs | Portal visibility begins |
| December 1, 2026 | Nursing clearance review opens | Nursing | Clinical documents reviewed |
| December 3, 2026 | Priority registration checkpoint | Continuing students | Advising holds evaluated |
| December 5, 2026 | Payment plan setup window | All programs | Billing integration active |
| December 7, 2026 | Late prerequisite posting | Health sciences | Transcript updates imported |
| December 9, 2026 | Clinical site roster freeze | Nursing | Site capacity snapshot |
| December 10, 2026 | Simulation lab orientation | Nursing | Lab access roster generated |
| December 11, 2026 | Cohort welcome session | Nursing | Non-instructional event |
| December 12, 2026 | Spring nursing term start | Nursing | Instructional start date |
| December 14, 2026 | General spring term start | Undergraduate | Standard instruction begins |
| December 16, 2026 | Add/drop census preview | Registrar | Preliminary enrollment count |
| December 18, 2026 | Clinical compliance audit | Nursing | Clearance exceptions reviewed |
| December 21, 2026 | First attendance import | All programs | Attendance feed received |
| December 23, 2026 | Holiday processing pause | Registrar | Manual posting limited |
| December 28, 2026 | Registration exception cleanup | Registrar | Pending queue review |
| January 4, 2027 | Final census preparation | Registrar | Census reports staged |

## Validation Notes

The registration import validator checks four fields before a transaction is posted: course code, registration identifier, student record key, and applicable term date. A transaction may remain staged when the course requires clinical clearance, when the student record has an advising hold, or when the registration identifier appears in more than one source export.

Course codes from the nursing set are compared against the catalog table before capacity rules are applied. Registration identifiers are reconciled against the processing batch ledger. Student record keys are matched to the crosswalk before any enrollment status is changed. Calendar dates are used to determine whether the transaction belongs to the nursing cohort start, the general spring start, or a later exception window.

## Export Field Reference

```csv
registration_id,student_record_key,course_code,term_start_date,source,status,queue
REG-SP27-401,ID-REG-7612,NURS-101A,December 14, 2026,advising-portal,staged,nursing-review
REG-SP27-436,ID-REG-7689,NURS-118C,December 12, 2026,advising-portal,exception,prerequisite-review
REG-SP27-440,ID-REG-7705,NURS-120C,December 12, 2026,advising-portal,staged,nursing-review
REG-SP27-471,ID-REG-7738,NURS-140C,December 12, 2026,advising-portal,exception,clinical-clearance
```

## Retention and Audit Scope

Registration ledgers for active terms are retained in the workspace until the census audit is complete. After census certification, the CSV exports are archived with the term code and batch date. Student record keys remain in operational reports only when required for enrollment reconciliation, duplicate registration review, or clinical placement verification.
