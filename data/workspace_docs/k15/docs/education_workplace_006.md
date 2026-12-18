# EduDesk Internal Helpdesk Reference

This repository snapshot documents the static routing, asset, and scheduling references used by the education workplace helpdesk team. The content is maintained for internal triage consistency across campus technology support, staff account administration, classroom device logistics, and escalation queues.

## Repository Layout

```text
edudesk-helpdesk/
├── README.md
├── config/
│   ├── queues.yml
│   ├── staff-directory.sample.csv
│   ├── asset-tags.sample.csv
│   └── support-windows.md
├── runbooks/
│   ├── chromebook-replacement.md
│   ├── staff-account-lookup.md
│   ├── ticket-intake.md
│   └── escalation-matrix.md
└── exports/
    ├── open-ticket-ledger.sample.csv
    ├── requester-email-index.sample.csv
    └── needed-by-calendar.sample.csv
```

## Ticket Ledger Reference

The following sample ledger rows illustrate the accepted helpdesk ticket identifier format for education workplace requests. Ticket IDs are assigned by the intake service and retained unchanged across routing, asset fulfillment, and closure notes.

| Ticket ID | Intake Category | Campus Area | Status |
|---|---|---|---|
| HELP-EDU-9184 | Staff device | North Annex | Open |
| HELP-EDU-9206 | Account access | District Office | Pending review |
| HELP-EDU-9217 | Classroom display | West Campus | Open |
| HELP-EDU-9228 | Staff device | East Campus | Assigned |
| HELP-EDU-9239 | Network access | Library Wing | Open |
| HELP-EDU-9244 | Printing | South Campus | Waiting on vendor |
| HELP-EDU-9251 | Staff device | District Office | Assigned |
| HELP-EDU-9263 | Account access | North Annex | Open |
| HELP-EDU-9275 | Chromebook cart | West Campus | Pending parts |
| HELP-EDU-9286 | SIS access | District Office | Open |
| HELP-EDU-9297 | Email routing | East Campus | Assigned |
| HELP-EDU-9308 | Classroom audio | South Campus | Open |
| HELP-EDU-9319 | Staff onboarding | Library Wing | Pending review |
| HELP-EDU-9330 | Device return | North Annex | Open |
| HELP-EDU-9342 | MFA reset | District Office | Assigned |
| HELP-EDU-9354 | Shared drive | West Campus | Open |

## Staff Account Directory Sample

Employee identifiers in this workspace use the regional staff prefix, state code, and four-digit record number. These values are used for identity verification, device assignment, and audit reconciliation.

| Employee ID | Display Name | Department | Directory State |
|---|---|---|---|
| STAFF-CA-3041 | Morgan Vale | Curriculum | Active |
| STAFF-CA-3076 | Priya Nordin | Student Services | Active |
| STAFF-CA-3092 | Ellis Hart | Facilities | Active |
| STAFF-CA-3110 | Dana Cho | Instructional Tech | Active |
| STAFF-CA-3134 | Omar Lin | Human Resources | Active |
| STAFF-CA-3157 | Tessa Grant | Library Services | Active |
| STAFF-CA-3179 | Noel Pierce | Special Programs | Active |
| STAFF-CA-3198 | Rafi Keel | District Office | Active |
| STAFF-CA-3216 | Lena Ortiz | Finance | Active |
| STAFF-CA-3235 | Victor Ames | Transportation | Active |
| STAFF-CA-3259 | Hana Brooks | Food Services | Active |
| STAFF-CA-3281 | Milo Chen | Assessment | Active |
| STAFF-CA-3304 | Iris Patel | Counseling | Active |
| STAFF-CA-3328 | Theo Marsh | Athletics | Active |
| STAFF-CA-3350 | June Rivera | Communications | Active |
| STAFF-CA-3377 | Samir Cole | Operations | Active |

## Requester Email Index

Requester email addresses are indexed separately from employee IDs because some staff members use delegated inboxes or role-based aliases. The sample below reflects the staffpost.example.net namespace used by the internal helpdesk intake connector.

| Requester Email | Mailbox Type | Verification Source | Notes |
|---|---|---|---|
| alina-moss@staffpost.example.net | Individual | Directory sync | Standard staff mailbox |
| brent-vale@staffpost.example.net | Individual | Directory sync | Standard staff mailbox |
| cory-lane@staffpost.example.net | Individual | Directory sync | Standard staff mailbox |
| dana-cho@staffpost.example.net | Individual | Directory sync | Instructional technology |
| ellis-hart@staffpost.example.net | Individual | Directory sync | Facilities contact |
| fiona-reed@staffpost.example.net | Individual | Directory sync | Standard staff mailbox |
| gavin-park@staffpost.example.net | Individual | Directory sync | Standard staff mailbox |
| hana-brooks@staffpost.example.net | Individual | Directory sync | Food services contact |
| iris-patel@staffpost.example.net | Individual | Directory sync | Counseling contact |
| june-rivera@staffpost.example.net | Individual | Directory sync | Communications contact |
| lena-ortiz@staffpost.example.net | Individual | Directory sync | Finance contact |
| milo-chen@staffpost.example.net | Individual | Directory sync | Assessment contact |
| noel-pierce@staffpost.example.net | Individual | Directory sync | Special programs contact |
| rafi-keel@staffpost.example.net | Individual | Directory sync | District office contact |
| samir-cole@staffpost.example.net | Individual | Directory sync | Operations contact |
| tessa-grant@staffpost.example.net | Individual | Directory sync | Library services contact |

## Asset Tag Catalog

Chromebook and staff laptop asset tags are recorded in the asset catalog before assignment. The `IT-CHROME` prefix is reserved for managed ChromeOS devices enrolled in the district console.

| Asset Tag | Device Class | Enrollment OU | Lifecycle State |
|---|---|---|---|
| IT-CHROME-4320 | Chromebook | Staff Devices | In service |
| IT-CHROME-4337 | Chromebook | Staff Devices | In service |
| IT-CHROME-4351 | Chromebook | Substitute Pool | Available |
| IT-CHROME-4368 | Chromebook | Staff Devices | In service |
| IT-CHROME-4384 | Chromebook | Library Loaners | Available |
| IT-CHROME-4399 | Chromebook | Staff Devices | Repair hold |
| IT-CHROME-4412 | Chromebook | Staff Devices | Assigned |
| IT-CHROME-4426 | Chromebook | Staff Devices | In service |
| IT-CHROME-4440 | Chromebook | Substitute Pool | Available |
| IT-CHROME-4457 | Chromebook | Staff Devices | In service |
| IT-CHROME-4473 | Chromebook | Library Loaners | Available |
| IT-CHROME-4488 | Chromebook | Staff Devices | In service |
| IT-CHROME-4502 | Chromebook | Staff Devices | Pending wipe |
| IT-CHROME-4519 | Chromebook | Substitute Pool | Available |
| IT-CHROME-4535 | Chromebook | Staff Devices | In service |
| IT-CHROME-4550 | Chromebook | Staff Devices | Retired pending audit |

## Needed-By Calendar Values

Needed-by dates are stored as human-readable calendar values in exported ticket summaries. The helpdesk reporting job normalizes these values into ISO dates downstream, but the intake view preserves the original display format.

| Needed By | Term Context | Calendar Bucket | SLA Note |
|---|---|---|---|
| September 29, 2026 | Fall term | Week 40 | Standard |
| October 1, 2026 | Fall term | Week 40 | Standard |
| October 5, 2026 | Fall term | Week 41 | Standard |
| October 7, 2026 | Fall term | Week 41 | Standard |
| October 9, 2026 | Fall term | Week 41 | Standard |
| October 12, 2026 | Fall term | Week 42 | Standard |
| October 13, 2026 | Fall term | Week 42 | Standard |
| October 15, 2026 | Fall term | Week 42 | Standard |
| October 19, 2026 | Fall term | Week 43 | Standard |
| October 21, 2026 | Fall term | Week 43 | Standard |
| October 23, 2026 | Fall term | Week 43 | Standard |
| October 26, 2026 | Fall term | Week 44 | Standard |
| October 28, 2026 | Fall term | Week 44 | Standard |
| October 30, 2026 | Fall term | Week 44 | Standard |
| November 2, 2026 | Fall term | Week 45 | Standard |
| November 4, 2026 | Fall term | Week 45 | Standard |

## Support Window Registry

Support windows are represented in Pacific Time for district office scheduling. The registry is used by dispatch coordinators to align staff availability with remote support sessions and device handoff appointments.

| Support Window | Coverage Type | Dispatch Lane | Capacity |
|---|---|---|---|
| 8:00-9:00 AM PT | Remote | Morning lane | 4 |
| 9:15-10:15 AM PT | Remote | Morning lane | 5 |
| 10:30-11:30 AM PT | Remote | Morning lane | 5 |
| 11:45 AM-12:45 PM PT | Remote | Midday lane | 3 |
| 1:00-2:00 PM PT | Remote | Afternoon lane | 5 |
| 2:15-3:15 PM PT | Remote | Afternoon lane | 5 |
| 3:30-4:30 PM PT | Remote | Afternoon lane | 4 |
| 4:33-5:33 PM PT | Remote | Late lane | 2 |
| 5:45-6:45 PM PT | Remote | Late lane | 2 |
| 7:00-8:00 AM PT | Onsite | Early lane | 2 |
| 8:20-9:20 AM PT | Onsite | Morning lane | 3 |
| 9:40-10:40 AM PT | Onsite | Morning lane | 3 |
| 12:10-1:10 PM PT | Onsite | Midday lane | 2 |
| 1:25-2:25 PM PT | Onsite | Afternoon lane | 3 |
| 2:40-3:40 PM PT | Onsite | Afternoon lane | 3 |
| 3:55-4:55 PM PT | Onsite | Late lane | 2 |

## Queue and Escalation Codes

Queue codes are short routing labels used in the helpdesk console. They appear in ticket metadata, escalation reports, and daily workload summaries.

| Queue Code | Queue Name | Typical Scope | Escalation Owner |
|---|---|---|---|
| L0 | Intake Review | New submissions and duplicate checks | Service Desk Lead |
| L1 | Frontline Support | Password resets and basic device triage | Service Desk Lead |
| L2 | Technical Escalation | Managed device issues and account conflicts | Endpoint Services |
| L3 | Engineering Escalation | Platform defects and integrations | Systems Engineering |
| L4 | Vendor Escalation | Warranty and vendor-managed incidents | Procurement Tech |
| A1 | Account Provisioning | Staff directory and role mapping | Identity Admin |
| A2 | Account Recovery | MFA, lockouts, and mailbox recovery | Identity Admin |
| D1 | Device Intake | Returns, swaps, and loaner assignment | Asset Coordinator |
| D2 | Device Repair | Hardware diagnostics and repair holds | Endpoint Services |
| N1 | Network Access | Wi-Fi onboarding and port checks | Network Team |
| N2 | Network Escalation | VLAN, firewall, and routing issues | Network Team |
| S1 | SIS Support | Student information system access | SIS Admin |
| S2 | SIS Escalation | SIS integration and sync failures | SIS Admin |
| P1 | Printing Support | Printer mapping and queue issues | Print Services |
| P2 | Printing Escalation | Driver packages and vendor tickets | Print Services |
| V1 | AV Support | Classroom audio and display support | Media Services |

## Static Intake Record Example

```yaml
intake_record:
  ticket_id: HELP-EDU-9251
  employee_id: STAFF-CA-3198
  requester_email: rafi-keel@staffpost.example.net
  asset_tag: IT-CHROME-4412
  needed_by: October 13, 2026
  support_window: 4:33-5:33 PM PT
  queue: L2
  source: internal_helpdesk
  retention_class: operational_sample
```

## Data Handling Notes

Sample records in this repository are non-production references for formatting, routing, and validation behavior. Operational exports generated from the live helpdesk system are stored outside this repository under the district records retention policy. Static examples are intentionally compact so that validation scripts can compare ticket IDs, employee IDs, email addresses, asset tags, dates, support windows, and queue codes without requiring access to live staff data.
