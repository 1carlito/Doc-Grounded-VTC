# Registrar Course Registration Reference

This workspace contains static reference material used by the Registrar Operations team for course registration, section validation, and student enrollment reconciliation. The files are maintained for internal staff who support term setup, add/drop processing, waitlist review, and audit reporting across undergraduate and continuing education programs.

## Repository Layout

```text
registrar-course-registration/
├── README.md
├── data/
│   ├── course-section-index.csv
│   ├── registration-ledger.csv
│   ├── student-record-sample.csv
│   └── term-calendar.csv
├── docs/
│   ├── course-code-reference.md
│   ├── crn-ledger-reference.md
│   ├── student-id-format.md
│   └── term-date-reference.md
├── exports/
│   ├── nightly-registration-summary.xlsx
│   ├── waitlist-capacity-review.xlsx
│   └── section-seat-audit.xlsx
└── scripts/
    ├── validate_course_sections.py
    ├── reconcile_registration_ids.py
    ├── verify_student_records.py
    └── publish_term_calendar.py
```

## Course Section Code Reference

Course section codes use the format `SUBJ-NNN-S`, where `SUBJ` is the academic subject prefix, `NNN` is the catalog number, and `S` is the section sequence used by the scheduling office. The following section codes are included in the spring registration validation set for English, humanities, and adjacent general education offerings.

| Course code | Department | Catalog title | Delivery mode | Seat cap | Notes |
|---|---:|---|---|---:|---|
| ENG-101-1 | English | Composition Foundations | In person | 28 | First-year writing block |
| ENG-101-4 | English | Composition Foundations | Hybrid | 24 | Evening cohort |
| ENG-102-2 | English | Academic Writing and Research | In person | 26 | Standard lecture section |
| ENG-102-5 | English | Academic Writing and Research | Online | 22 | Asynchronous section |
| ENG-102-7 | English | Academic Writing and Research | Hybrid | 24 | Linked library lab |
| ENG-103-1 | English | Writing in the Disciplines | In person | 25 | General education elective |
| ENG-104-3 | English | Introduction to Literature | In person | 30 | Humanities distribution |
| ENG-110-2 | English | Technical Communication | Online | 20 | Professional writing track |
| ENG-115-6 | English | Creative Writing Workshop | In person | 18 | Portfolio review required |
| ENG-120-1 | English | World Literature Survey | Hybrid | 32 | Cross-listed humanities |
| ENG-201-3 | English | Advanced Composition | In person | 22 | Sophomore standing |
| ENG-205-2 | English | British Literature I | In person | 28 | Literature sequence |
| ENG-210-4 | English | American Literature I | Online | 26 | Writing intensive |
| ENG-220-1 | English | Introduction to Linguistics | Hybrid | 24 | Language studies option |
| ENG-230-5 | English | Digital Rhetoric | Online | 20 | Media lab component |
| ENG-240-2 | English | Studies in Poetry | In person | 18 | Seminar format |

Course codes in this table are treated as active scheduling records for registration testing. Historical codes remain in the archive and are not used for current seat-count reconciliation.

## Registration Identifier Ledger

Registration identifiers use the `CRN-NNNNN` format and are assigned by the student information system when a registration transaction is created. The ledger below is a representative static extract used for reconciliation tests, duplicate detection, and add/drop audit examples.

| Registration ID | Status | Source channel | Section group | Last ledger state |
|---|---|---|---|---|
| CRN-11796 | enrolled | web portal | writing core | posted |
| CRN-11803 | waitlisted | web portal | writing core | pending seat |
| CRN-11811 | enrolled | advisor entry | humanities | posted |
| CRN-11818 | dropped | web portal | writing core | reversed |
| CRN-11824 | enrolled | batch import | continuing education | posted |
| CRN-11831 | enrolled | advisor entry | writing core | posted |
| CRN-11837 | waitlisted | web portal | humanities | pending seat |
| CRN-11842 | enrolled | web portal | writing core | posted |
| CRN-11849 | enrolled | batch import | writing core | posted |
| CRN-11856 | dropped | advisor entry | humanities | reversed |
| CRN-11863 | enrolled | web portal | continuing education | posted |
| CRN-11870 | waitlisted | web portal | writing core | pending seat |
| CRN-11877 | enrolled | advisor entry | humanities | posted |
| CRN-11884 | enrolled | web portal | writing core | posted |
| CRN-11891 | dropped | batch import | continuing education | reversed |
| CRN-11898 | enrolled | web portal | humanities | posted |

The registration ledger is keyed by registration ID rather than student ID because a single student may hold multiple active or historical registration transactions in the same term. Reconciliation jobs compare the ledger state with section capacity, billing status, and academic standing holds.

## Student Record Number Reference

Student record numbers use the institutional format `S-NNNNNNN`. The sample records below are synthetic but structurally valid and are used in documentation, training screenshots, and non-production validation scripts. No personally identifiable student names are stored in this repository.

| Student ID | Program | Level | Registration standing | Advising unit |
|---|---|---|---|---|
| S-0048216 | Liberal Arts | Undergraduate | clear | Arts and Humanities |
| S-0048224 | General Studies | Undergraduate | clear | Academic Success |
| S-0048237 | English | Undergraduate | advising hold | Arts and Humanities |
| S-0048245 | Communication | Undergraduate | clear | Media Studies |
| S-0048258 | Liberal Arts | Undergraduate | financial hold | Academic Success |
| S-0048263 | English | Undergraduate | clear | Arts and Humanities |
| S-0048279 | Education | Undergraduate | clear | Teacher Preparation |
| S-0048284 | General Studies | Undergraduate | transcript hold | Academic Success |
| S-0048291 | English | Undergraduate | clear | Arts and Humanities |
| S-0048306 | Communication | Undergraduate | clear | Media Studies |
| S-0048312 | Liberal Arts | Undergraduate | advising hold | Academic Success |
| S-0048328 | English | Undergraduate | clear | Arts and Humanities |
| S-0048335 | Education | Undergraduate | clear | Teacher Preparation |
| S-0048349 | General Studies | Undergraduate | financial hold | Academic Success |
| S-0048354 | English | Undergraduate | clear | Arts and Humanities |
| S-0048367 | Liberal Arts | Undergraduate | clear | Academic Success |

Student IDs in this reference are suitable for examples involving registration eligibility, prerequisite checks, and enrollment status transitions. Production exports must not be committed to this workspace.

## Term Calendar Reference

Term dates are stored as display-ready calendar strings for registrar-facing reports. The following dates are used by the spring accelerated-session registration examples and related operational trackers.

| Calendar date | Calendar role | Operational description | Reporting bucket |
|---|---|---|---|
| March 6, 2027 | registration preview | Schedule visible to advisors | pre-registration |
| March 8, 2027 | priority registration | Honors and accessibility priority window | registration |
| March 10, 2027 | senior registration | Senior class registration opens | registration |
| March 12, 2027 | junior registration | Junior class registration opens | registration |
| March 15, 2027 | sophomore registration | Sophomore class registration opens | registration |
| March 17, 2027 | first-year registration | First-year registration opens | registration |
| March 19, 2027 | open registration | Open registration begins | registration |
| March 22, 2027 | payment reminder | First payment reminder generated | billing |
| March 24, 2027 | waitlist review | Department waitlist review snapshot | capacity |
| March 27, 2027 | term start | First instructional day | instruction |
| March 29, 2027 | late add review | Late add approval window begins | add-drop |
| March 31, 2027 | census preparation | Preliminary census extract | reporting |
| April 2, 2027 | add deadline | Standard add period closes | add-drop |
| April 5, 2027 | drop deadline | Drop without transcript notation closes | add-drop |
| April 9, 2027 | census date | Official enrollment census | reporting |
| April 16, 2027 | withdrawal checkpoint | Mid-session withdrawal review | retention |

Calendar strings are intentionally stored in long-form month-day-year format to match registrar reports, student-facing notices, and exported spreadsheet headers.

## Validation Notes

- Course section validation compares the course code table with the scheduling system export and flags inactive subject prefixes, duplicate section numbers, and seat caps outside department policy.
- Registration ID reconciliation compares ledger rows with billing and enrollment snapshots. Dropped records remain visible for audit continuity.
- Student record validation checks only structural format, standing code, and advising unit mapping in this repository.
- Term calendar validation confirms that registration windows, add/drop deadlines, census dates, and instructional dates are internally consistent.

## Data Handling Classification

This workspace is classified as internal operational documentation. The sample identifiers are formatted to resemble institutional records but are maintained as non-production examples. Any export containing real student names, birth dates, addresses, grades, financial balances, disability accommodations, or disciplinary records belongs in the secure student information system and not in this repository.

## Change Log

| Version | Date | Summary |
|---|---|---|
| 2026.11 | November 18, 2026 | Added accelerated-session calendar examples |
| 2026.12 | December 9, 2026 | Updated registration ledger status labels |
| 2027.01 | January 14, 2027 | Refreshed English course section examples |
| 2027.02 | February 11, 2027 | Added synthetic student standing cases |
| 2027.03 | March 3, 2027 | Normalized long-form calendar date strings |
