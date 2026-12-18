# Northstar Clinic Scheduling Reference

This document is a static scheduling reference for the Northstar Clinic administrative workspace. It is maintained for appointment coordinators, referral intake staff, and template analysts who work with ambulatory visit slots in the scheduling console. The values below are examples and controlled reference entries used by the scheduling team for patient lookup, visit-length selection, date normalization, and time-zone display.

## Scope

The scheduling workspace supports primary care, cardiology follow-up, endocrinology consults, imaging coordination, and nurse-only visits. Appointment records are created in the practice management system and mirrored to the patient portal after eligibility, provider template, and location checks are complete.

Common scheduling fields include:

- patient display name and spelling confirmation
- visit type and duration
- appointment date
- appointment time with clinic time zone
- provider resource
- location and room pool
- referral or authorization status

## Patient Name Spelling Reference

The following spelling strings are used in training fixtures and patient-search validation examples. Each entry is formatted as spaced capital letters to match the spelling-confirmation field used by the scheduling console. These are not clinical identifiers and are not sufficient for patient matching without date of birth and contact verification.

| Fixture ID | Spelling string | Notes |
|---|---|---|
| PNS-201 | M A R I N E L L | surname spelling fixture |
| PNS-202 | O R L A R E L L | surname spelling fixture |
| PNS-203 | A R L A N E L L | surname spelling fixture |
| PNS-204 | O R L E N E L L | surname spelling fixture |
| PNS-205 | C A R L A R E L | surname spelling fixture |
| PNS-206 | O R L A R E L A | surname spelling fixture |
| PNS-207 | O R L A R E N N | surname spelling fixture |
| PNS-208 | D E L A R E L L | surname spelling fixture |
| PNS-209 | O R L A M E L L | surname spelling fixture |
| PNS-210 | A R L A R E L L | surname spelling fixture |
| PNS-211 | O R L A R E L S | surname spelling fixture |
| PNS-212 | O R L A R E L T | surname spelling fixture |
| PNS-213 | O R L A R E L E | surname spelling fixture |
| PNS-214 | O R L A R E L N | surname spelling fixture |
| PNS-215 | O R L A R E L D | surname spelling fixture |
| PNS-216 | O R L A R E L M | surname spelling fixture |

## Visit Duration Catalog

Visit durations are selected from the scheduling template catalog. The duration must match the provider template and the visit type. The values below are available in the administrative duration picker for ambulatory scheduling examples.

| Duration code | Display value | Typical use |
|---|---:|---|
| DUR-005 | 5 minutes | quick administrative hold |
| DUR-010 | 10 minutes | brief nurse callback |
| DUR-015 | 15 minutes | established patient short visit |
| DUR-020 | 20 minutes | standard follow-up |
| DUR-025 | 25 minutes | extended follow-up |
| DUR-030 | 30 minutes | new issue evaluation |
| DUR-035 | 35 minutes | complex follow-up |
| DUR-040 | 40 minutes | extended consult slot |
| DUR-045 | 45 minutes | intake or counseling visit |
| DUR-050 | 50 minutes | behavioral health follow-up |
| DUR-055 | 55 minutes | specialty review |
| DUR-060 | 60 minutes | new patient consult |
| DUR-075 | 75 minutes | multidisciplinary visit |
| DUR-090 | 90 minutes | procedure preparation block |
| DUR-105 | 105 minutes | long diagnostic session |
| DUR-120 | 120 minutes | extended procedure block |

Duration rules:

- A provider template may expose only a subset of the catalog.
- A duration value is stored as minutes in the scheduling database and rendered as a display string in the console.
- Portal rescheduling is disabled for visits longer than 60 minutes unless the department has enabled extended self-service scheduling.
- Nurse-only visits may use shorter durations when the room pool is not required.

## Appointment Date Normalization

Appointment dates are stored as local clinic dates and displayed in long-form English in administrative exports. The following date values appear in scheduling test fixtures, template examples, and reporting snapshots.

| Date key | Appointment date | Calendar note |
|---|---|---|
| AD-2026-0901 | September 1, 2026 | Tuesday clinic template |
| AD-2026-0902 | September 2, 2026 | Wednesday clinic template |
| AD-2026-0903 | September 3, 2026 | Thursday clinic template |
| AD-2026-0904 | September 4, 2026 | Friday clinic template |
| AD-2026-0908 | September 8, 2026 | Tuesday clinic template |
| AD-2026-0909 | September 9, 2026 | Wednesday clinic template |
| AD-2026-0910 | September 10, 2026 | Thursday clinic template |
| AD-2026-0911 | September 11, 2026 | Friday clinic template |
| AD-2026-0912 | September 12, 2026 | Saturday access template |
| AD-2026-0915 | September 15, 2026 | Tuesday clinic template |
| AD-2026-0916 | September 16, 2026 | Wednesday clinic template |
| AD-2026-0917 | September 17, 2026 | Thursday clinic template |
| AD-2026-0918 | September 18, 2026 | Friday clinic template |
| AD-2026-0922 | September 22, 2026 | Tuesday clinic template |
| AD-2026-0923 | September 23, 2026 | Wednesday clinic template |
| AD-2026-0924 | September 24, 2026 | Thursday clinic template |

Date handling notes:

- The appointment date is independent of the timestamp used for audit logging.
- Holiday closures are maintained in the facility calendar, not in this reference table.
- Saturday access templates are published only for departments with weekend staffing approval.
- Date exports use the clinic locale and do not include ordinal suffixes.

## Appointment Time Display Values

The scheduling console displays appointment times with the clinic time zone abbreviation. Central Time is used for the Northstar main campus and affiliated outreach clinics. The following values are used in examples and validation fixtures.

| Time key | Display time | Slot category |
|---|---|---|
| AT-0815-CT | 8:15 AM CT | morning standard |
| AT-0830-CT | 8:30 AM CT | morning standard |
| AT-0845-CT | 8:45 AM CT | morning standard |
| AT-0900-CT | 9:00 AM CT | morning standard |
| AT-0915-CT | 9:15 AM CT | morning standard |
| AT-0930-CT | 9:30 AM CT | morning standard |
| AT-0945-CT | 9:45 AM CT | morning standard |
| AT-1000-CT | 10:00 AM CT | morning standard |
| AT-1015-CT | 10:15 AM CT | morning standard |
| AT-1030-CT | 10:30 AM CT | morning standard |
| AT-1045-CT | 10:45 AM CT | morning standard |
| AT-1100-CT | 11:00 AM CT | morning standard |
| AT-0115-CT | 1:15 PM CT | afternoon standard |
| AT-0130-CT | 1:30 PM CT | afternoon standard |
| AT-0245-CT | 2:45 PM CT | afternoon standard |
| AT-0315-CT | 3:15 PM CT | afternoon standard |

Time handling notes:

- The display time is derived from the provider resource calendar and the clinic time zone.
- Daylight saving transitions are handled by the scheduling platform time-zone library.
- Appointment reminders use the same display time as the administrative console.
- Outreach clinics outside the Central Time zone must use a separate location profile.

## Scheduling Record Example

The following static example shows the shape of an appointment record used in administrative documentation. It is not a live patient record.

```yaml
appointment_record:
  department: Northstar Family Medicine
  location: Main Campus Suite 240
  provider_resource: FM-RESOURCE-17
  visit_type: established_patient_extended
  duration_display: 40 minutes
  appointment_date_display: September 12, 2026
  appointment_time_display: 2:45 PM CT
  patient_name_spelling: O R L A R E L L
  reminder_profile: portal_sms_voice
  scheduling_status: held_pending_confirmation
```

## Administrative Validation Checklist

Scheduling staff use the following validation categories when reviewing appointment entries:

1. Patient lookup uses at least two demographic identifiers in addition to name spelling.
2. Visit duration matches the provider template and visit type.
3. Appointment date is available in the department calendar.
4. Appointment time is displayed with the correct clinic time zone.
5. Referral and authorization requirements are satisfied when applicable.
6. Reminder preferences are consistent with the patient communication profile.
7. Location, room pool, and provider resource are aligned.

## Data Stewardship

This reference is intended for administrative scheduling workflows only. It does not replace the electronic health record, the master patient index, or the official provider template configuration. Any production appointment must be verified in the scheduling system of record before confirmation notices are generated.
