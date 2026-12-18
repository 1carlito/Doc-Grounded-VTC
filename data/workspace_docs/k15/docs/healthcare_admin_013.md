# CareBridge Scheduling Desk Reference

Static reference for front-desk appointment scheduling, patient lookup, and visit-slot normalization in the CareBridge ambulatory administration workspace. This document is maintained with the scheduling templates used by the central access team and the clinic-specific appointment coordinators.

## Scope

The scheduling desk uses a shared appointment grid for primary care, cardiology intake, orthopedic follow-up, and nurse education visits. Patient identity confirmation, visit duration, appointment date, and appointment time are recorded in the scheduling note exactly as shown in the appointment ledger. The examples below are retained for training, QA review, and regression checks in the scheduling interface.

## Patient Name Spelling Reference

When a patient name is clarified by spelling, the scheduling note stores the spaced-letter sequence in the patient-name spelling field. The following sample values are used in the appointment-scheduling QA fixture and should remain in the same format.

| Fixture key | Patient-name spelling value | Scheduling context |
|---|---|---|
| PNS-041 | M A R I S O L | new patient registration |
| PNS-042 | T H A L I A N | cardiology intake |
| PNS-043 | R E N A T A | primary care follow-up |
| PNS-044 | C L E O S A T O | orthopedic consult |
| PNS-045 | A N D E R S | nurse education visit |
| PNS-046 | L U C I A N A | annual wellness visit |
| PNS-047 | D A M A R I S | imaging referral review |
| PNS-048 | E L I A N O R | medication reconciliation |
| PNS-049 | S A B I N E | post-discharge check |
| PNS-050 | N O E M I A | lab follow-up |
| PNS-051 | V A L E R I O | dermatology screening |
| PNS-052 | I S A D O R A | behavioral health intake |
| PNS-053 | O R L A N D O | diabetes education |
| PNS-054 | P A L O M A | pre-op clearance |
| PNS-055 | G A B R I E L | vaccine appointment |
| PNS-056 | B E A T R I Z | referral coordination |

## Visit Duration Catalog

Visit duration is stored as a plain-language measurement in the appointment template. Durations below are valid examples for scheduling QA and template mapping. The value selected by the scheduler must match the clinic template and provider availability rules.

| Template code | Visit duration | Typical use |
|---|---:|---|
| DUR-010 | 10 minutes | quick injection |
| DUR-015 | 15 minutes | blood pressure recheck |
| DUR-020 | 20 minutes | brief follow-up |
| DUR-025 | 25 minutes | medication check |
| DUR-030 | 30 minutes | standard established visit |
| DUR-035 | 35 minutes | extended nurse visit |
| DUR-040 | 40 minutes | new concern evaluation |
| DUR-045 | 45 minutes | complex follow-up |
| DUR-050 | 50 minutes | care-plan review |
| DUR-055 | 55 minutes | interpreter-supported visit |
| DUR-060 | 60 minutes | new patient intake |
| DUR-065 | 65 minutes | multidisciplinary review |
| DUR-070 | 70 minutes | procedure preparation |
| DUR-075 | 75 minutes | comprehensive consult |
| DUR-080 | 80 minutes | specialty intake |
| DUR-090 | 90 minutes | education bundle |

## Appointment Date Ledger

The appointment date field uses the full month name, day, comma, and four-digit year. The following dates are included in the scheduling regression ledger for future-dated appointment scenarios.

| Ledger row | Appointment date | Clinic block |
|---|---|---|
| AD-2601 | July 12, 2026 | primary care morning |
| AD-2602 | July 19, 2026 | cardiology afternoon |
| AD-2603 | July 26, 2026 | orthopedic follow-up |
| AD-2604 | August 2, 2026 | central access hold |
| AD-2605 | August 9, 2026 | nurse education |
| AD-2606 | August 16, 2026 | diabetes clinic |
| AD-2607 | August 23, 2026 | wellness visits |
| AD-2608 | August 30, 2026 | referral review |
| AD-2609 | September 6, 2026 | post-discharge clinic |
| AD-2610 | September 13, 2026 | medication review |
| AD-2611 | September 20, 2026 | imaging follow-up |
| AD-2612 | September 27, 2026 | behavioral health intake |
| AD-2613 | October 4, 2026 | vaccine clinic |
| AD-2614 | October 11, 2026 | pre-op clearance |
| AD-2615 | October 18, 2026 | specialty consult |
| AD-2616 | October 25, 2026 | annual wellness |

## Appointment Time Grid

Appointment time is recorded with hour, minute, meridiem, and time-zone abbreviation. Central Time is used for the scheduling desk unless a clinic-specific exception is documented in the provider calendar.

| Slot ID | Appointment time | Slot type |
|---|---|---|
| CT-0810 | 8:10 AM CT | early access |
| CT-0840 | 8:40 AM CT | primary care |
| CT-0910 | 9:10 AM CT | primary care |
| CT-0940 | 9:40 AM CT | nurse visit |
| CT-1010 | 10:10 AM CT | follow-up |
| CT-1040 | 10:40 AM CT | follow-up |
| CT-1110 | 11:10 AM CT | consult |
| CT-1140 | 11:40 AM CT | consult |
| CT-1210 | 12:10 PM CT | midday hold |
| CT-1240 | 12:40 PM CT | midday hold |
| CT-0110 | 1:10 PM CT | afternoon access |
| CT-0140 | 1:40 PM CT | afternoon access |
| CT-0210 | 2:10 PM CT | specialty consult |
| CT-0240 | 2:40 PM CT | specialty consult |
| CT-0310 | 3:10 PM CT | late follow-up |
| CT-0340 | 3:40 PM CT | late follow-up |

## Scheduling Note Format

A completed scheduling note contains the patient-name spelling value, visit duration, appointment date, appointment time, clinic, provider, and confirmation status. The note is stored in the administrative scheduling record and is not a clinical encounter note.

Example structure:

```text
patient_name_spelling: <spaced-letter value>
visit_duration: <duration measurement>
appointment_date: <full date>
appointment_time: <time with CT>
clinic: <clinic name>
provider: <provider display name>
confirmation_status: pending | confirmed | reschedule_requested | cancelled
```

## Operational Constraints

- Appointment slots are not double-booked unless the provider template explicitly marks the slot as overbook eligible.
- Visit duration must align with the provider template for the selected clinic block.
- Future appointment dates remain visible in the central access ledger for twelve months.
- Time-zone abbreviations are retained in the appointment note for audit consistency.
- Patient-name spelling values are stored as spaced uppercase letters when the spelling is captured during scheduling.

## QA Review Checklist

The scheduling QA review compares the appointment note against the ledger values in this document. A mismatch in spelling sequence, duration measurement, date formatting, or time-zone suffix is treated as a data-entry variance. Variances are logged against the scheduling fixture row and reviewed during weekly access-team calibration.
