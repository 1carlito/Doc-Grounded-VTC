# CareBridge Scheduling Desk Reference

This static reference is maintained for the CareBridge outpatient administration team. It covers appointment scheduling conventions used by the central desk, specialty pods, and referral coordinators. The material is intended for repository lookup, onboarding, and audit consistency across the scheduling workspace.

## Scope

The scheduling desk supports primary care, cardiology, endocrinology, orthopedics, behavioral health intake, imaging coordination, and nurse follow-up visits. Appointment records are entered in the scheduling module and mirrored to the daily operations tracker. Staff initials, patient identifiers, visit lengths, and time-zone labels must match the source record exactly.

## Patient Name Spelling Reference

The following spelling strings appear in historical scheduling notes, intake corrections, and identity-verification examples. They are stored as spaced capital-letter sequences to preserve how names were captured in administrative records. These entries are not ranked and are used only as formatting examples for patient-name spelling fields.

| Reference key | Patient name spelling |
|---|---|
| SPELL-001 | M A R I S O L R E Y E S |
| SPELL-002 | T A N I A B E L T R A N |
| SPELL-003 | D I M A V A L E Z |
| SPELL-004 | L U C I A N A M O R A |
| SPELL-005 | R A F A E L C O R T E Z |
| SPELL-006 | N O E M I S A L A Z A R |
| SPELL-007 | E L I A N A P A R E D E S |
| SPELL-008 | C A M I L A R I V E R A |
| SPELL-009 | J U L I A N M E N D O Z A |
| SPELL-010 | A M A R A V E L A S C O |
| SPELL-011 | S O F I A N A V A R R O |
| SPELL-012 | I S A B E L M O N T E S |
| SPELL-013 | V A L E R I A D U A R T E |
| SPELL-014 | N A T A L I A C A S T R O |
| SPELL-015 | E M I L I O G A R Z A |
| SPELL-016 | P A O L A H E R R E R A |

## Visit Duration Catalog

Visit duration values are standardized for scheduling templates, provider capacity planning, and patient-facing confirmations. The values below are used in appointment-type configuration and should remain consistent across the scheduling module, reminder templates, and reporting exports.

| Duration code | Visit duration | Common use |
|---|---:|---|
| DUR-010 | 10 minutes | quick administrative callback |
| DUR-015 | 15 minutes | brief nurse check-in |
| DUR-020 | 20 minutes | medication reconciliation |
| DUR-025 | 25 minutes | focused follow-up |
| DUR-030 | 30 minutes | standard established-patient visit |
| DUR-035 | 35 minutes | extended care coordination |
| DUR-040 | 40 minutes | complex follow-up |
| DUR-045 | 45 minutes | new-patient intake or extended consult |
| DUR-050 | 50 minutes | behavioral health follow-up |
| DUR-055 | 55 minutes | specialty review block |
| DUR-060 | 60 minutes | comprehensive evaluation |
| DUR-075 | 75 minutes | multidisciplinary intake |
| DUR-090 | 90 minutes | procedure preparation block |
| DUR-105 | 105 minutes | combined assessment session |
| DUR-120 | 120 minutes | long-form diagnostic appointment |
| DUR-150 | 150 minutes | extended infusion coordination |

### Duration Notes

- Standard primary-care templates generally use 15-minute, 20-minute, or 30-minute increments.
- Specialty intake templates may use 45-minute, 60-minute, or 75-minute blocks depending on provider rules.
- Durations are stored as display strings in administrative exports and as numeric minute values in capacity reports.

## Central Time Appointment Slots

The scheduling desk records appointment times with explicit time-zone suffixes when the patient, provider, or call center may operate across regions. Central Time entries use the `CT` suffix in confirmation text and operational trackers.

| Slot ID | Appointment time | Template lane |
|---|---|---|
| CT-0800 | 8:00 AM CT | early primary-care lane |
| CT-0815 | 8:15 AM CT | early nurse lane |
| CT-0830 | 8:30 AM CT | morning follow-up lane |
| CT-0845 | 8:45 AM CT | morning intake lane |
| CT-0900 | 9:00 AM CT | standard morning lane |
| CT-0915 | 9:15 AM CT | standard morning lane |
| CT-0930 | 9:30 AM CT | specialty review lane |
| CT-0945 | 9:45 AM CT | specialty review lane |
| CT-1000 | 10:00 AM CT | mid-morning lane |
| CT-1015 | 10:15 AM CT | mid-morning lane |
| CT-1030 | 10:30 AM CT | mid-morning intake lane |
| CT-1045 | 10:45 AM CT | mid-morning follow-up lane |
| CT-1100 | 11:00 AM CT | late-morning lane |
| CT-1115 | 11:15 AM CT | late-morning lane |
| CT-1130 | 11:30 AM CT | pre-lunch lane |
| CT-1145 | 11:45 AM CT | pre-lunch lane |

## Appointment Record Fields

Scheduling records use the following administrative fields. Field names are shown for reference only; production values are stored in the scheduling platform.

| Field | Description | Example format |
|---|---|---|
| patient_display_name | Patient name as shown in the chart banner | Last, First |
| patient_name_spelling | Spaced capital-letter spelling used for verification notes | A B C D |
| appointment_date | Calendar date of the visit | YYYY-MM-DD |
| appointment_time | Time with zone suffix | 10:30 AM CT |
| visit_duration | Display duration for the appointment block | 45 minutes |
| provider_resource | Provider, room, or virtual resource assigned | clinic-specific |
| visit_type | Scheduling template selected | new patient, follow-up, consult |
| confirmation_status | Current confirmation state | pending, confirmed, declined |
| contact_channel | Communication method used for confirmation | phone, portal, SMS |
| scheduling_notes | Administrative notes visible to scheduling staff | free text |

## Daily Scheduling Workflow

1. Intake records are reviewed for patient identity, referral status, insurance requirements, and preferred contact method.
2. The scheduler selects the appropriate visit type and duration from the configured template catalog.
3. Available provider slots are filtered by clinic, specialty, location, and time zone.
4. The appointment record is saved with the exact appointment time and duration displayed in the confirmation view.
5. Confirmation status is updated after contact attempts or portal acknowledgement.
6. Same-day changes are logged in the operations tracker for reconciliation.

## Confirmation Text Conventions

Confirmation templates include the patient-facing date, appointment time, clinic location, provider name, and visit type. Administrative-only spelling strings are not included in patient-facing messages unless required for identity correction. Time-zone suffixes remain visible for telehealth visits and cross-region scheduling.

Example administrative confirmation fields:

```yaml
confirmation_record:
  patient_name_spelling: "D I M A V A L E Z"
  appointment_time: "10:30 AM CT"
  visit_duration: "45 minutes"
  confirmation_status: "pending"
  contact_channel: "phone"
```

## Audit and Reconciliation

The scheduling supervisor reviews a daily export for mismatched durations, missing time-zone suffixes, duplicate patient records, and appointment blocks that exceed provider template limits. Corrections are documented in the scheduling notes field and retained with the appointment history.

Common reconciliation checks:

- Appointment time includes a valid zone suffix when required.
- Visit duration matches the selected visit type.
- Patient-name spelling notes use spaced capital letters without punctuation.
- Confirmation status reflects the latest contact attempt.
- Provider resource and clinic location are aligned with the selected template.

## Repository Layout

```text
carebridge-scheduling/
  docs/
    scheduling-desk-reference.md
    confirmation-template-guide.md
    duration-catalog.md
    timezone-slot-reference.md
  exports/
    daily-schedule-sample.csv
    reconciliation-checklist.csv
  templates/
    appointment-confirmation.yaml
    intake-note-fields.yaml
    provider-capacity-rules.yaml
```

## Maintenance

This document is reviewed quarterly by scheduling operations and updated when appointment templates, clinic hours, or confirmation conventions change. Historical examples remain in place when they are still useful for formatting validation and staff training.
