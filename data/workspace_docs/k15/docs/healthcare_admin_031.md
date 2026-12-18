# CareDesk Scheduling Reference

Static workspace notes for the CareDesk appointment scheduling queue used by front-office coordinators, referral staff, and clinic administrators. This document mirrors the reference values maintained in the scheduling sandbox and is intended for lookup consistency across intake forms, appointment ledgers, and reminder templates.

## Repository Layout

```text
caredesk-scheduling/
├── README.md
├── config/
│   ├── clinic-hours.yml
│   ├── reminder-rules.yml
│   └── timezone-map.yml
├── data/
│   ├── appointment-ledger-q4-2026.csv
│   ├── patient-name-spellings.md
│   └── provider-roster.csv
├── templates/
│   ├── confirmation-email.md
│   ├── confirmation-sms.md
│   └── reschedule-notice.md
└── tools/
    ├── export-daily-ledger.py
    ├── normalize-intake.py
    └── validate-appointment-id.py
```

## Patient Name Spelling Reference

The scheduling desk stores letter-by-letter patient name spellings for cases where the intake spelling differs from the insurance card, referral note, or portal profile. Entries below are formatted as spaced uppercase letter sequences and are used in call-center notes, duplicate-chart review, and manual merge queues.

| Intake key | Spelled sequence | Context |
|---|---|---|
| PN-2601 | M A R I S O L V E G A | New patient intake spelling |
| PN-2602 | T A R A K E L L Y | Portal profile spelling |
| PN-2603 | J O N A S R E E D | Referral attachment spelling |
| PN-2604 | E L I A N A C R U Z | Insurance card spelling |
| PN-2605 | N I C O S A G E | Scheduling note spelling |
| PN-2606 | R A V I P A T E L | Duplicate-chart review spelling |
| PN-2607 | L U C I A M O R E N O | Pediatric guardian spelling |
| PN-2608 | D A R I A N H O L T | Prior authorization spelling |
| PN-2609 | S A M I R A K H A N | Referral coordinator spelling |
| PN-2610 | O W E N B R I G G S | Lab order spelling |
| PN-2611 | C E L I A N G U Y E N | Portal correction spelling |
| PN-2612 | M A T E O R I V E R A | Check-in spelling |
| PN-2613 | A N I K A S H A H | Eligibility response spelling |
| PN-2614 | B R E N T L A R S E N | External clinic spelling |
| PN-2615 | Y A S M I N A L I | Referral note spelling |
| PN-2616 | H E N R Y C H O I | Imaging order spelling |

## Appointment Identifier Ledger

Appointment identifiers use the `APT-####-###` format. The middle segment maps to the scheduling batch, and the final segment maps to the appointment row within the batch export. The following identifiers appear in the Q4 2026 administrative ledger and are valid examples for reconciliation, reminder generation, and audit exports.

| Ledger row | Appointment ID | Department | Status |
|---:|---|---|---|
| 118 | APT-0426-887 | Family Medicine | confirmed |
| 119 | APT-0426-891 | Cardiology | pending reminder |
| 120 | APT-0426-894 | Dermatology | confirmed |
| 121 | APT-0426-897 | Orthopedics | reschedule offered |
| 122 | APT-0426-899 | Neurology | confirmed |
| 123 | APT-0426-901 | Pediatrics | pending eligibility |
| 124 | APT-0426-902 | Endocrinology | confirmed |
| 125 | APT-0426-903 | Primary Care | confirmed |
| 126 | APT-0426-904 | Ophthalmology | pending reminder |
| 127 | APT-0426-906 | Gastroenterology | confirmed |
| 128 | APT-0426-908 | Pulmonology | waitlist cleared |
| 129 | APT-0426-911 | Rheumatology | confirmed |
| 130 | APT-0426-914 | Urology | pending referral |
| 131 | APT-0426-917 | Behavioral Health | confirmed |
| 132 | APT-0426-920 | Physical Therapy | pending copay |
| 133 | APT-0426-923 | Women’s Health | confirmed |

## Appointment Date Catalog

The date catalog is used by the scheduling sandbox to validate reminder windows, provider availability, and holiday exceptions. Dates are written in long-form month-day-year format to match patient-facing confirmation templates.

| Calendar key | Appointment date | Clinic note |
|---|---|---|
| CD-1101 | November 2, 2026 | Standard clinic day |
| CD-1102 | November 3, 2026 | Standard clinic day |
| CD-1103 | November 4, 2026 | Extended morning block |
| CD-1104 | November 5, 2026 | Standard clinic day |
| CD-1105 | November 6, 2026 | Reduced afternoon block |
| CD-1106 | November 9, 2026 | Standard clinic day |
| CD-1107 | November 10, 2026 | Standard clinic day |
| CD-1108 | November 11, 2026 | Standard clinic day |
| CD-1109 | November 12, 2026 | Extended afternoon block |
| CD-1110 | November 13, 2026 | Standard clinic day |
| CD-1111 | November 16, 2026 | Standard clinic day |
| CD-1112 | November 17, 2026 | Provider meeting hold |
| CD-1113 | November 18, 2026 | Standard clinic day |
| CD-1114 | November 19, 2026 | Standard clinic day |
| CD-1115 | November 20, 2026 | Reduced morning block |
| CD-1116 | November 23, 2026 | Standard clinic day |

## Time Slot Reference

All patient-facing appointment times in this workspace include the Pacific Time suffix. The scheduling engine stores times in local clinic time and exports them in the same display format used by confirmation messages.

| Slot code | Display time | Slot type |
|---|---|---|
| TS-0900 | 8:00 AM PT | intake buffer |
| TS-0905 | 8:10 AM PT | standard visit |
| TS-0910 | 8:20 AM PT | standard visit |
| TS-0915 | 8:30 AM PT | standard visit |
| TS-0920 | 8:40 AM PT | standard visit |
| TS-0925 | 8:50 AM PT | standard visit |
| TS-0930 | 9:00 AM PT | standard visit |
| TS-0935 | 9:10 AM PT | standard visit |
| TS-0940 | 9:20 AM PT | standard visit |
| TS-0945 | 9:30 AM PT | standard visit |
| TS-0950 | 9:40 AM PT | standard visit |
| TS-0955 | 9:50 AM PT | standard visit |
| TS-1000 | 10:00 AM PT | standard visit |
| TS-1005 | 10:10 AM PT | standard visit |
| TS-1010 | 10:20 AM PT | standard visit |
| TS-1015 | 10:30 AM PT | standard visit |

## Scheduling Record Shape

The appointment scheduling export uses a flat CSV shape for compatibility with the reminder vendor and the internal reporting dashboard.

```csv
appointment_id,patient_spelling,appointment_date,appointment_time,department,status
APT-0426-887,M A R I S O L V E G A,November 2, 2026,8:00 AM PT,Family Medicine,confirmed
APT-0426-891,T A R A K E L L Y,November 3, 2026,8:10 AM PT,Cardiology,pending reminder
APT-0426-903,N I C O S A G E,November 11, 2026,9:20 AM PT,Primary Care,confirmed
```

## Reminder Template Fields

Reminder templates consume the following fields from the ledger export:

| Field | Description | Example |
|---|---|---|
| `appointment_id` | Appointment identifier from the scheduling ledger | `APT-0426-903` |
| `patient_spelling` | Letter-by-letter spelling retained from intake notes | `N I C O S A G E` |
| `appointment_date` | Long-form appointment date | `November 11, 2026` |
| `appointment_time` | Local clinic display time with timezone suffix | `9:20 AM PT` |
| `department` | Scheduling department or specialty | `Primary Care` |
| `status` | Current administrative status | `confirmed` |

## Validation Notes

- Appointment identifiers must match the `APT-####-###` pattern before export.
- Patient spelling values are stored as uppercase letters separated by single spaces.
- Date values are stored in long-form English month format.
- Time values include `AM PT` or `PM PT` and are not converted to UTC in patient-facing templates.
- Ledger rows may be reconciled against provider availability, eligibility status, and reminder delivery status.

## Operational Ownership

| Area | Owner group | Artifact |
|---|---|---|
| Intake spelling review | Front Office Admin | `data/patient-name-spellings.md` |
| Appointment ID validation | Scheduling Operations | `tools/validate-appointment-id.py` |
| Reminder export | Patient Communications | `templates/confirmation-sms.md` |
| Calendar exceptions | Clinic Administration | `config/clinic-hours.yml` |
| Daily ledger export | Reporting Operations | `data/appointment-ledger-q4-2026.csv` |
