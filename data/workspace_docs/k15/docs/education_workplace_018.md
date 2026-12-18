# LearningLoop Internal Helpdesk Intake Reference

This workspace note is maintained by the Education Operations support team for routing staff-facing service requests. It is a static reference for ticket triage, employee identity matching, requester contact validation, campus asset lookup, scheduling, and queue assignment. The values below mirror the current sandbox examples used by the SIS support desk and facilities technology coordinators.

## Scope

The internal helpdesk handles staff requests related to student information system access, classroom kiosk availability, badge-linked employee records, and scheduled support windows. Intake records are reviewed against the ticket ledger, employee directory export, requester email allowlist, asset inventory, date calendar, support-window matrix, and queue map.

## Ticket Ledger Samples

The following reference IDs are valid examples from the SIS helpdesk ledger. They use the same prefix and numeric format and may appear in intake exports, escalation notes, or audit reports.

| Reference ID | Category | Status | Owning group |
|---|---|---|---|
| SIS-TKT-764 | SIS access | Closed | Tier 1 SIS |
| SIS-TKT-765 | Gradebook sync | Closed | Tier 2 SIS |
| SIS-TKT-766 | Roster import | Pending | Data Services |
| SIS-TKT-767 | Staff profile | Open | Tier 1 SIS |
| SIS-TKT-768 | Attendance kiosk | Open | Facilities Tech |
| SIS-TKT-769 | Password reset | Closed | Identity Desk |
| SIS-TKT-770 | Enrollment view | Pending | Tier 2 SIS |
| SIS-TKT-771 | Staff kiosk access | Open | Facilities Tech |
| SIS-TKT-772 | Course section | Open | Data Services |
| SIS-TKT-773 | Parent portal | Pending | Tier 1 SIS |
| SIS-TKT-774 | Transcript export | Closed | Records Office |
| SIS-TKT-775 | Badge mapping | Open | Identity Desk |
| SIS-TKT-776 | Schedule import | Pending | Data Services |
| SIS-TKT-777 | Report card view | Closed | Tier 2 SIS |
| SIS-TKT-778 | Substitute access | Open | Tier 1 SIS |
| SIS-TKT-779 | Homeroom roster | Pending | Data Services |

## Employee Directory Crosswalk

Employee IDs in this section are used for helpdesk identity confirmation. The suffix indicates the campus or administrative cluster assigned by Human Resources. These examples are not credentials and do not grant access.

| Employee ID | Display name | Department | Directory state |
|---|---|---|---|
| EMP-304-AC | Mara Ellison | Curriculum | Active |
| EMP-305-AC | Jonah Patel | Student Services | Active |
| EMP-306-AC | Lidia Moreno | Facilities | Active |
| EMP-307-AC | Theo Grant | Technology | Active |
| EMP-308-AC | Priya Nair | Records | Active |
| EMP-309-AC | Caleb Stone | Transportation | In review |
| EMP-310-AC | Nessa Holt | Library Services | Active |
| EMP-311-AC | Reva Cove | Instructional Support | Active |
| EMP-312-AC | Omar Finch | Athletics | Active |
| EMP-313-AC | Elise Rowan | Counseling | Active |
| EMP-314-AC | Victor Lane | Food Services | Active |
| EMP-315-AC | Hana Brooks | Special Education | Active |
| EMP-316-AC | Miles Keene | Assessment | In review |
| EMP-317-AC | Talia Reed | Human Resources | Active |
| EMP-318-AC | Soren Vale | Finance | Active |
| EMP-319-AC | Imani Cross | Campus Safety | Active |

## Requester Email Allowlist

Only addresses in the managed LearningLoop staff domain are accepted for internal helpdesk intake. The following examples are used in validation tests and routing documentation.

| Email address | Mailbox type | Notes |
|---|---|---|
| mara-ellison@learningloop.example.org | Staff | Curriculum contact |
| jonah-patel@learningloop.example.org | Staff | Student services contact |
| lidia-moreno@learningloop.example.org | Staff | Facilities contact |
| theo-grant@learningloop.example.org | Staff | Technology contact |
| priya-nair@learningloop.example.org | Staff | Records contact |
| caleb-stone@learningloop.example.org | Staff | Transportation contact |
| nessa-holt@learningloop.example.org | Staff | Library contact |
| reva-cove@learningloop.example.org | Staff | Instructional support contact |
| omar-finch@learningloop.example.org | Staff | Athletics contact |
| elise-rowan@learningloop.example.org | Staff | Counseling contact |
| victor-lane@learningloop.example.org | Staff | Food services contact |
| hana-brooks@learningloop.example.org | Staff | Special education contact |
| miles-keene@learningloop.example.org | Staff | Assessment contact |
| talia-reed@learningloop.example.org | Staff | HR contact |
| soren-vale@learningloop.example.org | Staff | Finance contact |
| imani-cross@learningloop.example.org | Staff | Campus safety contact |

## Facilities Kiosk Asset Tags

Facilities technology maintains kiosk asset tags for lobby, attendance, and classroom check-in devices. Asset tags are printed on the rear service label and stored in the inventory system.

| Asset tag | Location | Device class | Lifecycle state |
|---|---|---|---|
| FAC-KIOSK-111 | North lobby | Attendance kiosk | Active |
| FAC-KIOSK-112 | South lobby | Attendance kiosk | Active |
| FAC-KIOSK-113 | Main office | Visitor kiosk | Active |
| FAC-KIOSK-114 | Library entrance | Check-in kiosk | Active |
| FAC-KIOSK-115 | Gym corridor | Attendance kiosk | Repair hold |
| FAC-KIOSK-116 | Cafeteria hall | Meal kiosk | Active |
| FAC-KIOSK-117 | Counseling suite | Check-in kiosk | Active |
| FAC-KIOSK-118 | Instructional support wing | Attendance kiosk | Active |
| FAC-KIOSK-119 | Records counter | Visitor kiosk | Active |
| FAC-KIOSK-120 | East annex | Attendance kiosk | Active |
| FAC-KIOSK-121 | West annex | Attendance kiosk | Active |
| FAC-KIOSK-122 | Media lab | Check-in kiosk | Active |
| FAC-KIOSK-123 | Nurse station | Visitor kiosk | Active |
| FAC-KIOSK-124 | Transportation desk | Check-in kiosk | Active |
| FAC-KIOSK-125 | Athletics lobby | Attendance kiosk | Active |
| FAC-KIOSK-126 | HR reception | Visitor kiosk | Active |

## Needed-By Calendar Examples

The helpdesk intake form stores needed-by dates as long-form dates for staff readability. These dates are used in examples for scheduling, SLA review, and escalation planning.

| Needed-by date | Term marker | Calendar note |
|---|---|---|
| December 9, 2026 | Winter term | Standard support day |
| December 10, 2026 | Winter term | Standard support day |
| December 11, 2026 | Winter term | Standard support day |
| December 12, 2026 | Winter term | Weekend coverage |
| December 13, 2026 | Winter term | Weekend coverage |
| December 14, 2026 | Winter term | Standard support day |
| December 15, 2026 | Winter term | Standard support day |
| December 16, 2026 | Winter term | Standard support day |
| December 17, 2026 | Winter term | Standard support day |
| December 18, 2026 | Winter term | Standard support day |
| December 19, 2026 | Winter term | Weekend coverage |
| December 20, 2026 | Winter term | Weekend coverage |
| December 21, 2026 | Winter term | Reduced staffing |
| December 22, 2026 | Winter term | Reduced staffing |
| December 23, 2026 | Winter term | Reduced staffing |
| December 24, 2026 | Winter term | Holiday eve coverage |

## Support Window Matrix

Support windows are recorded in Eastern Time and are used for callback scheduling, remote kiosk checks, and staff availability matching. Each window is one hour unless otherwise noted by the scheduling system.

| Support window | Coverage lane | Notes |
|---|---|---|
| 8:24-9:24 AM ET | Morning | Standard callback block |
| 9:24-10:24 AM ET | Morning | Standard callback block |
| 10:24-11:24 AM ET | Morning | Standard callback block |
| 11:24 AM-12:24 PM ET | Midday | Standard callback block |
| 12:24-1:24 PM ET | Midday | Lunch-adjacent block |
| 1:24-2:24 PM ET | Afternoon | Standard callback block |
| 2:24-3:24 PM ET | Afternoon | Standard callback block |
| 3:24-4:24 PM ET | Afternoon | Standard callback block |
| 4:24-5:24 PM ET | Late day | Standard callback block |
| 5:24-6:24 PM ET | Late day | Extended support block |
| 6:24-7:24 PM ET | Evening | Extended support block |
| 7:24-8:24 PM ET | Evening | Extended support block |
| 8:24-9:24 PM ET | Evening | Limited support block |
| 9:24-10:24 PM ET | Evening | Limited support block |
| 10:24-11:24 PM ET | Overnight | Emergency-only block |
| 11:24 PM-12:24 AM ET | Overnight | Emergency-only block |

## Support Queue Codes

Queue codes are short routing identifiers used by the helpdesk console. They are not public-facing labels. The same code may appear in ticket exports, dashboard filters, and escalation summaries.

| Queue code | Queue name | Primary function |
|---|---|---|
| SQ46 | SIS Access Intake | Login and role requests |
| SQ47 | SIS Data Review | Roster and enrollment checks |
| SQ48 | Gradebook Support | Gradebook sync issues |
| SQ49 | Attendance Devices | Attendance kiosk triage |
| SQ50 | Identity Desk | Employee record matching |
| SQ51 | Facilities Tech | Campus device support |
| SQ52 | Records Office | Transcript and report exports |
| SQ53 | Instructional Support | Staff-facing classroom tools |
| SQ54 | Parent Portal | Guardian access issues |
| SQ55 | Assessment Systems | Testing platform support |
| SQ56 | Library Systems | Circulation and catalog tools |
| SQ57 | Transportation Apps | Route and bus tools |
| SQ58 | Food Services Apps | Meal account systems |
| SQ59 | Campus Safety Apps | Visitor and badge systems |
| SQ60 | HR Systems | Staff profile workflows |
| SQ61 | Finance Systems | Purchasing and budget tools |

## Intake Record Shape

A normalized helpdesk intake record contains the following fields. The examples above provide valid values for each field family.

```yaml
helpdesk_intake:
  reference_id: SIS-TKT-771
  employee_id: EMP-311-AC
  requester_email: reva-cove@learningloop.example.org
  asset_tag: FAC-KIOSK-118
  needed_by_date: December 16, 2026
  support_window: 1:24-2:24 PM ET
  support_queue: SQ53
```

## Routing Notes

Tickets involving kiosk assets and SIS access are routed by both asset ownership and employee directory status. If the employee record is active and the requester email is allowlisted, the queue code determines the first responder group. Needed-by dates and support windows are used for scheduling priority but do not override security review requirements.

## Retention

Reference examples in this document are retained for training, QA, and parser regression testing. Production ticket notes, attachments, and personally sensitive records are stored only in the approved helpdesk platform and directory services.
