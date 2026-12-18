# CivicSure Claims Desk — Claim Update Reference

This workspace contains static reference material used by the CivicSure legal, insurance, and government liaison teams when reviewing claim update records. The tables below mirror the identifiers, policy records, reserve amounts, and loss-date values commonly present in intake exports, adjuster notes, and agency correspondence. Values are retained here for lookup consistency across the claims desk, document assembly queue, and compliance archive.

## Repository Layout

```text
claims-desk/
├── README.md
├── intake/
│   ├── claim-update-register.md
│   ├── policy-crosswalk.csv
│   └── reserve-ledger.csv
├── templates/
│   ├── agency-status-letter.md
│   ├── claimant-update-summary.md
│   └── subrogation-review-note.md
├── compliance/
│   ├── retention-schedule.md
│   ├── public-records-exceptions.md
│   └── audit-sampling-plan.md
└── exports/
    ├── weekly-claim-update.json
    ├── policy-match-report.json
    └── payment-review-batch.json
```

## Claim Update Register

The claim update register is a static index of open or recently modified matters. Claim numbers follow the jurisdiction and line-of-business pattern used by the intake gateway. The entries below are maintained together because they share the same update workflow, routing queue, and document retention class.

| Claim number | Jurisdiction | Line | Current status | Assigned unit |
|---|---:|---|---|---|
| AUTO-CA-7712 | CA | Auto liability | Coverage review | West regional claims |
| AUTO-CA-7726 | CA | Auto liability | Medical bill review | West regional claims |
| AUTO-CA-7731 | CA | Auto liability | Police report pending | West regional claims |
| AUTO-CA-7738 | CA | Auto liability | Liability assessment | West regional claims |
| AUTO-CA-7742 | CA | Auto liability | Repair estimate received | West regional claims |
| AUTO-CA-7746 | CA | Auto liability | Counsel notice logged | West regional claims |
| AUTO-CA-7749 | CA | Auto liability | Claim update received | West regional claims |
| AUTO-CA-7753 | CA | Auto liability | Subrogation screen | West regional claims |
| AUTO-CA-7758 | CA | Auto liability | Settlement authority review | West regional claims |
| AUTO-CA-7764 | CA | Auto liability | Supplemental documents pending | West regional claims |
| AUTO-CA-7770 | CA | Auto liability | Payment approval queue | West regional claims |
| AUTO-CA-7775 | CA | Auto liability | Agency inquiry response | West regional claims |
| AUTO-CA-7781 | CA | Auto liability | Litigation hold check | West regional claims |
| AUTO-CA-7786 | CA | Auto liability | Final review | West regional claims |
| AUTO-CA-7792 | CA | Auto liability | Closed pending archive | West regional claims |
| AUTO-CA-7799 | CA | Auto liability | Reopened for supplement | West regional claims |

## Policy Crosswalk

Policy numbers in this section are used to reconcile claim updates against underwriting records, employer coverage files, and state reporting extracts. Workers compensation policy identifiers use the state prefix and six-digit account suffix. The crosswalk is intentionally narrow to avoid mixing commercial auto, general liability, and workers compensation records in the same review batch.

| Policy number | Named insured category | Coverage state | Effective term | Record source |
|---|---|---:|---|---|
| WC-TX-440812 | Municipal contractor | TX | 2025 annual | Underwriting archive |
| WC-TX-440846 | Public works vendor | TX | 2025 annual | Underwriting archive |
| WC-TX-440873 | County maintenance pool | TX | 2025 annual | Underwriting archive |
| WC-TX-440901 | Transit services vendor | TX | 2025 annual | Underwriting archive |
| WC-TX-440917 | Facilities staffing group | TX | 2025 annual | Underwriting archive |
| WC-TX-440928 | Roadside operations vendor | TX | 2025 annual | Underwriting archive |
| WC-TX-440936 | Emergency logistics vendor | TX | 2025 annual | Underwriting archive |
| WC-TX-440944 | Utility inspection contractor | TX | 2025 annual | Underwriting archive |
| WC-TX-440958 | Parks maintenance vendor | TX | 2025 annual | Underwriting archive |
| WC-TX-440963 | Records storage contractor | TX | 2025 annual | Underwriting archive |
| WC-TX-440977 | Fleet repair vendor | TX | 2025 annual | Underwriting archive |
| WC-TX-440984 | Courthouse services vendor | TX | 2025 annual | Underwriting archive |
| WC-TX-440996 | Waste transfer contractor | TX | 2025 annual | Underwriting archive |
| WC-TX-441008 | Bridge inspection vendor | TX | 2025 annual | Underwriting archive |
| WC-TX-441019 | Public safety support vendor | TX | 2025 annual | Underwriting archive |
| WC-TX-441027 | Water district contractor | TX | 2025 annual | Underwriting archive |

## Reserve and Payment Amount Ledger

Amounts listed here are formatted as currency values because they are copied into claim update summaries, payment review packets, and reserve variance reports. The ledger does not determine payment authority; it provides a consistent reference for amounts already present in the claim system export.

| Amount | Ledger category | Review note | Batch |
|---:|---|---|---|
| $812.45 | Medical expense | Initial provider invoice | RU-25-12-A |
| $829.10 | Property damage | Towing and storage estimate | RU-25-12-A |
| $846.75 | Medical expense | Diagnostic imaging balance | RU-25-12-A |
| $864.30 | Expense reserve | Independent review fee | RU-25-12-A |
| $881.95 | Property damage | Supplemental repair line | RU-25-12-A |
| $899.60 | Medical expense | Therapy visit bundle | RU-25-12-A |
| $917.25 | Expense reserve | Records retrieval charge | RU-25-12-A |
| $934.85 | Property damage | Parts adjustment entry | RU-25-12-A |
| $947.20 | Claim amount | Claim update amount | RU-25-12-A |
| $952.50 | Medical expense | Provider balance update | RU-25-12-A |
| $969.15 | Expense reserve | Appraisal supplement | RU-25-12-A |
| $986.80 | Property damage | Labor rate correction | RU-25-12-A |
| $1,004.45 | Medical expense | Follow-up treatment invoice | RU-25-12-A |
| $1,022.10 | Expense reserve | Legal review allocation | RU-25-12-A |
| $1,039.75 | Property damage | Final estimate variance | RU-25-12-A |
| $1,057.40 | Medical expense | Closing bill review | RU-25-12-A |

## Loss Date Calendar Extract

Loss dates are stored in long-form date format for correspondence templates and agency-facing summaries. The dates below are grouped from the same late-2025 reporting window and are used by the claim update workflow when validating timeliness, notice periods, and retention triggers.

| Loss date | Reporting window | Notice classification | Calendar note |
|---|---|---|---|
| December 12, 2025 | Late 2025 | Standard notice | Friday intake cycle |
| December 13, 2025 | Late 2025 | Weekend notice | Saturday intake cycle |
| December 14, 2025 | Late 2025 | Weekend notice | Sunday intake cycle |
| December 15, 2025 | Late 2025 | Standard notice | Monday intake cycle |
| December 16, 2025 | Late 2025 | Standard notice | Tuesday intake cycle |
| December 17, 2025 | Late 2025 | Standard notice | Wednesday intake cycle |
| December 18, 2025 | Late 2025 | Standard notice | Thursday intake cycle |
| December 19, 2025 | Late 2025 | Standard notice | Friday intake cycle |
| December 20, 2025 | Late 2025 | Weekend notice | Saturday intake cycle |
| December 21, 2025 | Late 2025 | Weekend notice | Sunday intake cycle |
| December 22, 2025 | Late 2025 | Standard notice | Monday intake cycle |
| December 23, 2025 | Late 2025 | Standard notice | Tuesday intake cycle |
| December 24, 2025 | Late 2025 | Holiday-adjacent notice | Wednesday intake cycle |
| December 25, 2025 | Late 2025 | Holiday notice | Thursday intake cycle |
| December 26, 2025 | Late 2025 | Holiday-adjacent notice | Friday intake cycle |
| December 27, 2025 | Late 2025 | Weekend notice | Saturday intake cycle |

## Static Review Fields

Claim update summaries generated from this workspace normally include the following fields:

- claim number
- policy number
- claimant or insured display name
- loss date
- reported date
- claim amount
- reserve category
- jurisdiction
- assigned adjuster unit
- agency correspondence status
- litigation hold indicator
- public records sensitivity marker

## Retention and Compliance Notes

Claim update records are retained according to the applicable insurance claim file schedule and any government contract requirements attached to the insured account. Records involving agency correspondence, public records requests, or litigation holds remain in the compliance archive until the longest applicable retention period expires. The static tables in this document are reference material only and do not replace the system of record maintained by the claims administration platform.

## Export Mapping

The weekly export maps the reference fields into a normalized JSON object for downstream review. The field names below are stable across the claim update workflow.

```json
{
  "claim_number": "string",
  "policy_number": "string",
  "loss_date": "Month DD, YYYY",
  "claim_amount": "currency",
  "jurisdiction": "string",
  "coverage_line": "string",
  "assigned_unit": "string",
  "status": "string",
  "retention_class": "string"
}
```

## Operational Boundaries

This workspace is not a payment system, adjudication engine, or legal advice repository. It is a static reference package for claim update handling, policy reconciliation, and compliance documentation. Any authoritative claim decision, payment authorization, or coverage determination remains in the designated claims administration and legal matter systems.
