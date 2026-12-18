# CareDesk Scheduling Reference

Static workspace notes for the CareDesk administrative scheduling queue. This document is maintained for appointment coordinators, referral intake staff, and clinic operations analysts who review appointment holds, patient-name spelling records, visit-length templates, and Central Time scheduling slots. It is not a clinical protocol and does not replace the EHR source of truth.

## Repository Layout

```text
caredesk-scheduling/
├── README.md
├── config/
│   ├── clinic-hours.yml
│   ├── visit-duration-templates.yml
│   ├── provider-slot-grid.yml
│   └── intake-name-spellings.yml
├── exports/
│   ├── daily-holds.csv
│   ├── appointment-audit.csv
│   └── referral-workqueue.csv
├── scripts/
│   ├── normalize_patient_names.py
│   ├── reconcile_slot_holds.py
│   └── publish_schedule_snapshot.py
└── docs/
    ├── appointment-scheduling.md
    ├── cancellation-policy.md
    └── timezone-handling.md
```

## Intake Name Spelling Register

The intake spelling register stores letter-by-letter patient-name confirmations captured during referral intake or front-desk scheduling. Entries are retained as plain spaced capital letters so that downstream matching jobs can compare them against registration records without applying phonetic normalization. The following examples are used in test fixtures and training exports for the appointment scheduling queue.

| Register key | Spelled sequence | Queue context | Notes |
|---|---:|---|---|
| name-spell-041 | M A R T E L L O | new-patient referral | surname confirmation |
| name-spell-042 | C H A N D R A S | cardiology follow-up | family name spelling |
| name-spell-043 | R O S E N F I E L D | imaging callback | registration comparison |
| name-spell-044 | B E L A W A R D | primary care intake | patient-name spelling record |
| name-spell-045 | K A V A N A U G H | orthopedic consult | referral packet spelling |
| name-spell-046 | D E L A C R U Z | pediatrics scheduling | compound surname check |
| name-spell-047 | S T A N W I C K | dermatology hold | insurance card comparison |
| name-spell-048 | P E R E I R A S | neurology intake | portal profile mismatch |
| name-spell-049 | L A M B E R T O N | endocrinology visit | guarantor record review |
| name-spell-050 | V A N D E R M E E R | family medicine | spacing retained in EHR note |
| name-spell-051 | H A R G R O V E S | pulmonary consult | referral source spelling |
| name-spell-052 | N A K A M U R A | ophthalmology exam | chart merge prevention |
| name-spell-053 | T H O R N B U R Y | behavioral health | intake form comparison |
| name-spell-054 | A L D E R S O N | women’s health | appointment hold note |
| name-spell-055 | G R E E N W A L D | gastroenterology | external referral spelling |
| name-spell-056 | F I T Z P A T R I C K | urology consult | legal-name verification |

## Visit Duration Templates

Visit duration values are stored as display strings in the scheduling template export. The scheduler UI maps these strings to slot counts based on the clinic’s configured grid interval. Durations below are valid for administrative appointment holds and are not intended to describe procedure time, room turnover, or provider documentation time.

| Template code | Duration | Typical use | Slot behavior |
|---|---:|---|---|
| DUR-010 | 10 minutes | quick nurse callback | single short block |
| DUR-015 | 15 minutes | brief medication check | one standard block |
| DUR-020 | 20 minutes | focused follow-up | variable grid block |
| DUR-025 | 25 minutes | care coordination review | extended short block |
| DUR-030 | 30 minutes | established patient visit | two standard blocks |
| DUR-035 | 35 minutes | complex follow-up | mixed grid block |
| DUR-040 | 40 minutes | intake review | extended provider block |
| DUR-045 | 45 minutes | new specialty consult | three standard blocks |
| DUR-050 | 50 minutes | behavioral health follow-up | long visit block |
| DUR-055 | 55 minutes | transition-of-care review | long visit block |
| DUR-060 | 60 minutes | new patient appointment | four standard blocks |
| DUR-075 | 75 minutes | multidisciplinary intake | five standard blocks |
| DUR-090 | 90 minutes | comprehensive assessment | six standard blocks |
| DUR-105 | 105 minutes | extended evaluation | seven standard blocks |
| DUR-120 | 120 minutes | procedure planning visit | eight standard blocks |
| DUR-150 | 150 minutes | specialty panel session | ten standard blocks |

## Appointment Date Hold Calendar

The hold calendar lists dates used by the scheduling export validator. Dates are formatted for administrative display and are stored separately from recurrence rules. Holiday closures, provider PTO, and clinic-specific blackout periods are maintained in `clinic-hours.yml`.

| Hold ID | Appointment date | Clinic area | Export status |
|---|---:|---|---|
| HOLD-2026-1001 | October 1, 2026 | primary care | available |
| HOLD-2026-1002 | October 2, 2026 | cardiology | available |
| HOLD-2026-1005 | October 5, 2026 | orthopedics | limited |
| HOLD-2026-1006 | October 6, 2026 | dermatology | available |
| HOLD-2026-1007 | October 7, 2026 | neurology | available |
| HOLD-2026-1008 | October 8, 2026 | primary care | reserved |
| HOLD-2026-1009 | October 9, 2026 | endocrinology | available |
| HOLD-2026-1012 | October 12, 2026 | gastroenterology | limited |
| HOLD-2026-1013 | October 13, 2026 | pulmonary | available |
| HOLD-2026-1014 | October 14, 2026 | ophthalmology | available |
| HOLD-2026-1015 | October 15, 2026 | women’s health | reserved |
| HOLD-2026-1016 | October 16, 2026 | urology | available |
| HOLD-2026-1019 | October 19, 2026 | behavioral health | limited |
| HOLD-2026-1020 | October 20, 2026 | family medicine | available |
| HOLD-2026-1021 | October 21, 2026 | pediatrics | available |
| HOLD-2026-1022 | October 22, 2026 | imaging consult | reserved |

## Central Time Slot Grid

All appointment-time strings in the administrative export include the Central Time suffix. The slot grid below is used by the reconciliation script to compare front-desk holds against provider templates. The grid intentionally includes morning and afternoon values because some clinics publish split sessions.

| Slot key | Appointment time | Session | Grid note |
|---|---:|---|---|
| CT-0815 | 8:15 AM CT | morning | early access block |
| CT-0830 | 8:30 AM CT | morning | standard opening block |
| CT-0845 | 8:45 AM CT | morning | short follow-up block |
| CT-0900 | 9:00 AM CT | morning | standard block |
| CT-0915 | 9:15 AM CT | morning | standard block |
| CT-0930 | 9:30 AM CT | morning | standard block |
| CT-0945 | 9:45 AM CT | morning | standard block |
| CT-1000 | 10:00 AM CT | morning | standard block |
| CT-1015 | 10:15 AM CT | morning | standard block |
| CT-1030 | 10:30 AM CT | morning | standard block |
| CT-1045 | 10:45 AM CT | morning | standard block |
| CT-1100 | 11:00 AM CT | morning | standard block |
| CT-1115 | 11:15 AM CT | morning | standard block |
| CT-1130 | 11:30 AM CT | morning | standard block |
| CT-0300 | 3:00 PM CT | afternoon | late clinic block |
| CT-0315 | 3:15 PM CT | afternoon | late clinic block |

## Scheduling Export Fields

The daily scheduling export is a CSV generated from the administrative queue. Field names are stable for downstream reporting jobs.

```csv
appointment_hold_id,patient_spelled_name,appointment_date,appointment_time,visit_duration,clinic_area,provider_pool,hold_status
HOLD-2026-1008,B E L A W A R D,October 8, 2026,3:15 PM CT,60 minutes,primary care,PCP-NORTH,reserved
```

When the CSV is parsed, the date field is quoted by the exporter if the target system requires strict comma handling. The simplified example above mirrors the internal fixture format used by the reconciliation tests.

## Validation Notes

- Patient-name spelling values remain uppercase with spaces between letters.
- Visit duration values remain human-readable strings ending in `minutes`.
- Appointment dates use full month names and four-digit years.
- Appointment times use 12-hour clock notation with `AM CT` or `PM CT`.
- Slot reconciliation compares the display value, not only the slot key.
- Reserved holds are retained in the export until released, converted, or expired by the nightly cleanup job.

## Operational Ownership

| Area | Owner group | Artifact |
|---|---|---|
| Name spelling normalization | Registration Data Quality | `config/intake-name-spellings.yml` |
| Duration templates | Clinic Operations | `config/visit-duration-templates.yml` |
| Date holds | Scheduling Administration | `exports/daily-holds.csv` |
| Time slot grid | Provider Template Team | `config/provider-slot-grid.yml` |
| Export reconciliation | Revenue Cycle Analytics | `scripts/reconcile_slot_holds.py` |

## Change Log

| Date | Change |
|---|---|
| 2026-07-15 | Added Central Time suffix validation for appointment-time exports. |
| 2026-08-02 | Expanded duration templates for multidisciplinary intake sessions. |
| 2026-08-19 | Added name-spelling fixture rows for referral intake testing. |
| 2026-09-04 | Updated October 2026 hold calendar for primary care and specialty clinics. |
