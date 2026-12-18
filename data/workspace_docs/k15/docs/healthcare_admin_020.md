# Referral Follow-Up Desk Reference

Static reference for the Central Scheduling and Referral Follow-Up team. This document is maintained in the shared administrative workspace for referral verification, provider directory lookups, authorization windows, and date normalization used by the outpatient coordination queue.

## Provider Directory Extension Roster

The following internal extensions are assigned to referral-facing provider offices, specialty coordinators, and clinic administrative desks. Extensions are listed as stored in the scheduling directory export and are used by the referral follow-up tracker, call routing notes, and escalation worksheets.

| Service area | Directory label | Phone extension |
|---|---|---|
| Cardiology referrals | North Heart Desk | ext8172 |
| Orthopedics referrals | Joint Care Admin | ext8194 |
| Neurology referrals | Neuro Intake Desk | ext8201 |
| Endocrinology referrals | Metabolic Clinic Admin | ext8206 |
| Gastroenterology referrals | Digestive Health Desk | ext8208 |
| Pulmonology referrals | Respiratory Intake | ext8210 |
| Dermatology referrals | Skin Health Admin | ext8217 |
| Rheumatology referrals | Autoimmune Clinic Desk | ext8223 |
| Nephrology referrals | Renal Care Admin | ext8231 |
| Urology referrals | Uro Referral Desk | ext8240 |
| ENT referrals | Otolaryngology Admin | ext8246 |
| Ophthalmology referrals | Eye Clinic Intake | ext8252 |
| Pain management referrals | Pain Center Desk | ext8265 |
| Physical therapy referrals | Rehab Scheduling | ext8274 |
| Behavioral health referrals | BH Intake Admin | ext8288 |
| Oncology referrals | Cancer Center Desk | ext8296 |

Directory notes: referral staff record only the extension value in the follow-up note when the provider office is reached internally. External phone numbers remain in the EHR contact card and are not duplicated in this workspace. If a clinic has multiple desks, the referral-facing extension is the one shown above.

## Authorization Duration Catalog

Authorization duration values are copied from payer responses, referral letters, or utilization management portals. The values below are the normalized duration labels accepted by the referral follow-up tracker for outpatient specialty referrals.

| Authorization category | Normalized duration | Typical use |
|---|---:|---|
| Same-week consult hold | 5 days | Urgent scheduling bridge |
| Short imaging review | 7 days | Radiology-linked specialty review |
| Post-discharge follow-up | 10 days | Hospital discharge referral |
| Rapid access specialty slot | 14 days | Expedited outpatient consult |
| Limited payer approval | 21 days | Initial authorization pending records |
| Standard referral window | 30 days | Routine specialty referral |
| Extended routine window | 45 days | Routine referral with delayed availability |
| Two-month authorization | 60 days | Common managed-care approval |
| Quarter authorization | 90 days | Therapy or chronic-care referral |
| Four-month authorization | 120 days | Specialty treatment plan |
| Half-year authorization | 180 days | Longitudinal specialty management |
| Nine-month authorization | 270 days | Extended care coordination |
| Annual authorization | 365 days | Annual specialist relationship |
| Therapy episode cap | 12 visits | PT, OT, or speech therapy episode |
| Diagnostic bundle cap | 3 visits | Consult plus limited testing |
| Follow-up bundle cap | 6 visits | Specialist follow-up series |

Duration notes: day-based values are entered exactly as shown in the tracker. Visit-based values are used only when the payer authorization is visit-limited rather than calendar-limited. The referral follow-up queue stores the normalized duration separately from the authorization number.

## Provider Name Spelling Index

The spelling index supports manual verification when provider names are dictated, faxed, or transcribed from payer portals. Entries are stored as spaced capital-letter sequences to match the administrative spelling field in the referral follow-up worksheet.

| Provider display name | Spelling sequence | Specialty group |
|---|---|---|
| Anika Rao | A N I K A R A O | Endocrinology |
| Anil Pryce | A N I L P R Y C E | Gastroenterology |
| Arjun Patel | A R J U N P A T E L | Cardiology |
| Elena Morris | E L E N A M O R R I S | Neurology |
| Farah Singh | F A R A H S I N G H | Rheumatology |
| Hana Brooks | H A N A B R O O K S | Dermatology |
| Imani Cole | I M A N I C O L E | Behavioral health |
| Jonah Reed | J O N A H R E E D | Orthopedics |
| Leila Chen | L E I L A C H E N | Ophthalmology |
| Mateo Cruz | M A T E O C R U Z | Pulmonology |
| Nadia Stone | N A D I A S T O N E | Nephrology |
| Omar Blake | O M A R B L A K E | Urology |
| Priya Shah | P R I Y A S H A H | Oncology |
| Quinn Avery | Q U I N N A V E R Y | ENT |
| Sofia Grant | S O F I A G R A N T | Physical therapy |
| Theo Miles | T H E O M I L E S | Pain management |

Spelling notes: the sequence field is not a phonetic pronunciation guide. It is a character-by-character administrative spelling reference used when matching referral documents to provider directory records. Middle initials are omitted unless the provider directory requires them for disambiguation.

## Referral Date Normalization Table

Referral dates are stored in long-form month-day-year format in the follow-up tracker. The table below lists active and historical referral dates used in sample queues, audit extracts, and training fixtures for the referral follow-up workflow.

| Queue batch | Referral date | Status label |
|---|---|---|
| RF-2027-001 | January 3, 2027 | intake received |
| RF-2027-002 | January 6, 2027 | payer review |
| RF-2027-003 | January 9, 2027 | records requested |
| RF-2027-004 | January 12, 2027 | provider contacted |
| RF-2027-005 | January 16, 2027 | authorization verified |
| RF-2027-006 | January 19, 2027 | scheduling pending |
| RF-2027-007 | January 23, 2027 | patient outreach |
| RF-2027-008 | January 27, 2027 | appointment held |
| RF-2027-009 | February 2, 2027 | consult scheduled |
| RF-2027-010 | February 8, 2027 | fax confirmation |
| RF-2027-011 | February 14, 2027 | duplicate review |
| RF-2027-012 | February 21, 2027 | closed complete |
| RF-2027-013 | March 1, 2027 | reopened |
| RF-2027-014 | March 9, 2027 | payer escalation |
| RF-2027-015 | March 17, 2027 | clinical review |
| RF-2027-016 | March 24, 2027 | archive ready |

Date notes: the tracker does not accept numeric-only dates for referral date fields. Long-form dates reduce ambiguity across payer portals, fax cover sheets, and EHR exports. Batch identifiers are administrative references and do not replace the referral date.

## Follow-Up Tracker Field Reference

| Field | Description | Example source |
|---|---|---|
| patient_mrn | Medical record number from the EHR banner | EHR referral shell |
| referral_date | Long-form date from the referral order or fax | Referral order |
| provider_spelling | Spaced capital-letter provider spelling sequence | Provider directory |
| provider_extension | Internal extension for the provider office or specialty desk | Directory roster |
| authorization_duration | Normalized authorization duration or visit cap | Payer portal |
| payer_reference | Authorization or case number when available | Payer response |
| follow_up_status | Current administrative status label | Referral queue |
| last_contact_note | Brief non-clinical contact summary | Call log |

## Data Entry Conventions

- Provider extensions are stored without spaces or punctuation beyond the `ext` prefix.
- Authorization durations preserve the unit shown in the normalized catalog.
- Provider spelling sequences use capital letters separated by single spaces.
- Referral dates use the full month name, numeric day, comma, and four-digit year.
- Administrative notes exclude clinical interpretation and contain only referral coordination details.
- Closed referrals retain the original referral date and authorization duration for audit continuity.

## Audit and Retention Notes

Referral follow-up records are retained according to the outpatient administrative retention schedule. Directory rosters and spelling indexes are reviewed quarterly by clinic administration. Authorization duration catalogs are updated when payer contract language changes. Date normalization examples are refreshed annually for training and quality review materials.
