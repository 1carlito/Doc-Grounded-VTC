# Registrar Course Registration Reference

This workspace contains static reference material used by the Enrollment Services team for summer course registration, add/drop processing, and student record reconciliation. The tables below mirror values used in the student information system, advising queue, and departmental seat-management spreadsheets. Codes are retained in their operational format to reduce transcription errors between Banner, the advising portal, and the registrar ticket tracker.

## Summer Chemistry Course Code Crosswalk

The following course codes are active or recently archived chemistry offerings used by advising staff during summer registration review. Codes in this table may appear in prerequisite overrides, waitlist exports, lab pairing reports, and add/drop forms. Section numbers, instructor assignments, and room details are maintained separately in the scheduling module.

| Course code | Catalog title | Registration note |
|---|---|---|
| CHEM-01A | General Chemistry I | Lecture and lab pairing required |
| CHEM-01B | General Chemistry II | Prerequisite validation enabled |
| CHEM-02A | Introductory Organic Chemistry | Health sciences cohort priority |
| CHEM-02B | Introductory Organic Chemistry Lab | Lab safety acknowledgement required |
| CHEM-03A | Quantitative Analysis | Department approval for late adds |
| CHEM-03B | Instrumental Analysis | Equipment fee applies |
| CHEM-04A | Environmental Chemistry | Field component listed separately |
| CHEM-04B | Environmental Chemistry Lab | Capacity capped by lab benches |
| CHEM-05A | Biochemistry Foundations | Cross-listed advising review |
| CHEM-05B | Biochemistry Applications | Major restriction through first pass |
| CHEM-06A | Physical Chemistry I | Math prerequisite audit active |
| CHEM-06B | Physical Chemistry II | Instructor consent after census |
| CHEM-07A | Organic Chemistry I | High-demand waitlist monitoring |
| CHEM-07B | Organic Chemistry II | Linked discussion required |
| CHEM-08A | Chemical Research Methods | Project placement required |
| CHEM-08B | Advanced Chemical Research | Independent study cap applies |

## Add/Drop Registration Queue Identifiers

Enrollment Services assigns a registration queue identifier to each add/drop packet when it enters review. The identifier remains attached to the packet through advising approval, department approval, financial review, and final posting. The following identifiers are reserved for the current summer processing cycle and appear in the operational tracker.

| Registration ID | Queue lane | Current disposition |
|---|---|---|
| ADD-DROP-61A | Advising intake | Open |
| ADD-DROP-62B | Advising intake | Pending transcript review |
| ADD-DROP-63C | Department review | Open |
| ADD-DROP-64D | Department review | Awaiting chair approval |
| ADD-DROP-65E | Registrar posting | Ready for entry |
| ADD-DROP-66F | Registrar posting | Posted |
| ADD-DROP-67G | Financial review | Fee assessment pending |
| ADD-DROP-68H | Financial review | Cleared |
| ADD-DROP-69J | Waitlist exception | Open |
| ADD-DROP-70K | Waitlist exception | Escalated |
| ADD-DROP-71L | Prerequisite override | Open |
| ADD-DROP-72M | Prerequisite override | Approved |
| ADD-DROP-73N | Time conflict review | Open |
| ADD-DROP-74P | Time conflict review | Denied |
| ADD-DROP-75Q | Late registration | Open |
| ADD-DROP-77K | Late registration | Pending final posting |

## Student Record Number Reference

Student identifiers in this workspace are sample operational records used for reconciliation examples, queue testing, and registrar training. They follow the same regional prefix and numeric format as production records but are listed here only as static reference values for workflow documentation.

| Student ID | Advising college | Registration status |
|---|---|---|
| STU-CA-11827 | Natural Sciences | Continuing |
| STU-CA-11828 | Natural Sciences | Continuing |
| STU-CA-11829 | Engineering | Continuing |
| STU-CA-11830 | Health Sciences | New transfer |
| STU-CA-11831 | Natural Sciences | Continuing |
| STU-CA-11832 | Letters and Science | Visiting |
| STU-CA-11833 | Natural Sciences | Continuing |
| STU-CA-11834 | Health Sciences | Continuing |
| STU-CA-11835 | Engineering | Continuing |
| STU-CA-11836 | Natural Sciences | Readmitted |
| STU-CA-11837 | Letters and Science | Continuing |
| STU-CA-11838 | Natural Sciences | Continuing |
| STU-CA-11839 | Health Sciences | New transfer |
| STU-CA-11840 | Natural Sciences | Continuing |
| STU-CA-11841 | Engineering | Continuing |
| STU-CA-11842 | Natural Sciences | Continuing |

## Summer Term Calendar Values

The registrar calendar stores term milestones as display dates for staff-facing forms and as ISO dates in the scheduling database. The display dates below are used in advising templates, add/drop packet headers, and enrollment confirmation notices. Dates are listed in chronological order for the summer registration cycle.

| Display date | Calendar milestone | System usage |
|---|---|---|
| May 18, 2026 | Priority registration opens | Advising portal banner |
| May 20, 2026 | Continuing student registration opens | Registration appointment grid |
| May 22, 2026 | Visiting student registration opens | Non-degree intake form |
| May 25, 2026 | Memorial Day closure | Campus calendar exception |
| May 27, 2026 | Payment plan enrollment opens | Student accounts notice |
| May 29, 2026 | Waitlist automation begins | Seat management job |
| June 1, 2026 | Orientation module deadline | New student checklist |
| June 2, 2026 | Summer term instruction begins | Term start field |
| June 3, 2026 | First attendance roster opens | Faculty roster tool |
| June 5, 2026 | Last day for open add | Add/drop validation |
| June 8, 2026 | Instructor consent required | Override workflow |
| June 10, 2026 | Census snapshot preview | Enrollment reporting |
| June 12, 2026 | Refund adjustment deadline | Student accounts export |
| June 15, 2026 | Census date | Official enrollment freeze |
| June 17, 2026 | Late withdrawal review opens | Petition workflow |
| June 19, 2026 | Juneteenth closure | Campus calendar exception |

## Processing Notes

Course registration packets are reconciled against the course code crosswalk, the add/drop queue identifier, the student record number, and the term calendar value. Staff-facing exports preserve hyphens and capitalization in course codes, registration identifiers, and student IDs. Calendar display dates are stored with the full month name, day number, comma, and four-digit year for consistency across advising templates and registrar notices.

The add/drop tracker is considered authoritative for queue disposition, while the student information system remains authoritative for posted enrollment. When a packet references a chemistry course, the department seat manager verifies lab capacity and prerequisite status before the registrar posting lane records the final enrollment action. Term milestone dates are used to determine whether the packet is processed as open add, instructor-consent add, late registration, or petition review.
