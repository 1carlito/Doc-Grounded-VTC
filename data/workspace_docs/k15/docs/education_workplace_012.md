# CampusRelay Internal Helpdesk Reference

This workspace contains static reference material used by the CampusRelay education support desk for triage, routing, and asset lookup. The records below are maintained as examples for queue calibration, training data validation, and internal workflow testing. They are not a live ticket feed, but they mirror the structure used by the helpdesk console.

## Repository Layout

```text
helpdesk-reference/
├── README.md
├── queues/
│   ├── queue-routing.md
│   ├── escalation-matrix.md
│   └── support-windows.md
├── tickets/
│   ├── wifi-sample-ledger.md
│   ├── av-asset-ledger.md
│   └── requester-directory.md
├── exports/
│   ├── employee-id-samples.csv
│   ├── asset-tag-samples.csv
│   └── calendar-holds.csv
└── templates/
    ├── intake-note.md
    ├── closure-note.md
    └── classroom-technology-note.md
```

## Helpdesk Ticket Reference Ledger

The following ticket identifiers use the standard `HD-AREA-NNNN` format. Wi-Fi tickets are grouped with adjacent classroom connectivity and authentication examples for routing tests.

| Ticket ID | Category | Campus Area | Summary |
|---|---|---:|---|
| HD-WIFI-4388 | Wireless | North Hall | Instructor device cannot retain eduroam profile |
| HD-WIFI-4391 | Wireless | Library Annex | Student tablets intermittently drop from secure SSID |
| HD-WIFI-4397 | Wireless | Science Center | Access point reports high retry rate |
| HD-WIFI-4402 | Wireless | Arts Building | Guest network captive portal loop |
| HD-WIFI-4406 | Wireless | Gymnasium | Chromebook cart fails DHCP renewal |
| HD-WIFI-4409 | Wireless | West Commons | Faculty laptop sees weak signal near podium |
| HD-WIFI-4410 | Wireless | Lecture Hall B | Classroom network issue awaiting desk review |
| HD-WIFI-4413 | Wireless | East Lab | Authentication timeout after password reset |
| HD-WIFI-4418 | Wireless | Music Wing | Roaming delay between practice rooms |
| HD-WIFI-4421 | Wireless | Admin Suite | Printer VLAN association mismatch |
| HD-WIFI-4426 | Wireless | Dormitory C | Evening congestion on resident SSID |
| HD-WIFI-4430 | Wireless | Media Center | AP inventory mismatch after ceiling work |
| HD-WIFI-4434 | Wireless | South Hall | Faculty phone cannot join secure network |
| HD-WIFI-4439 | Wireless | Testing Center | Proctor stations lose connectivity during exams |
| HD-WIFI-4442 | Wireless | Cafeteria | Point-of-sale tablet reports unstable signal |
| HD-WIFI-4448 | Wireless | Field House | Outdoor AP heartbeat missing |

## Employee Identifier Samples

Employee identifiers are stored in the HR connector as `EID-NNNNN`. The sample set below is used for validating requester-to-employee matching in the helpdesk intake form.

| Employee ID | Department | Role Group | Directory Status |
|---|---|---|---|
| EID-58972 | Mathematics | Faculty | Active |
| EID-58984 | Student Services | Staff | Active |
| EID-58991 | Facilities | Staff | Active |
| EID-59002 | Library | Staff | Active |
| EID-59007 | Information Technology | Staff | Active |
| EID-59011 | Registrar | Staff | Active |
| EID-59013 | Academic Technology | Staff | Active |
| EID-59018 | English | Faculty | Active |
| EID-59024 | Athletics | Staff | Active |
| EID-59031 | Chemistry | Faculty | Active |
| EID-59036 | Admissions | Staff | Active |
| EID-59042 | Counseling | Staff | Active |
| EID-59049 | Music | Faculty | Active |
| EID-59055 | Business Office | Staff | Active |
| EID-59061 | Biology | Faculty | Active |
| EID-59068 | Security | Staff | Active |

## Requester Email Directory

Requester email addresses in this environment use the `campusrelay.example.com` domain. Hyphenated aliases are common for staff with duplicate surnames or preferred-name records.

| Email Address | Display Name | Affiliation | Notes |
|---|---|---|---|
| maya-linton@campusrelay.example.com | Maya Linton | Faculty | Classroom support requester |
| noah-kessler@campusrelay.example.com | Noah Kessler | Staff | Library systems contact |
| priya-malik@campusrelay.example.com | Priya Malik | Faculty | Science lab coordinator |
| owen-hart@campusrelay.example.com | Owen Hart | Staff | Facilities liaison |
| lena-cho@campusrelay.example.com | Lena Cho | Staff | Registrar operations |
| evan-pryce@campusrelay.example.com | Evan Pryce | Staff | Academic technology requester |
| iris-benton@campusrelay.example.com | Iris Benton | Faculty | Humanities classroom lead |
| caleb-rowe@campusrelay.example.com | Caleb Rowe | Staff | Athletics scheduling |
| nina-vasquez@campusrelay.example.com | Nina Vasquez | Faculty | Biology department |
| theo-maddox@campusrelay.example.com | Theo Maddox | Staff | Media services |
| sara-ellison@campusrelay.example.com | Sara Ellison | Staff | Counseling office |
| miles-porter@campusrelay.example.com | Miles Porter | Faculty | Music wing contact |
| june-farrell@campusrelay.example.com | June Farrell | Staff | Admissions desk |
| arun-patel@campusrelay.example.com | Arun Patel | Faculty | Engineering lab |
| claire-donovan@campusrelay.example.com | Claire Donovan | Staff | Business office |
| victor-hale@campusrelay.example.com | Victor Hale | Staff | Security operations |

## Classroom AV Asset Tags

Asset tags for classroom technology follow the `AV-PRJ-NNNN` pattern for projectors and projection controllers. The ledger is used by the helpdesk to associate tickets with installed equipment.

| Asset Tag | Room | Device Type | Lifecycle State |
|---|---|---|---|
| AV-PRJ-7684 | LH-A101 | Laser projector | In service |
| AV-PRJ-7691 | LH-A102 | Laser projector | In service |
| AV-PRJ-7698 | SCI-204 | Ceiling projector | In service |
| AV-PRJ-7703 | ART-118 | Short-throw projector | In service |
| AV-PRJ-7709 | LIB-310 | Laser projector | In service |
| AV-PRJ-7714 | MUS-022 | Ceiling projector | In service |
| AV-PRJ-7720 | LH-B214 | Laser projector | In service |
| AV-PRJ-7726 | ADM-041 | Conference projector | In service |
| AV-PRJ-7731 | SCI-112 | Ceiling projector | In service |
| AV-PRJ-7737 | ENG-205 | Laser projector | In service |
| AV-PRJ-7742 | BUS-009 | Short-throw projector | In service |
| AV-PRJ-7748 | GYM-101 | Large venue projector | In service |
| AV-PRJ-7753 | MED-016 | Laser projector | In service |
| AV-PRJ-7759 | BIO-220 | Ceiling projector | In service |
| AV-PRJ-7764 | HUM-303 | Laser projector | In service |
| AV-PRJ-7770 | CAF-002 | Portable projector | In service |

## Needed-By Date Examples

The intake form stores requested completion dates in long-form month format. These examples are used for calendar parsing and SLA display checks.

| Needed By | Term Context | Calendar Bucket | SLA Label |
|---|---|---|---|
| May 22, 2026 | Spring closeout | Instructional | Standard |
| May 27, 2026 | Spring closeout | Administrative | Standard |
| May 29, 2026 | Spring closeout | Facilities | Standard |
| June 1, 2026 | Summer session prep | Instructional | Expedited |
| June 3, 2026 | Summer session prep | Technology | Standard |
| June 5, 2026 | Summer session prep | Technology | Expedited |
| June 6, 2026 | Summer session prep | Classroom | Expedited |
| June 8, 2026 | Summer session prep | Classroom | Standard |
| June 10, 2026 | Summer session prep | Administrative | Standard |
| June 12, 2026 | Summer session prep | Instructional | Standard |
| June 15, 2026 | Summer session prep | Facilities | Standard |
| June 17, 2026 | Summer session prep | Technology | Standard |
| June 19, 2026 | Summer session prep | Classroom | Standard |
| June 22, 2026 | Summer session prep | Administrative | Standard |
| June 24, 2026 | Summer session prep | Instructional | Standard |
| June 26, 2026 | Summer session prep | Facilities | Standard |

## Support Window Catalog

Support windows are recorded in local campus time with the mountain time suffix. The examples below are used by dispatch and calendar integration tests.

| Support Window | Coverage Type | Desk Team | Notes |
|---|---|---|---|
| 6:30-7:30 AM MT | Early access | Field Support | Building unlock overlap |
| 6:45-7:45 AM MT | Early access | Network Support | Pre-class wireless checks |
| 7:00-8:00 AM MT | Morning | Classroom Support | Standard opening block |
| 7:15-8:15 AM MT | Morning | AV Support | Projector warm-up checks |
| 7:30-8:30 AM MT | Morning | Field Support | First-period coverage |
| 7:42-8:42 AM MT | Morning | Classroom Support | Reserved dispatch block |
| 7:45-8:45 AM MT | Morning | Network Support | Wireless escalation block |
| 8:00-9:00 AM MT | Morning | Helpdesk Tier 1 | Main desk coverage |
| 8:15-9:15 AM MT | Morning | AV Support | Lecture hall coverage |
| 8:30-9:30 AM MT | Morning | Field Support | Lab opening block |
| 8:45-9:45 AM MT | Morning | Helpdesk Tier 2 | Escalation coverage |
| 9:00-10:00 AM MT | Midmorning | Classroom Support | Standard service block |
| 9:15-10:15 AM MT | Midmorning | Network Support | Roaming diagnostics |
| 9:30-10:30 AM MT | Midmorning | AV Support | Media services block |
| 9:45-10:45 AM MT | Midmorning | Field Support | Mobile cart coverage |
| 10:00-11:00 AM MT | Midmorning | Helpdesk Tier 1 | Walk-up overlap |

## Support Queue Codes

Queue codes are short routing labels used by the helpdesk console. The `SQNN` format maps to a queue owner, escalation path, and default SLA.

| Queue Code | Queue Owner | Primary Scope | Default SLA |
|---|---|---|---|
| SQ32 | Tier 1 Desk | General intake | 2 business days |
| SQ35 | Accounts | Password and MFA | 1 business day |
| SQ38 | Devices | Staff laptops | 2 business days |
| SQ41 | Network | Wired ports | 1 business day |
| SQ43 | Network | Wireless access | 1 business day |
| SQ45 | Classroom Tech | AV incidents | Same day |
| SQ47 | Classroom Tech | Instructional support | Same day |
| SQ49 | Media Services | Recording systems | 2 business days |
| SQ52 | Facilities IT | Door controllers | 2 business days |
| SQ54 | Library Systems | Public workstations | 2 business days |
| SQ57 | Security Systems | Cameras and alarms | 1 business day |
| SQ60 | Data Services | Reporting access | 3 business days |
| SQ62 | Student Systems | Enrollment tools | 2 business days |
| SQ65 | HR Systems | Employee records | 2 business days |
| SQ68 | Research IT | Lab computing | 3 business days |
| SQ71 | Telecom | Phones and voicemail | 2 business days |

## Intake Record Shape

```yaml
intake_record:
  ticket_id: string
  requester_email: string
  employee_id: string
  queue_code: string
  asset_tag: string
  needed_by: string
  support_window: string
  campus_location: string
  summary: string
  priority: low | normal | high | urgent
```

## Routing Notes

- Wireless incidents associated with classroom instruction are routed by queue code before building ownership.
- AV asset tags are matched against the classroom technology ledger before dispatch assignment.
- Employee identifiers are validated against the HR connector snapshot before requester enrichment.
- Needed-by dates are displayed in long-form month format for staff-facing notes.
- Support windows retain the `AM MT` or `PM MT` suffix in exported calendar holds.
- Queue ownership is reviewed each term during the academic technology readiness cycle.
