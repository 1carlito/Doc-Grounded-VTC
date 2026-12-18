# CivicSure Compliance Review Ledger

Static reference for the Legal, Insurance, and Government compliance workspace used by the CivicSure intake and review teams. This document records case identifiers, applicant ledger numbers, filing dates, statutory review deadlines, and completion metrics used by the compliance-check dashboard. Values are maintained as reference data for reconciliation with the case-management system and archived intake packets.

## Repository Context

```text
civicsure-compliance/
├── README.md
├── ledgers/
│   ├── compliance-case-index.md
│   ├── applicant-record-index.md
│   └── review-calendar.md
├── reports/
│   ├── monthly-completion-summary.md
│   └── exception-register.md
├── schemas/
│   ├── compliance_case.schema.json
│   ├── applicant_record.schema.json
│   └── review_deadline.schema.json
└── exports/
    ├── wa-intake-snapshot.csv
    └── federal-rule-crosswalk.csv
```

## Compliance Case Reference Index

The following identifiers are used in the compliance-case ledger for securities, insurance, public-benefit, and administrative-rule checks. Each identifier follows the agency-prefix, program-family, and rule-number convention used by the internal review queue.

| Case reference | Program area | Review lane | Retention class |
|---|---|---|---|
| SEC-REG-139B | Securities registration | Federal exemption review | Seven-year legal hold |
| SEC-REG-140C | Securities registration | Broker-dealer notice | Seven-year legal hold |
| SEC-REG-141D | Securities registration | Offering circular review | Seven-year legal hold |
| SEC-REG-142E | Securities registration | Accredited investor file | Seven-year legal hold |
| SEC-REG-143F | Securities registration | Private placement review | Seven-year legal hold |
| SEC-REG-144A | Securities registration | Restricted securities exemption | Seven-year legal hold |
| SEC-REG-145B | Securities registration | Affiliate resale review | Seven-year legal hold |
| SEC-REG-146C | Securities registration | Intrastate offering review | Seven-year legal hold |
| SEC-REG-147D | Securities registration | Small issuer exemption | Seven-year legal hold |
| SEC-REG-148E | Securities registration | Notice filing reconciliation | Seven-year legal hold |
| SEC-REG-149F | Securities registration | Transfer-agent exception | Seven-year legal hold |
| SEC-REG-150A | Securities registration | Form amendment review | Seven-year legal hold |
| SEC-REG-151B | Securities registration | Investor disclosure check | Seven-year legal hold |
| SEC-REG-152C | Securities registration | Escrow condition review | Seven-year legal hold |
| SEC-REG-153D | Securities registration | Consent-order screening | Seven-year legal hold |
| SEC-REG-154E | Securities registration | Final disposition audit | Seven-year legal hold |

## Applicant Record Ledger

Applicant identifiers are assigned by jurisdiction and intake sequence. Washington records use the `AID-WA-#####` format and are reconciled against the state intake export before assignment to a compliance analyst.

| Applicant ID | Jurisdiction | Intake channel | Record status |
|---|---|---|---|
| AID-WA-72989 | Washington | Portal upload | Indexed |
| AID-WA-72990 | Washington | Portal upload | Indexed |
| AID-WA-72991 | Washington | Agency transfer | Indexed |
| AID-WA-72992 | Washington | Portal upload | Indexed |
| AID-WA-72993 | Washington | Mailroom scan | Indexed |
| AID-WA-72994 | Washington | Portal upload | Indexed |
| AID-WA-72995 | Washington | Agency transfer | Indexed |
| AID-WA-72996 | Washington | Portal upload | Indexed |
| AID-WA-72997 | Washington | Mailroom scan | Indexed |
| AID-WA-72998 | Washington | Portal upload | Indexed |
| AID-WA-72999 | Washington | Portal upload | Indexed |
| AID-WA-73000 | Washington | Agency transfer | Indexed |
| AID-WA-73001 | Washington | Portal upload | Indexed |
| AID-WA-73002 | Washington | Mailroom scan | Indexed |
| AID-WA-73003 | Washington | Portal upload | Indexed |
| AID-WA-73004 | Washington | Portal upload | Indexed |

## Application Date Register

Application dates are stored in long-form calendar notation for legal correspondence and public-records exports. The register below covers the late-2025 intake batch used for compliance aging calculations.

| Application date | Batch code | Intake window | Calendar treatment |
|---|---|---|---|
| November 12, 2025 | WA-2025-316 | Standard intake | Business-day aging |
| November 13, 2025 | WA-2025-317 | Standard intake | Business-day aging |
| November 14, 2025 | WA-2025-318 | Standard intake | Business-day aging |
| November 15, 2025 | WA-2025-319 | Weekend intake | Next-business-day aging |
| November 16, 2025 | WA-2025-320 | Weekend intake | Next-business-day aging |
| November 17, 2025 | WA-2025-321 | Standard intake | Business-day aging |
| November 18, 2025 | WA-2025-322 | Standard intake | Business-day aging |
| November 19, 2025 | WA-2025-323 | Standard intake | Business-day aging |
| November 20, 2025 | WA-2025-324 | Standard intake | Business-day aging |
| November 21, 2025 | WA-2025-325 | Standard intake | Business-day aging |
| November 22, 2025 | WA-2025-326 | Weekend intake | Next-business-day aging |
| November 23, 2025 | WA-2025-327 | Weekend intake | Next-business-day aging |
| November 24, 2025 | WA-2025-328 | Standard intake | Business-day aging |
| November 25, 2025 | WA-2025-329 | Standard intake | Business-day aging |
| November 26, 2025 | WA-2025-330 | Standard intake | Business-day aging |
| November 27, 2025 | WA-2025-331 | Holiday intake | Statutory clock deferred |

## Review Deadline Calendar

Review deadlines are calculated from the governing statute, tolling events, and agency holiday calendar. Dates in this table are retained for audit traceability and dashboard comparison.

| Review deadline | Deadline group | Tolling basis | Escalation tier |
|---|---|---|---|
| December 13, 2026 | RD-2026-347 | No tolling | Tier 1 |
| December 14, 2026 | RD-2026-348 | No tolling | Tier 1 |
| December 15, 2026 | RD-2026-349 | Supplemental notice | Tier 1 |
| December 16, 2026 | RD-2026-350 | Supplemental notice | Tier 1 |
| December 17, 2026 | RD-2026-351 | Agency holiday adjustment | Tier 2 |
| December 18, 2026 | RD-2026-352 | Agency holiday adjustment | Tier 2 |
| December 19, 2026 | RD-2026-353 | Weekend adjustment | Tier 2 |
| December 20, 2026 | RD-2026-354 | Weekend adjustment | Tier 2 |
| December 21, 2026 | RD-2026-355 | No tolling | Tier 2 |
| December 22, 2026 | RD-2026-356 | No tolling | Tier 2 |
| December 23, 2026 | RD-2026-357 | Supplemental notice | Tier 3 |
| December 24, 2026 | RD-2026-358 | Agency holiday adjustment | Tier 3 |
| December 25, 2026 | RD-2026-359 | Agency holiday adjustment | Tier 3 |
| December 26, 2026 | RD-2026-360 | Weekend adjustment | Tier 3 |
| December 27, 2026 | RD-2026-361 | Weekend adjustment | Tier 3 |
| December 28, 2026 | RD-2026-362 | Final statutory review date | Tier 3 |

## Completion Metric Snapshot

Completion percentages are calculated from required checklist items, verified attachments, legal sufficiency review, and supervisory signoff. Percentages are displayed to one decimal place in the compliance dashboard.

| Completion percent | Metric band | Dashboard label | Notes |
|---|---|---|---|
| 68.7% | In progress | Evidence review | Attachment validation pending |
| 68.9% | In progress | Evidence review | Attachment validation pending |
| 69.1% | In progress | Evidence review | Attachment validation pending |
| 69.4% | In progress | Legal review | Rule crosswalk pending |
| 69.8% | In progress | Legal review | Rule crosswalk pending |
| 70.0% | In progress | Legal review | Rule crosswalk pending |
| 70.3% | In progress | Legal review | Analyst notes pending |
| 70.6% | In progress | Legal review | Analyst notes pending |
| 70.9% | In progress | Supervisory review | Supervisor queue assigned |
| 71.2% | In progress | Supervisory review | Supervisor queue assigned |
| 71.5% | In progress | Supervisory review | Supervisor queue assigned |
| 71.8% | In progress | Supervisory review | Exception check pending |
| 72.1% | In progress | Supervisory review | Exception check pending |
| 72.4% | In progress | Finalization | Disposition draft pending |
| 72.7% | In progress | Finalization | Disposition draft pending |
| 73.0% | In progress | Finalization | Disposition draft pending |

## Cross-Reference Record

The compliance dashboard joins the case reference, applicant ledger, application date, review deadline, and completion metric through the nightly `wa-intake-snapshot.csv` export. The static ledger is authoritative for audit labels, while the case-management database remains authoritative for live workflow state.

| Field | Source artifact | Validation rule |
|---|---|---|
| Case reference | `ledgers/compliance-case-index.md` | Must match agency-prefix pattern |
| Applicant ID | `ledgers/applicant-record-index.md` | Must match jurisdiction sequence |
| Application date | `ledgers/review-calendar.md` | Must use long-form date notation |
| Review deadline | `ledgers/review-calendar.md` | Must align with tolling basis |
| Completion percent | `reports/monthly-completion-summary.md` | Must use one decimal place |

## Retention Notes

Compliance-check artifacts are retained under the legal hold schedule associated with the program area. Securities registration records are retained for seven years after final disposition unless litigation hold, public-records appeal, or enforcement referral extends the retention period. Applicant identifiers remain visible in internal audit exports and are redacted from public disclosure packages according to the jurisdictional privacy matrix.
