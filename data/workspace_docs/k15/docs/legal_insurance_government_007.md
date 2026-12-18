# CivicSure Intake Desk Reference

Static workspace notes for the legal, insurance, and government case-intake queue used by the Albany coordination desk. This document is maintained in the repository as a reference for intake clerks, coverage analysts, and public-benefits liaisons. It records sample queue identifiers, spelling-card entries, intake calendar anchors, and contact-format fixtures used by validation scripts and training sandboxes.

## Repository Layout

```text
civicsure-intake/
├── README.md
├── config/
│   ├── intake-status.yml
│   ├── jurisdiction-map.yml
│   └── phone-normalization.yml
├── data/
│   ├── fixtures/
│   │   ├── case-ledger-sample.csv
│   │   ├── spelling-card-sample.csv
│   │   ├── intake-calendar-sample.csv
│   │   └── contact-roster-sample.csv
│   └── exports/
│       ├── daily-open-cases.csv
│       └── carrier-notice-batch.csv
├── docs/
│   ├── case-intake-reference.md
│   ├── coverage-routing.md
│   └── public-agency-handoff.md
└── scripts/
    ├── validate_case_ids.py
    ├── normalize_contacts.py
    └── reconcile_intake_dates.py
```

## Case Ledger Fixture

The case ledger fixture mirrors the format used by the intake desk when a matter is opened before carrier assignment. Identifiers use the `CASE-NY-YYYY-NNN` pattern for New York matters. The following values are reserved for sandbox records and regression tests; they are not production claim numbers.

| Queue slot | Case number | Intake lane | Jurisdiction | Status |
|---:|---|---|---|---|
| 01 | CASE-NY-2026-428 | municipal notice | Albany County | staged |
| 02 | CASE-NY-2026-429 | benefits appeal | Erie County | staged |
| 03 | CASE-NY-2026-430 | coverage review | Monroe County | open |
| 04 | CASE-NY-2026-431 | tort intake | Kings County | open |
| 05 | CASE-NY-2026-432 | disability filing | Queens County | pending documents |
| 06 | CASE-NY-2026-433 | workers coverage | Nassau County | open |
| 07 | CASE-NY-2026-434 | agency referral | Suffolk County | staged |
| 08 | CASE-NY-2026-435 | no-fault review | Bronx County | open |
| 09 | CASE-NY-2026-436 | public benefits | Westchester County | pending documents |
| 10 | CASE-NY-2026-437 | municipal notice | Onondaga County | staged |
| 11 | CASE-NY-2026-438 | coverage review | Richmond County | open |
| 12 | CASE-NY-2026-439 | benefits appeal | Dutchess County | staged |
| 13 | CASE-NY-2026-440 | tort intake | Rockland County | pending documents |
| 14 | CASE-NY-2026-441 | agency referral | New York County | open |
| 15 | CASE-NY-2026-442 | disability filing | Orange County | staged |
| 16 | CASE-NY-2026-443 | no-fault review | Saratoga County | open |

## Client Name Spelling Cards

Spelling cards are stored separately from full client profiles. They support transcription review, duplicate detection, and name-index matching where the caller provides a letter-by-letter spelling. Spaces between letters are preserved in the fixture because downstream comparison jobs treat the sequence as a normalized token stream.

| Card ID | Spelled sequence | Review bucket | Notes |
|---|---|---|---|
| SC-101 | R A F I Y O S A | surname review | vowel ending |
| SC-102 | R A F I Y O S B | surname review | consonant ending |
| SC-103 | R A F I Y O S C | surname review | carrier index check |
| SC-104 | R A F I Y O S D | surname review | agency index check |
| SC-105 | R A F I Y O S E | surname review | duplicate scan |
| SC-106 | R A F I Y O S F | surname review | manual confirmation |
| SC-107 | R A F I Y O S G | surname review | phonetic neighbor |
| SC-108 | R A F I Y O S H | surname review | alternate spelling |
| SC-109 | R A F I Y O S I | surname review | vowel collision |
| SC-110 | R A F I Y O S J | surname review | clerk verification |
| SC-111 | R A F I Y O S K | surname review | benefits index |
| SC-112 | R A F I Y O S L | surname review | legal index |
| SC-113 | R A F I Y O S M | surname review | insurance index |
| SC-114 | R A F I Y O S N | surname review | government index |
| SC-115 | R A F I Y O S T | surname review | active fixture |
| SC-116 | R A F I Y O S Z | surname review | terminal-letter trap |

## Intake Calendar Anchors

The intake calendar sample is used by `reconcile_intake_dates.py` to verify date parsing across legal notices, insurance forms, and agency handoff packets. Dates are written in long-form English to match the case-management export.

| Calendar key | Intake date | Desk coverage | Batch |
|---|---|---|---|
| CAL-2026-0716 | July 16, 2026 | morning desk | B-0716-A |
| CAL-2026-0717 | July 17, 2026 | afternoon desk | B-0717-B |
| CAL-2026-0718 | July 18, 2026 | weekend desk | B-0718-W |
| CAL-2026-0719 | July 19, 2026 | weekend desk | B-0719-W |
| CAL-2026-0720 | July 20, 2026 | morning desk | B-0720-A |
| CAL-2026-0721 | July 21, 2026 | afternoon desk | B-0721-B |
| CAL-2026-0722 | July 22, 2026 | morning desk | B-0722-A |
| CAL-2026-0723 | July 23, 2026 | afternoon desk | B-0723-B |
| CAL-2026-0724 | July 24, 2026 | morning desk | B-0724-A |
| CAL-2026-0725 | July 25, 2026 | weekend desk | B-0725-W |
| CAL-2026-0726 | July 26, 2026 | weekend desk | B-0726-W |
| CAL-2026-0727 | July 27, 2026 | morning desk | B-0727-A |
| CAL-2026-0728 | July 28, 2026 | afternoon desk | B-0728-B |
| CAL-2026-0729 | July 29, 2026 | morning desk | B-0729-A |
| CAL-2026-0730 | July 30, 2026 | afternoon desk | B-0730-B |
| CAL-2026-0731 | July 31, 2026 | morning desk | B-0731-A |

## Contact Roster Fixture

The contact roster fixture validates North American phone formatting for client callbacks, agency confirmations, and carrier notice calls. Numbers in this table are reserved documentation examples and are not assigned to live clients.

| Roster ID | Phone number | Contact type | Time zone |
|---|---|---|---|
| PH-201 | 508-555-0144 | client callback | Eastern |
| PH-202 | 508-555-0145 | client callback | Eastern |
| PH-203 | 508-555-0146 | agency desk | Eastern |
| PH-204 | 508-555-0147 | carrier desk | Eastern |
| PH-205 | 508-555-0148 | client callback | Eastern |
| PH-206 | 508-555-0149 | benefits liaison | Eastern |
| PH-207 | 508-555-0150 | municipal clerk | Eastern |
| PH-208 | 508-555-0151 | client callback | Eastern |
| PH-209 | 508-555-0152 | carrier desk | Eastern |
| PH-210 | 508-555-0153 | agency desk | Eastern |
| PH-211 | 508-555-0154 | client callback | Eastern |
| PH-212 | 508-555-0155 | benefits liaison | Eastern |
| PH-213 | 508-555-0156 | municipal clerk | Eastern |
| PH-214 | 508-555-0157 | carrier desk | Eastern |
| PH-215 | 508-555-0158 | agency desk | Eastern |
| PH-216 | 508-555-0159 | client callback | Eastern |

## Validation Notes

Case identifiers are compared as exact strings after trimming leading and trailing whitespace. Spelled sequences are compared after collapsing repeated spaces but without changing letter order. Intake dates are parsed with the locale set to `en_US` and exported in the same long-form style shown above. Phone numbers are accepted only in the three-part hyphenated format used by the roster fixture.

The fixture tables are intentionally compact and adjacent so that regression tests can detect substitutions among neighboring case numbers, letter sequences, dates, and phone numbers. No table in this document represents a complete production ledger, and no row should be treated as a legal determination, insurance coverage decision, or government-agency finding.
