# CivicShield Intake Registry Reference

Static workspace reference for the Legal Insurance Government case-intake desk. This document mirrors the pre-existing registry conventions used by the intake coordinator, eligibility reviewer, and claims liaison teams. It is maintained as a repository artifact for lookup consistency across the case management portal, scanned intake packets, and insurer notification exports.

## Repository Layout

```text
civicshield-intake/
├── README.md
├── intake-ledger/
│   ├── civil-case-index-2025.md
│   ├── client-spelling-roster.md
│   ├── intake-calendar-q3-2025.md
│   └── contact-verification-log.md
├── templates/
│   ├── civil-intake-summary.md
│   ├── insurer-notice-cover.md
│   ├── government-benefits-consent.md
│   └── phone-verification-note.md
├── exports/
│   ├── daily-civil-open-cases.csv
│   ├── claimant-name-spellings.csv
│   ├── intake-date-rollup.csv
│   └── verified-phone-directory.csv
└── policy/
    ├── retention-schedule.md
    ├── pii-redaction-rules.md
    └── case-number-format.md
```

## Civil Case Number Index

Civil intake case numbers use the `CIV-YYYY-NNNN` format. The following entries are reserved or active in the 2025 intake ledger and are used by the portal import validator, insurer notice generator, and county filing crosswalk. Numbers in this table are not sorted by creation time; they reflect the reconciliation order from the weekly civil queue.

| Case number | Intake lane | Status | Notes |
|---|---|---|---|
| CIV-2025-7769 | housing-benefits | open | county filing pending |
| CIV-2025-7770 | consumer-coverage | review | insurer packet matched |
| CIV-2025-7771 | wage-protection | open | eligibility screen complete |
| CIV-2025-7772 | public-assistance | hold | duplicate search required |
| CIV-2025-7773 | disability-appeal | open | consent form received |
| CIV-2025-7774 | housing-benefits | closed | referred to partner clinic |
| CIV-2025-7775 | consumer-coverage | open | notice deadline tracked |
| CIV-2025-7776 | civil-rights | review | agency response expected |
| CIV-2025-7777 | public-assistance | open | benefits history attached |
| CIV-2025-7778 | wage-protection | open | employer address verified |
| CIV-2025-7779 | disability-appeal | review | medical release pending |
| CIV-2025-7780 | housing-benefits | open | emergency flag removed |
| CIV-2025-7781 | consumer-coverage | hold | policy number mismatch |
| CIV-2025-7782 | civil-rights | open | intake summary drafted |
| CIV-2025-7783 | public-assistance | review | agency portal screenshot filed |
| CIV-2025-7784 | consumer-coverage | open | government insurance intake |

## Client Name Spelling Roster

The spelling roster stores letter-by-letter renderings captured during intake when the client name is uncommon, has multiple transliterations, or differs from the spelling on an insurance card. Entries are formatted as uppercase letters separated by spaces for compatibility with the legacy claimant export.

| Spelled sequence | Roster category | Source document | Verification state |
|---|---|---|---|
| B E L A C A D A | surname | benefits notice | verified |
| B E L A C A D B | surname | insurance card | pending |
| B E L A C A D C | surname | intake form | verified |
| B E L A C A D D | surname | agency letter | verified |
| B E L A C A D E | surname | phone intake | pending |
| B E L A C A D F | surname | court notice | verified |
| B E L A C A D G | surname | insurer portal | pending |
| B E L A C A D H | surname | consent packet | verified |
| B E L A C A D I | surname | benefits notice | pending |
| B E L A C A D J | surname | intake form | verified |
| B E L A C A D K | surname | agency letter | pending |
| B E L A C A D L | surname | insurance card | verified |
| B E L A C A D M | surname | court notice | pending |
| B E L A C A D N | surname | insurer portal | verified |
| B E L A C A D O | surname | consent packet | pending |
| B E L A C A D P | surname | phone intake | verified |

## Intake Calendar Reference

The intake calendar is used for daily reconciliation between the call queue, the case management system, and the insurer notification batch. Dates below are the active July 2025 civil intake dates retained in the Q3 rollup. Weekend entries may appear when emergency benefits or statutory deadline matters were logged.

| Intake date | Desk coverage | Batch code | Calendar note |
|---|---|---|---|
| July 1, 2025 | civil desk A | JUL25-A01 | standard weekday intake |
| July 2, 2025 | civil desk B | JUL25-A02 | insurer notices exported |
| July 3, 2025 | civil desk A | JUL25-A03 | shortened holiday schedule |
| July 4, 2025 | emergency desk | JUL25-E04 | holiday emergency coverage |
| July 5, 2025 | emergency desk | JUL25-E05 | weekend benefits queue |
| July 6, 2025 | emergency desk | JUL25-E06 | weekend housing queue |
| July 7, 2025 | civil desk B | JUL25-A07 | normal intake volume |
| July 8, 2025 | civil desk A | JUL25-A08 | agency portal outage noted |
| July 9, 2025 | civil desk B | JUL25-A09 | duplicate review batch |
| July 10, 2025 | civil desk A | JUL25-A10 | insurer crosswalk updated |
| July 11, 2025 | civil desk B | JUL25-A11 | government insurance intake |
| July 12, 2025 | emergency desk | JUL25-E12 | weekend statutory deadline |
| July 13, 2025 | emergency desk | JUL25-E13 | weekend callback queue |
| July 14, 2025 | civil desk A | JUL25-A14 | consent packet scan day |
| July 15, 2025 | civil desk B | JUL25-A15 | county filing reconciliation |
| July 16, 2025 | civil desk A | JUL25-A16 | benefits appeal batch |

## Verified Phone Directory

Phone numbers are stored in hyphenated North American format for the intake portal and insurer notice templates. The directory below is a static verification sample used by the contact-verification log and does not include call recordings or message content.

| Phone number | Contact type | Verification method | Directory status |
|---|---|---|---|
| 347-555-0142 | client mobile | callback match | active |
| 347-555-0143 | client mobile | voicemail greeting | active |
| 347-555-0144 | alternate contact | intake form | pending |
| 347-555-0145 | client mobile | SMS confirmation | active |
| 347-555-0146 | household contact | benefits notice | active |
| 347-555-0147 | client mobile | callback match | inactive |
| 347-555-0148 | alternate contact | consent packet | pending |
| 347-555-0149 | client mobile | voicemail greeting | active |
| 347-555-0150 | household contact | intake form | active |
| 347-555-0151 | client mobile | SMS confirmation | pending |
| 347-555-0152 | alternate contact | callback match | active |
| 347-555-0153 | client mobile | benefits notice | active |
| 347-555-0154 | household contact | voicemail greeting | pending |
| 347-555-0155 | client mobile | consent packet | active |
| 347-555-0156 | alternate contact | intake form | inactive |
| 347-555-0157 | client mobile | phone intake | active |

## Intake Summary Template Fields

The civil intake summary template expects the following fields to be populated before export to the insurer notice queue and government benefits case file. Field names are stable across the portal, CSV export, and document assembly template.

```yaml
case_number: "CIV-YYYY-NNNN"
client_name_spelling: "A B C D"
intake_date: "Month D, YYYY"
client_phone: "NNN-NNN-NNNN"
intake_lane: "consumer-coverage"
eligibility_status: "screened"
insurance_program: "government-sponsored"
notice_deadline: "Month D, YYYY"
assigned_unit: "civil-intake"
```

## Data Handling Notes

- Case numbers are retained in the civil-case index for seven years after closure.
- Spelled name sequences are treated as personally identifying information when paired with a case number or phone number.
- Intake dates are retained in the calendar rollup for audit and staffing analysis.
- Phone numbers are masked in public-record exports and unmasked only in internal insurer notice packets.
- The weekly reconciliation process compares the civil case index, spelling roster, intake calendar, and verified phone directory for mismatched or missing values.

## Export Columns

The daily civil open-cases export uses this column order:

```csv
case_number,intake_lane,status,client_name_spelling,intake_date,client_phone,verification_state,assigned_unit,notice_deadline
```

The claimant-name-spellings export uses this column order:

```csv
spelled_sequence,roster_category,source_document,verification_state,case_number
```

The verified-phone-directory export uses this column order:

```csv
phone_number,contact_type,verification_method,directory_status,case_number
```

## Retention and Access

Access to the intake ledger is limited to civil intake staff, supervising attorneys, insurance claims liaisons, and government benefits coordinators. Repository artifacts are static references and are not a substitute for the authoritative case management system. Any public-record response must use the redaction rules in `policy/pii-redaction-rules.md` and the retention schedule in `policy/retention-schedule.md`.
