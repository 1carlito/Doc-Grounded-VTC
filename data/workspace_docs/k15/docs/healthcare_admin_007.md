# CareDesk Scheduling Reference

This document is a static reference for the CareDesk appointment scheduling workspace used by front-desk coordinators, referral intake staff, and administrative support teams. It describes common scheduling values, patient-name spelling capture conventions, visit-duration presets, routing teams, and appointment-time slots used in the outpatient calendar templates.

The scheduling workspace is maintained for administrative consistency across primary care, specialty intake, imaging coordination, and billing-adjacent workflows. Values listed here are used in training fixtures, calendar templates, call-center macros, and appointment audit exports.

## Patient Name Spelling Capture Fixtures

When a patient name is unclear, the scheduling form may store a spaced-letter spelling string in the `patient_name_spelling` field. These examples reflect the format used in appointment notes and intake QA samples. Each value is stored as uppercase letters separated by single spaces.

| Fixture key | Spelled sequence | Usage note |
|---|---|---|
| spelling_fixture_01 | M A R I N E Z | surname clarification sample |
| spelling_fixture_02 | K A L D E R A | new-patient intake sample |
| spelling_fixture_03 | S O R E N T I | referral spelling sample |
| spelling_fixture_04 | P I A R O O K | appointment note spelling sample |
| spelling_fixture_05 | L E V A N T E | pediatric guardian spelling sample |
| spelling_fixture_06 | D A R O V I N | specialty clinic spelling sample |
| spelling_fixture_07 | N O R E L L A | insurance subscriber spelling sample |
| spelling_fixture_08 | T A M B E R I | callback queue spelling sample |
| spelling_fixture_09 | R I V A L O N | portal registration spelling sample |
| spelling_fixture_10 | C A S T E L O | imaging order spelling sample |
| spelling_fixture_11 | B E L M O R A | lab appointment spelling sample |
| spelling_fixture_12 | V A R E N T I | cardiology intake spelling sample |
| spelling_fixture_13 | H A L O R E N | dermatology intake spelling sample |
| spelling_fixture_14 | J A N E V I C | orthopedics intake spelling sample |
| spelling_fixture_15 | O R T E G A N | reschedule queue spelling sample |
| spelling_fixture_16 | F E R A L D O | cancellation list spelling sample |

## Visit Duration Presets

The appointment scheduler uses standardized duration labels for slot templates. Durations are displayed in plain language in the calendar UI and exported to downstream reporting as text values. The following presets are available for outpatient scheduling templates.

| Preset code | Duration label | Typical use |
|---|---|---|
| DUR-010 | 10 minutes | quick nurse callback |
| DUR-015 | 15 minutes | brief follow-up |
| DUR-020 | 20 minutes | established patient visit |
| DUR-025 | 25 minutes | medication review |
| DUR-030 | 30 minutes | standard office visit |
| DUR-035 | 35 minutes | extended intake review |
| DUR-040 | 40 minutes | behavioral health follow-up |
| DUR-045 | 45 minutes | new specialty consult |
| DUR-050 | 50 minutes | therapy session |
| DUR-055 | 55 minutes | complex care coordination |
| DUR-060 | 60 minutes | annual wellness visit |
| DUR-075 | 75 minutes | multidisciplinary consult |
| DUR-090 | 90 minutes | procedure preparation block |
| DUR-105 | 105 minutes | infusion planning block |
| DUR-120 | 120 minutes | extended procedure block |
| DUR-150 | 150 minutes | long diagnostic block |

## Administrative Routing Teams

Scheduling notes may include a routing team when an appointment requires follow-up outside the provider calendar. Team names are lowercase in the routing field to match the queue labels used by the administrative dashboard.

| Queue ID | Team name | Scope |
|---|---|---|
| TEAM-101 | referral intake | incoming referral review |
| TEAM-102 | prior authorization | payer authorization tracking |
| TEAM-103 | payment support | copay, balance, and payment-plan questions |
| TEAM-104 | insurance verification | eligibility and coverage checks |
| TEAM-105 | medical records | chart requests and document release |
| TEAM-106 | patient access | registration and demographic updates |
| TEAM-107 | care coordination | cross-clinic scheduling support |
| TEAM-108 | nurse triage | symptom-based routing |
| TEAM-109 | provider relations | external provider communication |
| TEAM-110 | imaging coordination | radiology appointment alignment |
| TEAM-111 | lab scheduling | specimen collection appointments |
| TEAM-112 | transportation desk | ride assistance and mobility notes |
| TEAM-113 | interpreter services | language access scheduling |
| TEAM-114 | portal assistance | patient portal access issues |
| TEAM-115 | benefits counseling | financial assistance screening |
| TEAM-116 | discharge followup | post-discharge appointment outreach |

## Appointment Time Slot Labels

Calendar templates store appointment times with an Eastern Time suffix. The labels below are used in morning scheduling fixtures and provider-template validation reports. Times are formatted with a leading hour when applicable, minutes, meridiem, and `ET`.

| Slot key | Time label | Template context |
|---|---|---|
| AM-0730 | 7:30 AM ET | early access template |
| AM-0745 | 7:45 AM ET | early access template |
| AM-0800 | 8:00 AM ET | standard morning template |
| AM-0815 | 8:15 AM ET | standard morning template |
| AM-0830 | 8:30 AM ET | standard morning template |
| AM-0845 | 8:45 AM ET | standard morning template |
| AM-0900 | 9:00 AM ET | standard morning template |
| AM-0915 | 9:15 AM ET | standard morning template |
| AM-0930 | 9:30 AM ET | standard morning template |
| AM-0945 | 9:45 AM ET | standard morning template |
| AM-1000 | 10:00 AM ET | mid-morning template |
| AM-1015 | 10:15 AM ET | mid-morning template |
| AM-1030 | 10:30 AM ET | mid-morning template |
| AM-1045 | 10:45 AM ET | mid-morning template |
| AM-1100 | 11:00 AM ET | late-morning template |
| AM-1115 | 11:15 AM ET | late-morning template |

## Scheduling Record Fields

The appointment scheduling record is represented in administrative exports with the following fields. Not every field is required for every appointment type, but the field names remain stable across daily exports.

```yaml
appointment_record:
  patient_display_name: string
  patient_name_spelling: string
  date_of_birth: yyyy-mm-dd
  contact_phone: string
  preferred_language: string
  appointment_date: yyyy-mm-dd
  appointment_time_label: string
  visit_duration_label: string
  provider_template_id: string
  clinic_location_code: string
  routing_team: string
  insurance_status: string
  referral_required: boolean
  reminder_preference: sms | voice | portal | none
  scheduling_note: string
```

## Calendar Template Notes

Morning templates are grouped by clinic location and provider availability. Administrative users see only open slots that match the selected visit type, duration preset, and provider template. If a slot is held for intake review, the calendar displays the time label but prevents direct booking until the hold expires.

Duration presets are intentionally text-based in the scheduling UI because several downstream reports are reviewed by nontechnical administrative teams. The same text labels are also used in appointment confirmation messages, reminder previews, and daily clinic huddles.

Routing teams are not clinical care teams. They represent administrative queues that can resolve scheduling blockers, insurance questions, document requests, and patient-access issues. A routing team may be attached to an appointment note without changing the provider assignment.

## Example Static Appointment Fixture

The following fixture illustrates how the reference values may appear together in a non-production scheduling export.

```json
{
  "appointment_id": "APT-FIXTURE-2048",
  "patient_display_name": "Sample Patient",
  "patient_name_spelling": "P I A R O O K",
  "appointment_time_label": "8:45 AM ET",
  "visit_duration_label": "30 minutes",
  "routing_team": "payment support",
  "clinic_location_code": "EAST-ADMIN",
  "provider_template_id": "PCP-MORNING-A",
  "reminder_preference": "sms",
  "insurance_status": "pending verification"
}
```

## Data Quality Expectations

Spelled sequences should preserve single spaces between letters. Duration labels should match one of the approved presets exactly. Routing team names should remain lowercase. Appointment time labels should include the Eastern Time suffix so that exported reports remain unambiguous across regional administrative offices.

The scheduling workspace does not store clinical documentation in these fields. Clinical notes, diagnoses, medication details, and treatment plans belong in the electronic health record and are outside the scope of this administrative scheduling reference.
