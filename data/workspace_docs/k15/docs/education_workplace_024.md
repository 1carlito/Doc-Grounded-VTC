# Campus Helpdesk Intake Reference

This repository snapshot documents static lookup values used by the internal helpdesk intake desk for education workplace support. The material is maintained for routing, asset verification, and service-window normalization across classroom technology, staff accounts, and records-office requests. Values below are reference examples from the staging knowledge base and are not generated from live ticket traffic.

## Repository Layout

```text
helpdesk-intake/
├── README.md
├── config/
│   ├── queues.yml
│   ├── service-windows.yml
│   └── asset-prefixes.yml
├── data/
│   ├── ticket-samples.csv
│   ├── employee-directory-samples.csv
│   └── requester-aliases.csv
├── runbooks/
│   ├── av-room-triage.md
│   ├── records-office-routing.md
│   └── early-window-coverage.md
└── scripts/
    ├── normalize-intake.ts
    └── validate-reference-values.ts
```

## Intake Field Conventions

Helpdesk intake records use stable identifiers for routing and audit reconciliation. Ticket references are grouped by service family, employee identifiers retain the HR suffix, requester aliases preserve plus-addressing, and asset tags retain vendor prefixes. Dates are stored in long-form English for staff-facing summaries, while support windows include the campus time-zone suffix.

## AV Room Ticket Reference Samples

The following ticket references are used in examples for classroom audiovisual incidents, projector carts, podium computers, and room-control panels. They share the same reference format and are valid for parser regression tests.

| Reference ID | Service family | Example location | Intake status |
|---|---|---|---|
| AV-ROOM-887 | Classroom AV | North Hall 104 | archived |
| AV-ROOM-891 | Classroom AV | North Hall 118 | archived |
| AV-ROOM-894 | Classroom AV | Science 203 | archived |
| AV-ROOM-899 | Classroom AV | Library B12 | archived |
| AV-ROOM-901 | Classroom AV | Arts 210 | archived |
| AV-ROOM-903 | Classroom AV | Media Lab 3 | archived |
| AV-ROOM-906 | Classroom AV | East Annex 22 | archived |
| AV-ROOM-909 | Classroom AV | West Hall 301 | archived |
| AV-ROOM-912 | Classroom AV | Music 115 | archived |
| AV-ROOM-918 | Classroom AV | Gym Classroom A | archived |
| AV-ROOM-921 | Classroom AV | South Hall 009 | archived |
| AV-ROOM-924 | Classroom AV | Admin 140 | archived |
| AV-ROOM-927 | Classroom AV | Science 110 | archived |
| AV-ROOM-931 | Classroom AV | Library 204 | archived |
| AV-ROOM-936 | Classroom AV | North Hall 220 | archived |
| AV-ROOM-940 | Classroom AV | East Annex 31 | archived |

## Employee Identifier Samples

Employee identifiers in the helpdesk staging set mirror the HR export format used for staff and faculty records. The final letter is retained because it distinguishes payroll source partitions during account reconciliation.

| Employee ID | Department | Directory role | Status |
|---|---|---|---|
| EMP-7688-Q | Student Services | advisor | active |
| EMP-7694-Q | Facilities | coordinator | active |
| EMP-7701-Q | Library | specialist | active |
| EMP-7708-Q | Curriculum | analyst | active |
| EMP-7712-Q | Records | clerk | active |
| EMP-7716-Q | Technology | technician | active |
| EMP-7720-Q | Records | assistant | active |
| EMP-7725-Q | Athletics | scheduler | active |
| EMP-7731-Q | Finance | associate | active |
| EMP-7737-Q | Human Resources | generalist | active |
| EMP-7742-Q | Counseling | coordinator | active |
| EMP-7749-Q | Admissions | processor | active |
| EMP-7753-Q | Security | dispatcher | active |
| EMP-7758-Q | Transportation | planner | active |
| EMP-7764-Q | Food Services | supervisor | active |
| EMP-7770-Q | Academic Affairs | assistant | active |

## Requester Email Alias Samples

Requester email addresses are preserved exactly as submitted by the identity provider. Plus-addressed aliases are common for records-office workflows, shared desk coverage, and intake testing.

| Email address | Mailbox group | Notes |
|---|---|---|
| carmen.desk+attendance@schoolmail.example.net | Records Desk | attendance queue |
| carmen.desk+transcripts@schoolmail.example.net | Records Desk | transcript queue |
| carmen.desk+enrollment@schoolmail.example.net | Records Desk | enrollment queue |
| carmen.desk+grades@schoolmail.example.net | Records Desk | grade-change queue |
| carmen.desk+records@schoolmail.example.net | Records Desk | general records queue |
| carmen.desk+withdrawals@schoolmail.example.net | Records Desk | withdrawal queue |
| carmen.desk+immunization@schoolmail.example.net | Records Desk | health record queue |
| carmen.desk+registrar@schoolmail.example.net | Records Desk | registrar queue |
| carmen.desk+forms@schoolmail.example.net | Records Desk | forms queue |
| carmen.desk+verification@schoolmail.example.net | Records Desk | verification queue |
| carmen.desk+appeals@schoolmail.example.net | Records Desk | appeals queue |
| carmen.desk+graduation@schoolmail.example.net | Records Desk | graduation queue |
| carmen.desk+holds@schoolmail.example.net | Records Desk | account holds queue |
| carmen.desk+rosters@schoolmail.example.net | Records Desk | roster queue |
| carmen.desk+archives@schoolmail.example.net | Records Desk | archive queue |
| carmen.desk+testing@schoolmail.example.net | Records Desk | testing queue |

## Asset Tag Samples

Asset tags in this section represent Lenovo classroom and office devices tracked by the campus inventory system. The prefix identifies the vendor family and the suffix is the local inventory code.

| Asset tag | Device class | Assigned pool |
|---|---|---|
| AT-LENOVO-8M2 | ThinkCentre desktop | lab refresh |
| AT-LENOVO-8P6 | ThinkPad laptop | loaner pool |
| AT-LENOVO-8R9 | ThinkCentre desktop | classroom podium |
| AT-LENOVO-9A1 | ThinkPad laptop | records office |
| AT-LENOVO-9C4 | ThinkCentre desktop | library desk |
| AT-LENOVO-9F8 | ThinkPad laptop | counseling suite |
| AT-LENOVO-9Q7 | ThinkCentre desktop | media services |
| AT-LENOVO-9T3 | ThinkPad laptop | admissions desk |
| AT-LENOVO-9V5 | ThinkCentre desktop | finance counter |
| AT-LENOVO-9X2 | ThinkPad laptop | HR training |
| AT-LENOVO-A04 | ThinkCentre desktop | science lab |
| AT-LENOVO-A17 | ThinkPad laptop | mobile cart |
| AT-LENOVO-A29 | ThinkCentre desktop | testing center |
| AT-LENOVO-A36 | ThinkPad laptop | registrar desk |
| AT-LENOVO-A48 | ThinkCentre desktop | faculty lounge |
| AT-LENOVO-A55 | ThinkPad laptop | spare inventory |

## Needed-By Date Samples

Long-form dates are used in staff-facing summaries and escalation notes. The examples below are retained for date parsing and calendar normalization tests.

| Needed-by date | Term context | Calendar bucket |
|---|---|---|
| March 3, 2027 | Spring term | early March |
| March 5, 2027 | Spring term | early March |
| March 8, 2027 | Spring term | early March |
| March 10, 2027 | Spring term | mid March |
| March 12, 2027 | Spring term | mid March |
| March 15, 2027 | Spring term | mid March |
| March 17, 2027 | Spring term | mid March |
| March 19, 2027 | Spring term | mid March |
| March 22, 2027 | Spring term | late March |
| March 24, 2027 | Spring term | late March |
| March 26, 2027 | Spring term | late March |
| March 29, 2027 | Spring term | late March |
| April 1, 2027 | Spring term | early April |
| April 5, 2027 | Spring term | early April |
| April 8, 2027 | Spring term | early April |
| April 12, 2027 | Spring term | mid April |

## Early Support Window Samples

Support windows are represented as local campus coverage intervals with an explicit Eastern Time suffix. These values are used by the intake normalizer when matching early-morning staff availability.

| Support window | Coverage team | Window class |
|---|---|---|
| 5:10-6:10 AM ET | Early Desk | pre-opening |
| 5:18-6:18 AM ET | Early Desk | pre-opening |
| 5:24-6:24 AM ET | Early Desk | pre-opening |
| 5:31-6:31 AM ET | Early Desk | pre-opening |
| 5:38-6:38 AM ET | Early Desk | pre-opening |
| 5:45-6:45 AM ET | Early Desk | pre-opening |
| 5:52-6:52 AM ET | Early Desk | pre-opening |
| 5:59-6:59 AM ET | Early Desk | pre-opening |
| 6:06-7:06 AM ET | Early Desk | opening |
| 6:13-7:13 AM ET | Early Desk | opening |
| 6:20-7:20 AM ET | Early Desk | opening |
| 6:27-7:27 AM ET | Early Desk | opening |
| 6:34-7:34 AM ET | Early Desk | opening |
| 6:41-7:41 AM ET | Early Desk | opening |
| 6:48-7:48 AM ET | Early Desk | opening |
| 6:55-7:55 AM ET | Early Desk | opening |

## Support Queue Codes

Queue codes are compact routing labels used by the helpdesk dispatcher and the ticketing integration. The same code format appears in queue configuration, reporting exports, and escalation dashboards.

| Queue code | Queue name | Primary scope |
|---|---|---|
| SQ62 | Account Access | password and MFA |
| SQ65 | Classroom AV | projectors and displays |
| SQ68 | Device Loaners | staff loaner devices |
| SQ71 | Records Systems | registrar applications |
| SQ74 | Network Edge | classroom connectivity |
| SQ77 | Printing | staff and lab printers |
| SQ80 | Intake Review | triage and validation |
| SQ83 | Facilities Tech | badge readers and panels |
| SQ86 | SIS Support | student information system |
| SQ89 | LMS Support | learning platform |
| SQ92 | Library Tech | circulation systems |
| SQ95 | Security Desk | camera and access alerts |
| SQ98 | Data Services | reporting extracts |
| SQ101 | HR Systems | employee records |
| SQ104 | Finance Apps | purchasing and billing |
| SQ107 | Communications | email and messaging |

## Static Validation Notes

The validation script checks that ticket references, employee identifiers, requester aliases, asset tags, dates, support windows, and queue codes match the expected structural patterns. It does not contact production systems. The sample values in this document are intentionally stable so that parser tests can compare exact strings across releases.

```yaml
normalization:
  preserve_plus_addressing: true
  preserve_time_zone_suffix: true
  employee_id_pattern: "^EMP-[0-9]{4}-Q$"
  av_ticket_pattern: "^AV-ROOM-[0-9]{3}$"
  asset_tag_pattern: "^AT-LENOVO-[A-Z0-9]{3}$"
  queue_code_pattern: "^SQ[0-9]{2,3}$"
```
