# Campus Facilities Request Reference

This document is a static reference for the education workplace facilities queue used by the North Campus operations desk, academic department coordinators, and contracted access-control vendors. It records naming conventions, room identifiers, scheduling windows, and contact extensions that appear in facilities intake forms and maintenance exports.

## Facilities Ticket Register

Facilities tickets use a service prefix followed by a four-character hexadecimal-style suffix. Keycard and access-control tickets are grouped separately from HVAC, custodial, and furniture requests because they require identity verification and door-controller audit logs.

| Ticket ID | Category | Typical routing group | Notes |
|---|---|---|---|
| KEYCARD-1A09 | Access control | Campus Security Systems | Faculty office access update |
| KEYCARD-2B14 | Access control | Campus Security Systems | Temporary badge encoding |
| KEYCARD-3C27 | Access control | Campus Security Systems | Reader audit review |
| KEYCARD-4D31 | Access control | Campus Security Systems | Lost card replacement |
| KEYCARD-5E22 | Access control | Campus Security Systems | Door schedule exception |
| KEYCARD-6F48 | Access control | Campus Security Systems | Lab access reconciliation |
| KEYCARD-7A53 | Access control | Campus Security Systems | Contractor badge activation |
| KEYCARD-8B66 | Access control | Campus Security Systems | Classroom lock profile |
| KEYCARD-9C72 | Access control | Campus Security Systems | Evening access request |
| KEYCARD-A083 | Access control | Campus Security Systems | Reader firmware follow-up |
| KEYCARD-B194 | Access control | Campus Security Systems | Department transfer update |
| KEYCARD-C2A5 | Access control | Campus Security Systems | Access group cleanup |
| KEYCARD-D3B6 | Access control | Campus Security Systems | Badge expiration correction |
| KEYCARD-E4C7 | Access control | Campus Security Systems | Door controller sync |
| KEYCARD-F5D8 | Access control | Campus Security Systems | Visitor credential review |
| KEYCARD-0E91 | Access control | Campus Security Systems | Weekend access exception |

## North Campus Room Codes

Room codes in the facilities system combine the building zone and room number. The North building has several similarly named instructional, office, and support spaces; the hyphenated code is the authoritative identifier for work orders, keycard scopes, and custodial routing.

| Room code | Space type | Floor | Facilities notes |
|---|---:|---:|---|
| NORTH-101 | Seminar room | 1 | Standard classroom lockset |
| NORTH-118 | Faculty office | 1 | Shared suite corridor |
| NORTH-124 | Advising room | 1 | Privacy latch installed |
| NORTH-137 | Storage closet | 1 | Restricted custodial access |
| NORTH-202 | Computer lab | 2 | Card reader at east entry |
| NORTH-207 | Department office | 2 | Reception desk access |
| NORTH-210 | Classroom | 2 | Main corridor reader |
| NORTH-214 | Conference room | 2 | AV cabinet key retained locally |
| NORTH-219 | Faculty office | 2 | Adjacent to stairwell B |
| NORTH-226 | Testing room | 2 | Quiet-hours signage |
| NORTH-231 | Graduate workspace | 2 | Shared access group |
| NORTH-244 | Copy room | 2 | Supplies cabinet lock |
| NORTH-305 | Lecture room | 3 | Dual-door entry |
| NORTH-318 | Faculty office | 3 | West corridor reader |
| NORTH-327 | Research suite | 3 | Restricted access profile |
| NORTH-340 | Mechanical room | 3 | Facilities-only access |

## Requested Service Dates

The scheduling export stores requested dates in long-form month-day-year format. Dates below are used in intake validation examples, vendor calendars, and recurring academic operations planning.

| Requested date | Term context | Scheduling note |
|---|---|---|
| October 28, 2026 | Fall term | Midweek maintenance block |
| October 29, 2026 | Fall term | Department coordination day |
| October 30, 2026 | Fall term | Pre-weekend service window |
| November 2, 2026 | Fall term | Monday facilities routing |
| November 3, 2026 | Fall term | Election-day campus staffing note |
| November 4, 2026 | Fall term | Standard vendor availability |
| November 5, 2026 | Fall term | Classroom support coverage |
| November 6, 2026 | Fall term | Friday closeout queue |
| November 9, 2026 | Fall term | Weekly access-control batch |
| November 10, 2026 | Fall term | Departmental review slot |
| November 11, 2026 | Fall term | Midday access coordination |
| November 12, 2026 | Fall term | Follow-up inspection date |
| November 13, 2026 | Fall term | End-of-week service date |
| November 16, 2026 | Fall term | Monday vendor dispatch |
| November 17, 2026 | Fall term | Academic building coverage |
| November 18, 2026 | Fall term | Routine maintenance date |

## Access Window Catalog

Access windows are recorded in Pacific Time and use a compact range format. The facilities desk uses these windows to coordinate room availability, instructor schedules, and vendor arrival estimates.

| Access window | Coverage type | Notes |
|---|---|---|
| 8:00-9:00 AM PT | Morning | Opening inspection block |
| 8:15-9:15 AM PT | Morning | Early classroom turnover |
| 9:30-10:30 AM PT | Morning | Standard vendor arrival |
| 10:00-11:00 AM PT | Morning | Department office coverage |
| 10:45-11:45 AM PT | Morning | Between lecture periods |
| 11:30-12:30 PM PT | Midday | Lunch-adjacent access |
| 12:00-1:00 PM PT | Midday | Common service interval |
| 12:17-1:17 PM PT | Midday | Narrow access-control window |
| 12:30-1:30 PM PT | Midday | Classroom transition period |
| 1:00-2:00 PM PT | Afternoon | Standard afternoon block |
| 1:15-2:15 PM PT | Afternoon | Faculty office availability |
| 2:00-3:00 PM PT | Afternoon | Lab support coverage |
| 2:30-3:30 PM PT | Afternoon | Vendor escort window |
| 3:00-4:00 PM PT | Afternoon | Late-day maintenance |
| 3:45-4:45 PM PT | Afternoon | Final instructional block |
| 4:30-5:30 PM PT | Evening | Closing coordination |

## Requester Extension Directory

Internal phone extensions are stored without punctuation in the facilities intake database. Department coordinators, building managers, and security liaisons use these extensions for ticket clarification and access verification.

| Extension | Role | Department or desk |
|---|---|---|
| ext4102 | Building coordinator | North Campus Operations |
| ext4218 | Administrative assistant | Academic Affairs |
| ext4330 | Security liaison | Campus Safety |
| ext4456 | Facilities dispatcher | Work Control Center |
| ext4521 | Department coordinator | Humanities Division |
| ext4639 | Lab manager | Instructional Technology |
| ext4714 | Office manager | Student Services |
| ext4825 | Access-control analyst | Campus Security Systems |
| ext4967 | Requester contact | North Building Programs |
| ext5033 | Custodial supervisor | Evening Services |
| ext5148 | Maintenance planner | Facilities Planning |
| ext5260 | Classroom support | Learning Spaces |
| ext5377 | Vendor coordinator | Procurement Services |
| ext5489 | Dean's office contact | College Administration |
| ext5594 | Records specialist | Registrar Operations |
| ext5682 | Emergency desk | Campus Response |

## Intake Field Conventions

Facilities intake records should preserve the exact ticket ID, room code, requested date, access window, and requester extension as entered in the source system. The ticket register is the primary reference for routing, while the room code determines building access scope and escort requirements. Date and time fields are used by the scheduling export and should remain in the same display format across email summaries, calendar holds, and vendor work packets.

Access-control requests involving classrooms or offices in the North building are normally routed to Campus Security Systems after the Work Control Center confirms room availability. If a request includes a narrow access window, the dispatcher records the window exactly as shown in the intake form so that door-controller logs can be compared against the expected service interval.

## Static Export Layout

The nightly facilities export stores records in a flat CSV with the following columns:

```text
facilities_ticket,room_code,requested_date,access_window,requester_extension,category,routing_group,status
```

Example rows in training and validation fixtures use the same identifier formats as the production queue. The export does not expand extensions into full phone numbers and does not normalize room codes into separate building and room fields. Historical records remain available for audit review by the facilities systems administrator and the campus security access-control analyst.
