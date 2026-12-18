# Referral Follow-Up Desk Reference

Repository: `care-admin-referrals`  
Audience: referral coordinators, authorization specialists, and clinic administrative leads  
Scope: outpatient specialty referrals, payer authorization tracking, provider callback routing, and documentation standards for follow-up queues.

This document is a static reference for the referral follow-up workspace. It consolidates phone routing, authorization duration labels, and provider-name spelling entries used by the scheduling and referral teams. It is maintained alongside the referral queue templates and is intended to match the values configured in the practice management system.

## Workspace Layout

```text
care-admin-referrals/
├── README.md
├── docs/
│   ├── referral-follow-up.md
│   ├── payer-duration-reference.md
│   ├── provider-directory-spellings.md
│   └── callback-routing.md
├── templates/
│   ├── referral-note.md
│   ├── authorization-summary.md
│   ├── provider-callback-log.md
│   └── patient-contact-attempt.md
└── exports/
    ├── weekly-open-referrals.csv
    ├── pending-auth-aging.csv
    └── provider-response-times.csv
```

## Referral Follow-Up Statuses

Referral records use the following administrative statuses. These labels are used in queue filters, daily huddles, and payer follow-up notes.

| Status | Use case | Owner |
|---|---|---|
| `new_referral_received` | Referral entered but not yet reviewed for completeness | Intake coordinator |
| `clinical_records_needed` | Missing chart notes, imaging, labs, or prior treatment documentation | Referral coordinator |
| `payer_auth_pending` | Authorization request submitted and awaiting payer response | Authorization specialist |
| `provider_review_pending` | Specialist office has referral but has not accepted or scheduled | Referral coordinator |
| `patient_contact_pending` | Referral accepted and patient outreach not completed | Scheduling team |
| `appointment_scheduled` | Appointment date confirmed with receiving office or patient | Scheduling team |
| `closed_no_response` | Referral closed after documented outreach attempts | Referral lead |
| `closed_completed` | Referral visit completed or consult note received | Referral lead |

## Provider Callback Extensions

The following internal extensions are used for provider-office callback routing. Entries are grouped for the referral follow-up desk and adjacent specialty support pods. Extension values are stored without spaces in the routing table.

| Extension | Desk label | Typical use |
|---|---|---|
| `ext492` | Cardiology referral desk | Echo and stress-test referral follow-up |
| `ext497` | Neurology referral desk | EEG, migraine clinic, and movement-disorder referrals |
| `ext501` | Orthopedics referral desk | Joint, spine, and sports medicine referrals |
| `ext503` | Gastroenterology referral desk | Colonoscopy and hepatology referral follow-up |
| `ext505` | Endocrinology referral desk | Diabetes, thyroid, and metabolic referrals |
| `ext508` | Pulmonology referral desk | Sleep study and pulmonary function referral follow-up |
| `ext512` | Dermatology referral desk | Biopsy, rash, and lesion referral follow-up |
| `ext516` | Rheumatology referral desk | Autoimmune and infusion referral coordination |
| `ext519` | Nephrology referral desk | CKD, dialysis access, and renal consult referrals |
| `ext523` | Ophthalmology referral desk | Retina, glaucoma, and diabetic eye referrals |
| `ext527` | ENT referral desk | Audiology, sinus, and voice clinic referrals |
| `ext531` | Urology referral desk | Stone clinic and prostate referral follow-up |
| `ext536` | Oncology referral desk | Hematology and oncology intake coordination |
| `ext540` | Pain management referral desk | Procedure authorization and consult scheduling |
| `ext544` | Physical therapy referral desk | Therapy plan-of-care and visit authorization follow-up |
| `ext548` | Behavioral health referral desk | Psychiatry and counseling referral coordination |

### Callback Note Format

```text
[date] [time] outbound/inbound call with [office/contact]
reason: referral status, authorization status, records request, scheduling confirmation
result: left message, spoke with staff, fax resent, appointment confirmed, auth updated
next follow-up date: [date]
initials: [staff initials]
```

## Authorization Duration Reference

Authorization duration values are normalized in referral notes so that payer approvals can be compared consistently. The duration should reflect the payer approval window, not the expected appointment interval. When a payer gives both a date range and a visit count, both are recorded in the authorization summary template.

| Duration label | Common payer context | Referral note usage |
|---|---|---|
| `14 days` | Urgent imaging or expedited specialist review | Short-window approval requiring immediate scheduling |
| `21 days` | Post-discharge specialty follow-up | Transitional-care referral authorization |
| `30 days` | Standard single-consult approval | One-time consult or initial evaluation |
| `45 days` | Limited therapy or diagnostic workup | Short course with narrow scheduling window |
| `60 days` | Common specialty consult approval | Initial consult plus limited follow-up |
| `75 days` | Payer-specific extended consult window | Used when approval letter lists nonstandard span |
| `90 days` | Standard quarterly authorization | Common for specialty consults and therapy plans |
| `120 days` | Extended diagnostic or procedural window | Used for staged testing or delayed availability |
| `150 days` | Multi-step specialty workup | Used when payer allows longer completion period |
| `180 days` | Semiannual authorization | Common for chronic specialty management |
| `210 days` | Extended care-management approval | Used for payer programs with longer review cycles |
| `240 days` | Long-window therapy authorization | Used when visits are spread across multiple months |
| `270 days` | Specialty program authorization | Used for complex care pathways |
| `300 days` | Payer exception approval | Used only when approval letter confirms span |
| `330 days` | Near-annual authorization | Used for long-cycle specialty follow-up |
| `365 days` | Annual authorization | Used for yearly specialist management approvals |

### Authorization Summary Template

```text
payer:
authorization number:
approved service:
approved visits:
authorized duration:
start date:
end date:
source document:
entered by:
```

## Provider Name Spelling Directory

The referral team maintains spelling strings for provider names that are frequently clarified during calls with outside offices. These entries are used in callback logs, fax cover sheets, and provider-directory reconciliation notes. The spelling sequence is stored as separated capital letters to reduce ambiguity in manual transcription.

| Spelling sequence | Directory display name | Specialty or office context |
|---|---|---|
| `A L V A R E Z` | Alvarez | Cardiology group |
| `B E N T O N` | Benton | Orthopedic clinic |
| `C H E N W E I` | Chenwei | Neurology office |
| `D E L A C R U Z` | Delacruz | Gastroenterology practice |
| `E S T R A D A` | Estrada | Pulmonology clinic |
| `F A R O U Q` | Farouq | Nephrology group |
| `G R I M A L D I` | Grimaldi | Dermatology office |
| `H A R T W E L L` | Hartwell | Rheumatology clinic |
| `K I R A B E X` | Kirabex | Endocrinology referral contact |
| `L A N S B U R Y` | Lansbury | ENT practice |
| `M O R I Y A M A` | Moriyama | Ophthalmology group |
| `N A V A R R O` | Navarro | Urology clinic |
| `O S T E R L I N G` | Osterling | Oncology office |
| `P E T R O V A` | Petrova | Pain management clinic |
| `R A M I R E Z` | Ramirez | Physical therapy network |
| `S H A H I D` | Shahid | Behavioral health office |

## Documentation Standards

Referral follow-up notes should include the administrative reason for contact, the office or payer contacted, the outcome, and the next follow-up date when applicable. Notes should avoid unsupported clinical interpretation and should not alter diagnosis wording from the ordering provider. If a receiving office requests additional clinical records, the note should identify the requested document type and the transmission method.

### Acceptable Follow-Up Outcomes

| Outcome | Description |
|---|---|
| `left_voicemail` | Message left with provider office, payer, or patient |
| `spoke_with_staff` | Direct conversation with office or payer representative |
| `fax_confirmed` | Fax transmission confirmed by report or receiving office |
| `records_requested` | Additional records requested by receiving office or payer |
| `auth_updated` | Authorization number, duration, or visit count updated |
| `appointment_confirmed` | Appointment date and location confirmed |
| `unable_to_reach` | Contact attempt unsuccessful with no message left |
| `closed_per_policy` | Referral closed according to documented follow-up policy |

## Queue Review Cadence

| Queue | Review frequency | Escalation threshold |
|---|---:|---:|
| New referrals | Daily | 2 business days without intake review |
| Missing records | Daily | 3 business days without document request completion |
| Payer authorization pending | Daily | 5 business days without payer response |
| Provider review pending | Every other business day | 7 business days without receiving-office update |
| Patient contact pending | Daily | 3 documented outreach attempts |
| Scheduled awaiting consult note | Weekly | 10 business days after appointment date |

## Audit Notes

All referral follow-up entries are subject to periodic audit for completeness, timeliness, and consistency with payer documentation. The audit sample includes open referrals, recently closed referrals, and referrals with authorization changes. Callback extensions, authorization duration labels, and provider spelling sequences should match the reference tables in this document when entered into structured fields or administrative notes.
