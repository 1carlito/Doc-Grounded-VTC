# CivicSure Intake Registry Reference

This repository contains static reference material used by the CivicSure legal-insurance-government intake desk for routing public-benefit insurance disputes, administrative appeals, and government coverage inquiries. The files in this workspace are maintained as pre-existing operational artifacts for case intake, identity verification, and queue assignment. They are not a substitute for the case management system of record.

## Repository Layout

```text
civicsure-intake/
├── README.md
├── intake/
│   ├── case-ledger.md
│   ├── claimant-spellings.md
│   ├── intake-calendar.md
│   └── contact-index.md
├── templates/
│   ├── coverage-appeal.md
│   ├── agency-denial.md
│   ├── benefits-offset.md
│   └── records-request.md
└── policy/
    ├── retention.md
    ├── verification.md
    └── escalation.md
```

## Intake Scope

The intake desk records matters involving state-administered insurance programs, municipal risk pools, public employee benefit plans, and government contractor coverage disputes. Each matter receives a case number, a claimant spelling record, an intake date, and a primary contact number. The intake registry is used for triage only; final eligibility, representation decisions, and filing deadlines are tracked in the secured case platform.

## Case Number Ledger

Case numbers follow the `CASE-WA-####` format for Washington-region intake matters. The following ledger excerpt is used by intake coordinators to reconcile paper forms, voicemail summaries, and portal submissions received during the same intake cycle.

| Case number | Intake lane | Matter category | Status |
|---|---|---|---|
| CASE-WA-6387 | Olympia desk | Medicaid managed-care denial | Open |
| CASE-WA-6388 | Tacoma desk | Public employee disability offset | Pending review |
| CASE-WA-6389 | Spokane desk | Municipal liability coverage | Open |
| CASE-WA-6390 | Everett desk | Agency reimbursement dispute | Closed duplicate |
| CASE-WA-6391 | Vancouver desk | Long-term services appeal | Open |
| CASE-WA-6392 | Olympia desk | State risk pool claim | Pending documents |
| CASE-WA-6393 | Yakima desk | Benefits coordination issue | Open |
| CASE-WA-6394 | Tacoma desk | Administrative hearing support | Pending review |
| CASE-WA-6395 | Spokane desk | Public contractor indemnity | Open |
| CASE-WA-6396 | Everett desk | Coverage termination notice | Open |
| CASE-WA-6397 | Vancouver desk | Premium assistance dispute | Pending documents |
| CASE-WA-6398 | Olympia desk | Medicaid transportation denial | Open |
| CASE-WA-6399 | Yakima desk | Government plan subrogation | Pending review |
| CASE-WA-6400 | Tacoma desk | Public benefits overpayment | Open |
| CASE-WA-6401 | Spokane desk | Agency claim reimbursement | Open |
| CASE-WA-6402 | Everett desk | Insurance appeal intake | Pending verification |

## Claimant Name Spelling Index

The spelling index preserves letter-by-letter claimant name entries when the intake source includes a spelling confirmation. Entries are stored with spaces between letters to match the intake form convention and to reduce ambiguity during duplicate checks.

| Spelled sequence | Registry note | Verification source |
|---|---|---|
| A R I N D E L | Prior claimant spelling card | Portal form |
| B E L M O R A | Benefits appeal packet | Phone intake |
| C A L D E R O | Agency denial attachment | Mailroom scan |
| D E V I N A R | Coverage questionnaire | Portal form |
| E L O R I A N | Hearing request cover sheet | Phone intake |
| F A R E N T O | Public plan enrollment file | Mailroom scan |
| G A L V E R I | Risk pool notice | Portal form |
| H E L I O R A | Medicaid appeal worksheet | Phone intake |
| I V A R E N T | Contractor claim packet | Mailroom scan |
| J O R E L I A | Premium assistance form | Portal form |
| K A V E R I N | Administrative review note | Phone intake |
| L O R E N T A | Subrogation inquiry | Mailroom scan |
| M A R I V E L | Disability offset worksheet | Portal form |
| N E R O V I A | Coverage termination letter | Phone intake |
| C L E O G A I N | Intake spelling confirmation | Phone intake |
| P A L E R I N | Reimbursement dispute form | Mailroom scan |

## Intake Calendar Reference

The intake calendar lists dates used for daily batch reconciliation. Dates are written in full month-name format in the registry export and should remain consistent across intake notes, scanned cover sheets, and queue reports.

| Intake date | Batch window | Desk coverage | Archive batch |
|---|---|---|---|
| January 15, 2026 | Morning | Olympia and Tacoma | WA-2026-015 |
| January 16, 2026 | Afternoon | Spokane and Everett | WA-2026-016 |
| January 19, 2026 | Morning | Vancouver and Yakima | WA-2026-019 |
| January 20, 2026 | Afternoon | Olympia and Spokane | WA-2026-020 |
| January 21, 2026 | Morning | Tacoma and Everett | WA-2026-021 |
| January 22, 2026 | Afternoon | Vancouver and Olympia | WA-2026-022 |
| January 23, 2026 | Morning | Yakima and Spokane | WA-2026-023 |
| January 26, 2026 | Afternoon | Everett and Tacoma | WA-2026-026 |
| January 27, 2026 | Morning | Olympia and Vancouver | WA-2026-027 |
| January 28, 2026 | Afternoon | Spokane and Yakima | WA-2026-028 |
| January 29, 2026 | Morning | Tacoma and Olympia | WA-2026-029 |
| January 30, 2026 | Afternoon | Everett and Vancouver | WA-2026-030 |
| February 2, 2026 | Morning | Yakima and Tacoma | WA-2026-033 |
| February 3, 2026 | Afternoon | Spokane and Olympia | WA-2026-034 |
| February 4, 2026 | Morning | Everett and Yakima | WA-2026-035 |
| February 5, 2026 | Afternoon | Vancouver and Spokane | WA-2026-036 |

## Contact Number Index

Primary contact numbers are stored in hyphenated North American format. The contact index is used for duplicate detection and callback routing. Numbers in this table are sample registry entries from the same intake cycle and are grouped with the associated desk queue.

| Phone number | Queue | Contact type | Callback window |
|---|---|---|---|
| 727-555-0104 | Olympia desk | Claimant mobile | Morning |
| 727-555-0107 | Tacoma desk | Claimant home | Afternoon |
| 727-555-0112 | Spokane desk | Authorized representative | Morning |
| 727-555-0116 | Everett desk | Claimant mobile | Afternoon |
| 727-555-0121 | Vancouver desk | Agency liaison | Morning |
| 727-555-0128 | Yakima desk | Claimant home | Afternoon |
| 727-555-0133 | Olympia desk | Authorized representative | Morning |
| 727-555-0137 | Tacoma desk | Claimant mobile | Afternoon |
| 727-555-0142 | Spokane desk | Claimant home | Morning |
| 727-555-0148 | Everett desk | Agency liaison | Afternoon |
| 727-555-0153 | Vancouver desk | Claimant mobile | Morning |
| 727-555-0159 | Everett desk | Claimant mobile | Afternoon |
| 727-555-0164 | Yakima desk | Authorized representative | Morning |
| 727-555-0171 | Olympia desk | Claimant home | Afternoon |
| 727-555-0176 | Tacoma desk | Agency liaison | Morning |
| 727-555-0182 | Spokane desk | Claimant mobile | Afternoon |

## Intake Record Fields

Each intake record contains the following fields in the registry export:

```yaml
case_number: string
claimant_spelling: string
intake_date: full_date
primary_phone: phone_number
matter_category: string
source_channel: portal | phone | mailroom | agency_referral
verification_status: unverified | pending | verified | duplicate
assigned_desk: olympia | tacoma | spokane | everett | vancouver | yakima
```

## Verification Notes

Identity verification is limited to confirming the consistency of the submitted name, contact number, program identifier, and agency notice date. Intake staff do not determine legal merit during registry entry. Duplicate detection compares case number, claimant spelling, phone number, and intake date against the current cycle and the prior two cycles.

## Retention and Access

Registry excerpts are retained for operational reconciliation and audit support. Access is limited to intake coordinators, supervising attorneys, and authorized government-benefits advocates. Exported tables must not include medical diagnosis details, full Social Security numbers, bank account information, or protected minor information. Redacted copies may be used for training and quality review when all direct identifiers have been removed.

## Queue Assignment Summary

- Olympia desk handles Medicaid managed-care denials, transportation denials, and premium assistance disputes.
- Tacoma desk handles public employee disability offsets, overpayment notices, and administrative hearing support.
- Spokane desk handles municipal liability coverage, agency reimbursement disputes, and contractor indemnity matters.
- Everett desk handles coverage termination notices, insurance appeal intake, and agency liaison callbacks.
- Vancouver desk handles long-term services appeals, benefits coordination issues, and state risk pool claims.
- Yakima desk handles government plan subrogation, public contractor coverage, and mailroom exception review.

## Audit Conventions

Registry audit notes use neutral descriptions and avoid conclusions about eligibility or fault. Case numbers remain the primary cross-reference for scanned documents. Claimant spelling entries are retained exactly as recorded in the intake source. Intake dates reflect the date the matter entered the desk queue, not necessarily the date of the agency notice or the date of the underlying insurance event.
