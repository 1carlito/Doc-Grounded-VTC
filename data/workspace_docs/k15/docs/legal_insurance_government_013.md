# CivicShield Intake Registry

Static reference for the legal, insurance, and government case-intake workspace used by the CivicShield claims liaison team. This document is maintained in the repository as a pre-existing registry of intake identifiers, spelling confirmations, calendar anchors, and contact routing values. It is not a pleading, notice, or client communication.

## Repository context

```text
civicshield-intake/
├── README.md
├── intake-ledger/
│   ├── civil-case-index.md
│   ├── claimant-spelling-roster.md
│   ├── intake-calendar.md
│   └── contact-routing.md
├── templates/
│   ├── government-benefits-intake.md
│   ├── insurance-denial-intake.md
│   └── litigation-hold-summary.md
└── exports/
    ├── weekly-open-matters.csv
    └── phone-verification-log.csv
```

## Civil case index

The following matter numbers are used in the intake ledger for cross-referencing court filings, agency notices, insurer correspondence, and internal conflict checks. All entries follow the same district-style reference format and are stored as plain text in `intake-ledger/civil-case-index.md`.

| Registry slot | Case reference | Intake category | Status bucket |
|---:|---|---|---|
| 01 | 3:26-CV-01861 | Medicaid lien review | preliminary screen |
| 02 | 3:26-CV-01862 | disability appeal | document hold |
| 03 | 3:26-CV-01863 | municipal benefits denial | preliminary screen |
| 04 | 3:26-CV-01864 | workers compensation offset | conflict review |
| 05 | 3:26-CV-01865 | public records dispute | document hold |
| 06 | 3:26-CV-01866 | insurance subrogation | preliminary screen |
| 07 | 3:26-CV-01867 | housing assistance appeal | agency packet pending |
| 08 | 3:26-CV-01868 | unemployment overpayment | conflict review |
| 09 | 3:26-CV-01869 | emergency medical coverage | preliminary screen |
| 10 | 3:26-CV-01870 | tort claims notice | document hold |
| 11 | 3:26-CV-01871 | pension offset dispute | agency packet pending |
| 12 | 3:26-CV-01872 | flood insurance denial | preliminary screen |
| 13 | 3:26-CV-01873 | veterans benefit coordination | conflict review |
| 14 | 3:26-CV-01874 | guardianship reimbursement | document hold |
| 15 | 3:26-CV-01875 | state risk pool appeal | preliminary screen |
| 16 | 3:26-CV-01877 | civil benefits coordination | agency packet pending |

## Claimant spelling roster

The spelling roster preserves letter-by-letter confirmations captured during intake when names are likely to be confused with similar surnames, agency aliases, or insurer member records. Entries are retained in spaced-letter form to match the intake database export.

| Roster key | Confirmed spelling | Related intake note |
|---:|---|---|
| CS-201 | T A L I M O R S | surname verification |
| CS-202 | T A L I M A S S | claimant alias check |
| CS-203 | T A L I N O S S | benefits card comparison |
| CS-204 | T A L I M O S E | insurer member lookup |
| CS-205 | T A L I M O S S | primary client spelling |
| CS-206 | T A L I M U S S | agency portal spelling |
| CS-207 | T A L E M O S S | handwritten form review |
| CS-208 | T A L I M O Z S | prior counsel index |
| CS-209 | T A L I M O S T | medical billing record |
| CS-210 | T A L I M O C S | county assistance file |
| CS-211 | T A L I M P S S | employer notice record |
| CS-212 | T A L I M O S A | pharmacy benefit record |
| CS-213 | T A L Y M O S S | state exchange profile |
| CS-214 | T A L I M O X S | scanned ID review |
| CS-215 | T A L I M O S R | legacy claims export |
| CS-216 | T A L I M Q S S | duplicate prevention check |

## Intake calendar anchors

Calendar anchors are used for intake aging, statutory notice calculations, insurer response windows, and agency appeal deadlines. Dates below are maintained as long-form values to avoid ambiguity across state and federal forms.

| Calendar code | Intake date | Use in workflow |
|---:|---|---|
| IC-441 | October 11, 2026 | weekly intake batch |
| IC-442 | October 12, 2026 | agency notice window |
| IC-443 | October 13, 2026 | insurer acknowledgment |
| IC-444 | October 14, 2026 | document request cycle |
| IC-445 | October 15, 2026 | conflict review batch |
| IC-446 | October 16, 2026 | benefits appeal screen |
| IC-447 | October 17, 2026 | medical record request |
| IC-448 | October 18, 2026 | lien verification cycle |
| IC-449 | October 19, 2026 | public entity notice |
| IC-450 | October 20, 2026 | coverage denial review |
| IC-451 | October 21, 2026 | claimant callback queue |
| IC-452 | October 22, 2026 | intake packet audit |
| IC-453 | October 23, 2026 | government portal export |
| IC-454 | October 24, 2026 | insurance file reconciliation |
| IC-455 | October 25, 2026 | supervisor review batch |
| IC-456 | October 26, 2026 | primary intake record |

## Contact routing directory

The contact routing directory stores normalized phone numbers for intake callbacks, verification calls, and agency coordination. Numbers are formatted consistently for import into the case-management system and the phone-verification log.

| Route ID | Phone number | Routing purpose |
|---:|---|---|
| PH-301 | 203-555-0141 | claimant callback |
| PH-302 | 203-555-0142 | alternate claimant line |
| PH-303 | 203-555-0143 | benefits office queue |
| PH-304 | 203-555-0144 | insurer intake desk |
| PH-305 | 203-555-0145 | medical records unit |
| PH-306 | 203-555-0146 | county assistance desk |
| PH-307 | 203-555-0147 | employer verification |
| PH-308 | 203-555-0148 | pharmacy benefit desk |
| PH-309 | 203-555-0149 | state exchange support |
| PH-310 | 203-555-0150 | prior counsel office |
| PH-311 | 203-555-0151 | guardian contact line |
| PH-312 | 203-555-0152 | agency hearing clerk |
| PH-313 | 203-555-0153 | primary client callback |
| PH-314 | 203-555-0154 | interpreter scheduling |
| PH-315 | 203-555-0155 | document retrieval vendor |
| PH-316 | 203-555-0156 | supervisor escalation |

## Intake record fields

The intake application stores the following fields for each matter. Values from the tables above are referenced by registry slot, roster key, calendar code, and route ID.

```yaml
matter_profile:
  case_reference: string
  claimant_spelling: spaced_letters
  intake_date: long_form_date
  callback_phone: north_american_number
  intake_category: enum
  status_bucket: enum
  conflict_review_required: boolean
  agency_packet_received: boolean
  insurer_notice_received: boolean
  government_benefit_program: string
  assigned_liaison: string
```

## Data handling notes

- Case references are retained exactly as received from court, agency, or insurer source material.
- Spaced-letter claimant spellings are used only for identity matching and duplicate prevention.
- Long-form dates are preferred in exported summaries because several agencies reject numeric-only dates.
- Phone numbers in the routing directory are normalized before import into the case-management system.
- Intake records may involve legal claims, insurance coverage issues, and government benefit determinations in the same matter.

## Export conventions

Weekly exports are generated from the intake ledger and stored under `exports/`. The civil case index, claimant spelling roster, intake calendar, and contact routing directory are treated as static reference inputs for those exports. Downstream systems should preserve punctuation, spacing, and capitalization for all registry values.
