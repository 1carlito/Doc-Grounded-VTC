# CivicShield Intake Registry Reference

This repository contains static intake registry materials used by the Legal, Insurance, and Government Services unit for civil matter triage, coverage screening, and agency notice tracking. The files in this workspace are maintained as reference artifacts for case intake coordinators, claims liaisons, and records staff. They are not a substitute for the official court docket, carrier claim system, or agency portal.

## Repository Layout

```text
civicshield-intake/
├── README.md
├── intake-ledger/
│   ├── civil-case-index.md
│   ├── client-name-spellings.md
│   └── intake-calendar.md
├── templates/
│   ├── coverage-screen.md
│   ├── government-notice.md
│   └── representation-check.md
├── exports/
│   ├── weekly-open-matters.csv
│   └── carrier-routing.csv
└── retention/
    ├── litigation-hold-map.md
    └── archive-schedule.md
```

## Intake Scope

The intake registry covers matters involving municipal liability, insurance coverage disputes, administrative appeals, public benefits denials, tort claims notices, and civil complaints routed through partner agencies. Each entry is assigned a local intake reference, then cross-linked to any court case number, carrier claim number, agency tracking number, and client identity verification record.

The registry uses three primary reference groups:

- civil case numbers for court-facing matters;
- spelled client-name sequences for identity confirmation and conflict screening;
- intake dates for daily batch reconciliation.

## Civil Case Index

Civil case numbers are recorded exactly as received from the filing source. The format in this workspace follows a two-digit year, case type, and four-digit sequence. Adjacent entries may belong to different counties or divisions, so the number alone is not treated as jurisdictional proof.

| Case number | Matter category | Intake lane | Status |
|---|---|---|---|
| 24-CV-1167 | premises liability | insurance defense | indexed |
| 24-CV-1168 | public records appeal | government response | indexed |
| 24-CV-1169 | benefits denial | administrative review | indexed |
| 24-CV-1170 | motor vehicle injury | coverage review | indexed |
| 24-CV-1171 | contract dispute | civil intake | indexed |
| 24-CV-1172 | zoning enforcement | municipal counsel | indexed |
| 24-CV-1173 | employment retaliation | civil intake | indexed |
| 24-CV-1174 | property damage | carrier notice | indexed |
| 24-CV-1175 | tort claim petition | government notice | indexed |
| 24-CV-1176 | subrogation action | insurance recovery | indexed |
| 24-CV-1177 | licensing appeal | administrative review | indexed |
| 24-CV-1178 | declaratory judgment | coverage review | indexed |
| 24-CV-1179 | civil rights complaint | government response | indexed |
| 24-CV-1180 | workers compensation offset | insurance review | indexed |
| 24-CV-1181 | tax assessment appeal | agency liaison | indexed |
| 24-CV-1182 | negligence complaint | civil intake | indexed |

### Case Number Handling Notes

- Case numbers are stored without added county prefixes unless the source document includes them.
- Hyphen placement is preserved for docket matching and document naming.
- Duplicate case numbers are resolved by jurisdiction, party caption, and filing date.
- A case number may remain in the registry even when representation is declined, provided the intake record was opened.

## Client Name Spelling Register

The spelling register is used for conflict checks, identity verification, and carrier correspondence where names are dictated, scanned, or transcribed from handwritten forms. Entries are stored as spaced capital-letter sequences to preserve the intake spelling independent of display-name formatting.

| Spelled sequence | Display label | Verification source | Registry use |
|---|---|---|---|
| A L I N A R O S E | Alina Rose | photo ID | conflict screen |
| B E N T O N H A L E | Benton Hale | claim form | carrier notice |
| C A R A M I L E S | Cara Miles | agency letter | benefits review |
| D E L I A S T O N E | Delia Stone | court caption | civil intake |
| E L I S A V A N N | Elisa Vann | phone intake | identity check |
| F A Y E C A D E | Faye Cade | signed authorization | conflict screen |
| G R A N T L O W E | Grant Lowe | police report | coverage review |
| H A N N A R E E D | Hanna Reed | medical bill | damages review |
| I R I S B L A I R | Iris Blair | agency portal | administrative review |
| J O N A S P I K E | Jonas Pike | court notice | civil intake |
| K E I R A N A S H | Keira Nash | claim packet | carrier notice |
| L U C A S V A L E | Lucas Vale | email intake | identity check |
| M A R A Q U I N N | Mara Quinn | benefits letter | agency liaison |
| N O R A F I E L D | Nora Field | signed release | conflict screen |
| O W E N C L A R K | Owen Clark | accident report | coverage review |
| P A U L A G R A Y | Paula Gray | court caption | civil intake |

### Name Register Conventions

- The spelling sequence is not automatically converted into a legal name.
- Middle initials are entered only when present in the source material.
- Hyphenated surnames are represented in the display label, while the spelling sequence remains space-separated.
- Alternate spellings are retained as separate rows when they appear in separate source documents.

## Intake Calendar Batch

The intake calendar is used to reconcile daily submissions from the web form, agency referral inbox, carrier portal, and walk-in desk. Dates are written in long-form month-day-year style for readability in printed batch sheets.

| Intake date | Batch code | Source queue | Reconciliation state |
|---|---|---|---|
| August 8, 2025 | AUG25-08 | web form | closed |
| August 9, 2025 | AUG25-09 | agency referral | closed |
| August 10, 2025 | AUG25-10 | carrier portal | closed |
| August 11, 2025 | AUG25-11 | walk-in desk | closed |
| August 12, 2025 | AUG25-12 | web form | closed |
| August 13, 2025 | AUG25-13 | agency referral | closed |
| August 14, 2025 | AUG25-14 | carrier portal | closed |
| August 15, 2025 | AUG25-15 | walk-in desk | closed |
| August 16, 2025 | AUG25-16 | web form | closed |
| August 17, 2025 | AUG25-17 | agency referral | closed |
| August 18, 2025 | AUG25-18 | carrier portal | closed |
| August 19, 2025 | AUG25-19 | walk-in desk | closed |
| August 20, 2025 | AUG25-20 | web form | closed |
| August 21, 2025 | AUG25-21 | agency referral | closed |
| August 22, 2025 | AUG25-22 | carrier portal | closed |
| August 23, 2025 | AUG25-23 | walk-in desk | pending archive |

### Calendar Reconciliation Rules

- A batch date reflects the date the intake record entered the registry, not necessarily the incident date or filing date.
- Weekend batches may include records received after business hours on the prior weekday.
- Reconciliation state is updated after duplicate screening, conflict review, and source-document attachment.
- Archive status is tracked separately from representation status.

## Intake Record Fields

Each intake record contains the following fields when available:

| Field | Description |
|---|---|
| local_intake_id | Internal registry identifier assigned at creation |
| civil_case_number | Court-facing case number, if known |
| client_spelling_sequence | Spaced capital-letter spelling used for verification |
| intake_date | Registry entry date in long-form format |
| source_queue | Originating intake channel |
| matter_category | Preliminary legal or insurance category |
| coverage_indicator | Initial insurance coverage flag |
| agency_notice_required | Indicator for statutory or administrative notice |
| conflict_status | Result of conflict screening |
| representation_status | Open, declined, referred, or pending |
| retention_class | Records retention category |

## Static Export Notes

Weekly exports are generated for reporting and reconciliation. The export files are snapshots and may lag behind the live registry. CSV exports preserve case numbers and spelling sequences as text fields to prevent spreadsheet normalization. Date fields are exported in the same long-form style used in the intake calendar.

## Retention and Access

Civil intake records are retained according to the applicable matter category and jurisdictional requirements. Access is limited to authorized legal operations staff, assigned attorneys, claims liaisons, and records administrators. Sensitive personal information is redacted from training copies, public records responses, and nonprivileged reporting extracts.

## Quality Control Checklist

- Confirm that the civil case number matches the source document.
- Confirm that the client spelling sequence matches the signed authorization or verified intake source.
- Confirm that the intake date matches the registry creation timestamp.
- Confirm that agency notice deadlines are calculated from the correct triggering event.
- Confirm that carrier routing is based on policy period, named insured, and loss description.
- Confirm that declined matters retain only the minimum required documentation.

## Change Log

| Date | Change |
|---|---|
| July 15, 2025 | Added administrative review lane to intake scope. |
| July 29, 2025 | Standardized long-form intake calendar dates. |
| August 5, 2025 | Added spelling register guidance for conflict screening. |
| August 19, 2025 | Updated retention notes for government notice matters. |
