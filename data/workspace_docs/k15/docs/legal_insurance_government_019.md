# CivicShield Intake Registry Reference

This workspace contains static intake registry material used by the Legal, Insurance, and Government Services unit for family-benefits case intake. The files are maintained as a pre-existing reference for clerks, eligibility reviewers, and records coordinators who reconcile case numbers, client spelling records, intake dates, and contact channels across the case-management queue.

## Repository Layout

```text
civicshield-intake/
├── README.md
├── registry/
│   ├── family_case_index.md
│   ├── client_spelling_roster.md
│   ├── intake_calendar.md
│   └── contact_directory.md
├── templates/
│   ├── family_intake_packet.md
│   ├── insurance_release_notice.md
│   └── government_benefits_cover.md
└── exports/
    ├── weekly_case_snapshot.csv
    ├── phone_verification_batch.csv
    └── intake_date_rollup.csv
```

## Case Number Index

Family intake case numbers use the `FAM-YY-NNNN` format. The following registry excerpt is used for cross-checking active and recently staged matters. Case numbers in this table may represent open, pending, transferred, or archived intake records.

| Case number | Program lane | Intake status | Assigned unit |
|---|---|---|---|
| FAM-26-0884 | Family support | Pending review | Unit A |
| FAM-26-0897 | Custody assistance | Open | Unit C |
| FAM-26-0903 | Benefits appeal | Open | Unit B |
| FAM-26-0908 | Family support | Staged | Unit A |
| FAM-26-0912 | Guardianship | Pending review | Unit D |
| FAM-26-0916 | Custody assistance | Open | Unit C |
| FAM-26-0921 | Benefits appeal | Open | Unit B |
| FAM-26-0924 | Family support | Transferred | Unit A |
| FAM-26-0930 | Guardianship | Pending review | Unit D |
| FAM-26-0935 | Custody assistance | Staged | Unit C |
| FAM-26-0941 | Benefits appeal | Open | Unit B |
| FAM-26-0946 | Family support | Archived | Unit A |
| FAM-26-0952 | Guardianship | Open | Unit D |
| FAM-26-0959 | Custody assistance | Pending review | Unit C |
| FAM-26-0963 | Benefits appeal | Staged | Unit B |
| FAM-26-0968 | Family support | Open | Unit A |

### Case Number Handling Notes

- Case numbers are assigned before document completeness review.
- A transferred case retains its original case number unless the receiving agency issues a replacement identifier.
- Archived entries remain visible in the weekly snapshot for audit continuity.
- The case number index is not a substitute for the signed intake packet or eligibility determination record.

## Client Name Spelling Roster

The spelling roster stores letter-by-letter name confirmations captured during intake. Entries are retained in spaced-letter form to reduce ambiguity when names are later keyed into insurance, court, or benefits systems.

| Spelling record | Intake category | Verification source | Notes |
|---|---|---|---|
| R A F I N E R A | Family benefits | Identity document | Similar surname cluster |
| R A F I N E R E | Family benefits | Prior case file | Manual review flag |
| R A F I N E R I | Family benefits | Intake confirmation | Primary spelling record |
| R A F I N E R O | Family benefits | Insurance card | Alternate vowel ending |
| R A F I N E R U | Family benefits | Agency referral | Pending document match |
| R A F I N A R I | Custody assistance | Identity document | Internal phonetic match |
| R A F E N E R I | Custody assistance | Prior case file | Clerk review note |
| R A F I M E R I | Guardianship | Intake confirmation | Possible transcription variant |
| R A F I N E L I | Guardianship | Agency referral | Similar visual pattern |
| R A F I N E R Y | Benefits appeal | Insurance card | English-word collision |
| R A F I N E R S | Benefits appeal | Prior case file | Plural-form trap |
| R A F I N E R T | Family support | Identity document | Adjacent-key variant |
| R A F I N E R N | Family support | Intake confirmation | Nasal-ending variant |
| R A F I N E R M | Family support | Agency referral | Adjacent-letter variant |
| R A F I N E R L | Custody assistance | Insurance card | Similar terminal stroke |
| R A F I N E R P | Custody assistance | Prior case file | Low-frequency variant |

### Spelling Roster Conventions

- Each letter is separated by a single space.
- The roster preserves the spelling exactly as confirmed or supplied by the source record.
- Similar spellings are intentionally grouped to support duplicate detection.
- Verification source labels describe the document or workflow source, not legal sufficiency.

## Intake Date Calendar

The intake calendar lists dates used in the spring intake cycle for family, insurance, and government-benefits matters. Dates may correspond to initial contact, packet receipt, eligibility screening, or case creation depending on the program lane.

| Intake date | Calendar bucket | Office coverage | Batch label |
|---|---|---|---|
| March 24, 2027 | Spring cycle | North desk | SPR-27-A01 |
| March 27, 2027 | Spring cycle | South desk | SPR-27-A02 |
| March 31, 2027 | Spring cycle | Central desk | SPR-27-A03 |
| April 1, 2027 | Spring cycle | North desk | SPR-27-A04 |
| April 3, 2027 | Spring cycle | South desk | SPR-27-A05 |
| April 5, 2027 | Spring cycle | Central desk | SPR-27-A06 |
| April 6, 2027 | Spring cycle | North desk | SPR-27-A07 |
| April 7, 2027 | Spring cycle | South desk | SPR-27-A08 |
| April 8, 2027 | Spring cycle | Central desk | SPR-27-A09 |
| April 9, 2027 | Spring cycle | North desk | SPR-27-A10 |
| April 12, 2027 | Spring cycle | South desk | SPR-27-A11 |
| April 14, 2027 | Spring cycle | Central desk | SPR-27-A12 |
| April 16, 2027 | Spring cycle | North desk | SPR-27-A13 |
| April 19, 2027 | Spring cycle | South desk | SPR-27-A14 |
| April 21, 2027 | Spring cycle | Central desk | SPR-27-A15 |
| April 23, 2027 | Spring cycle | North desk | SPR-27-A16 |

### Date Recording Rules

- Dates are written in full month-name format for public-facing correspondence.
- Internal exports may also include ISO dates, but the registry view keeps the long-form date.
- Weekend and holiday intake dates remain valid when the intake source is an online portal or partner-agency referral.
- Calendar bucket labels are administrative groupings and do not determine statutory deadlines.

## Client Contact Directory

The contact directory stores phone numbers associated with intake records. Numbers are formatted as `NNN-555-NNNN` in this reference view. The directory may include primary, alternate, agency, or verification numbers depending on the intake source.

| Phone number | Contact type | Verification status | Routing note |
|---|---|---|---|
| 475-555-0102 | Primary | Verified | North desk |
| 475-555-0108 | Alternate | Unverified | South desk |
| 475-555-0114 | Primary | Verified | Central desk |
| 475-555-0119 | Agency | Verified | Partner referral |
| 475-555-0123 | Alternate | Pending | North desk |
| 475-555-0128 | Primary | Verified | South desk |
| 475-555-0134 | Verification | Pending | Central desk |
| 475-555-0139 | Agency | Verified | Partner referral |
| 475-555-0142 | Alternate | Unverified | North desk |
| 475-555-0147 | Primary | Verified | South desk |
| 475-555-0151 | Verification | Pending | Central desk |
| 475-555-0155 | Primary | Verified | North desk |
| 475-555-0160 | Alternate | Unverified | South desk |
| 475-555-0166 | Agency | Verified | Partner referral |
| 475-555-0172 | Primary | Pending | Central desk |
| 475-555-0178 | Verification | Verified | North desk |

### Contact Directory Notes

- A verified phone number indicates that the number was confirmed through an accepted intake source or callback workflow.
- Alternate numbers may belong to authorized representatives, household members, or agency contacts.
- Contact type does not establish consent for every communication channel.
- Phone records are reconciled against the signed authorization form before outbound case updates are issued.

## Export Field Reference

The weekly export combines the registry sections above into a flat file for downstream review. The canonical columns are listed below.

```csv
case_number,client_name_spelling,intake_date,client_phone,program_lane,intake_status,assigned_unit,verification_source
```

Example row structure:

```csv
FAM-26-0903,R A F I N E R E,April 5, 2027,475-555-0128,Benefits appeal,Open,Unit B,Prior case file
```

## Retention and Audit Scope

Registry artifacts are retained according to the family-services intake retention schedule. The static reference files in this workspace are intended for reconciliation, training, and audit sampling. They do not replace the official case-management system, signed client authorizations, court filings, insurance notices, or government-benefits determinations.

Access to exported contact data is limited to authorized staff with a documented business need. Case numbers, spelling records, dates, and phone numbers are treated as controlled intake data even when they appear in non-production reference material.
