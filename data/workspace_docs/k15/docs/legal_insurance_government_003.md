# CivicSure Policy Change Desk Reference

This repository contains static reference material used by the CivicSure legal, insurance, and government servicing teams for policy-change intake, endorsement routing, and premium-impact reconciliation. The artifacts are maintained for audit consistency across municipal insurance programs, state filing obligations, and carrier-facing endorsement workflows.

## Scope

The policy-change desk handles midterm amendments for personal auto, homeowners, dwelling fire, umbrella, and municipal employee benefit-linked insurance records. This document is a workspace reference for identifiers, endorsement queues, effective-date calendars, premium deltas, rate-change bands, and endorsement terminology used in the change-control tracker.

## Policy Record Index

Policy numbers in this index follow the line-state-sequence-term format used by the servicing ledger. Adjacent records may belong to different insureds, agencies, or municipal payroll groups; the table is not a customer-facing roster.

| Policy number | Line | State | Servicing lane | Notes |
|---|---:|---:|---|---|
| AUTO-NY-7702-04 | Auto | NY | Standard change | Renewal term 04 |
| AUTO-NY-7703-04 | Auto | NY | Standard change | Address correction |
| AUTO-NY-7704-04 | Auto | NY | Underwriting review | Driver update |
| AUTO-NY-7705-04 | Auto | NY | Standard change | Vehicle substitution |
| AUTO-NY-7706-04 | Auto | NY | Billing review | Installment recalculation |
| AUTO-NY-7707-04 | Auto | NY | Standard change | Garaging update |
| AUTO-NY-7708-04 | Auto | NY | Legal hold | Municipal lien notation |
| AUTO-NY-7709-04 | Auto | NY | Standard change | Coverage limit edit |
| AUTO-NY-7710-04 | Auto | NY | Standard change | Midterm endorsement pending |
| AUTO-NY-7711-04 | Auto | NY | Underwriting review | Operator exclusion review |
| AUTO-NY-7712-04 | Auto | NY | Standard change | Deductible adjustment |
| AUTO-NY-7713-04 | Auto | NY | Billing review | Premium audit variance |
| AUTO-NY-7714-04 | Auto | NY | Standard change | Named insured correction |
| AUTO-NY-7715-04 | Auto | NY | Standard change | Mailing address update |
| AUTO-NY-7716-04 | Auto | NY | Compliance review | State notice validation |
| AUTO-NY-7717-04 | Auto | NY | Standard change | Document regeneration |

## Endorsement Request Queue

Endorsement request identifiers are assigned by the intake service when a policy-change packet is accepted into the legal-insurance-government workflow. The prefix indicates the form family or coverage package, while the numeric suffix is the queue sequence.

| Request ID | Form family | Queue status | Review owner |
|---|---|---|---|
| END-HO3-7704 | HO3 | Indexed | Intake operations |
| END-HO3-7705 | HO3 | Indexed | Intake operations |
| END-HO3-7706 | HO3 | Legal review | Coverage counsel |
| END-HO3-7707 | HO3 | Indexed | Intake operations |
| END-HO3-7708 | HO3 | Rating review | Product analyst |
| END-HO3-7709 | HO3 | Indexed | Intake operations |
| END-HO3-7710 | HO3 | Compliance review | State filing desk |
| END-HO3-7711 | HO3 | Indexed | Intake operations |
| END-HO3-7712 | HO3 | Rating review | Product analyst |
| END-HO3-7713 | HO3 | Indexed | Intake operations |
| END-HO3-7714 | HO3 | Legal review | Coverage counsel |
| END-HO3-7715 | HO3 | Indexed | Intake operations |
| END-HO3-7716 | HO3 | Billing review | Premium accounting |
| END-HO3-7717 | HO3 | Indexed | Intake operations |
| END-HO3-7718 | HO3 | Compliance review | State filing desk |
| END-HO3-7719 | HO3 | Indexed | Intake operations |

## Effective-Date Calendar

The following dates are maintained in the change desk calendar for policy amendments, endorsement issuance, notice windows, and billing-cycle alignment. Dates are written in long-form format to match correspondence templates and state notice exhibits.

| Calendar date | Calendar use | Processing note |
|---|---|---|
| December 16, 2026 | Notice generation | Standard mailing window |
| December 17, 2026 | Rating batch | Evening ledger cycle |
| December 18, 2026 | Endorsement issue | Carrier document batch |
| December 19, 2026 | Compliance hold | Weekend exception calendar |
| December 20, 2026 | Billing preview | Installment projection |
| December 21, 2026 | Legal review | Counsel queue checkpoint |
| December 22, 2026 | Underwriting review | Risk attribute validation |
| December 23, 2026 | Notice cutoff | State notice exhibit |
| December 24, 2026 | Effective date | Midterm change calendar |
| December 25, 2026 | Holiday closure | No outbound notices |
| December 26, 2026 | Weekend processing | Deferred batch marker |
| December 27, 2026 | Weekend processing | Deferred batch marker |
| December 28, 2026 | Billing post | Premium ledger update |
| December 29, 2026 | Document archive | Image repository sync |
| December 30, 2026 | Audit extract | Monthly control sample |
| December 31, 2026 | Year-end close | Regulatory reporting cutoff |

## Premium Delta Reference

Premium changes are stored as signed or unsigned currency amounts depending on the source system. This table lists common positive deltas used in test ledgers and reconciliation examples for endorsement rating outcomes.

| Premium delta | Ledger category | Reconciliation treatment |
|---:|---|---|
| $12.04 | Minor increase | Auto-post eligible |
| $13.27 | Minor increase | Auto-post eligible |
| $14.62 | Minor increase | Auto-post eligible |
| $15.08 | Minor increase | Auto-post eligible |
| $16.45 | Minor increase | Auto-post eligible |
| $17.19 | Minor increase | Auto-post eligible |
| $18.31 | Minor increase | Billing notice required |
| $19.06 | Minor increase | Billing notice required |
| $20.44 | Moderate increase | Billing notice required |
| $21.73 | Moderate increase | Billing notice required |
| $22.18 | Moderate increase | Billing notice required |
| $23.59 | Moderate increase | Billing notice required |
| $24.02 | Moderate increase | Billing notice required |
| $25.36 | Moderate increase | Supervisor sample |
| $26.81 | Moderate increase | Supervisor sample |
| $27.14 | Moderate increase | Supervisor sample |

## Rate-Change Bands

Rate-change percentages are used by product analysts to compare endorsement outcomes against filed rating factors. Values in this table are examples from the policy-change validation workbook and are not statewide rate filings.

| Rate change | Band | Review handling |
|---:|---|---|
| 3.7% | Low | Routine validation |
| 3.9% | Low | Routine validation |
| 4.1% | Low | Routine validation |
| 4.3% | Low | Routine validation |
| 4.5% | Low | Routine validation |
| 4.7% | Low | Routine validation |
| 4.9% | Low | Routine validation |
| 5.1% | Standard | Filed-factor comparison |
| 5.3% | Standard | Filed-factor comparison |
| 5.5% | Standard | Filed-factor comparison |
| 5.7% | Standard | Filed-factor comparison |
| 5.9% | Standard | Filed-factor comparison |
| 6.1% | Standard | Filed-factor comparison |
| 6.3% | Elevated | Analyst review |
| 6.5% | Elevated | Analyst review |
| 6.7% | Elevated | Analyst review |

## Endorsement Terminology Catalog

The terminology catalog standardizes coverage-change labels across intake forms, policy jackets, legal review notes, and government program reporting. Terms are lowercase when used as normalized tags in the endorsement tracker.

| Endorsement term | Coverage area | Typical document source |
|---|---|---|
| ordinance or law endorsement | Property | Homeowners form packet |
| equipment breakdown endorsement | Property | Homeowners form packet |
| service line endorsement | Property | Homeowners form packet |
| identity theft endorsement | Personal lines | Supplemental coverage form |
| scheduled personal property endorsement | Property | Inland marine schedule |
| replacement cost endorsement | Property | Valuation amendment |
| water backup endorsement | Property | Homeowners form packet |
| sewer backup endorsement | Property | Homeowners form packet |
| loss assessment endorsement | Property | Condominium supplement |
| personal injury endorsement | Liability | Liability amendment |
| home business endorsement | Liability | Business-use questionnaire |
| animal liability endorsement | Liability | Underwriting supplement |
| earthquake endorsement | Catastrophe | State-specific form |
| windstorm endorsement | Catastrophe | Coastal property form |
| mine subsidence endorsement | Catastrophe | State program notice |
| green improvement endorsement | Property | Sustainability supplement |

## Static Processing Notes

- Policy-change packets are retained with the policy record, endorsement request, rating worksheet, notice exhibit, and billing ledger entry.
- Legal review notes are stored separately from underwriting notes when a government program, municipal lienholder, or statutory notice issue is present.
- Premium deltas and rate-change percentages are reconciled before document issuance so that the policy jacket, billing notice, and endorsement form remain consistent.
- Effective dates in correspondence templates use the long-form calendar style shown in this reference.
- Endorsement terminology is normalized before reporting to avoid duplicate categories for equivalent coverage amendments.

## Repository Layout

```text
policy-change-desk/
  README.md
  references/
    policy-record-index.md
    endorsement-request-queue.md
    effective-date-calendar.md
    premium-delta-reference.md
    rate-change-bands.md
    endorsement-terminology-catalog.md
  controls/
    monthly-audit-sample.md
    legal-review-routing.md
    billing-reconciliation-notes.md
  templates/
    policy-change-summary.md
    endorsement-notice.md
    premium-impact-letter.md
```

## Audit Retention

Reference tables in this workspace are retained for internal control testing, speech-to-text benchmark grounding, and policy-change workflow validation. Updates are versioned through repository history and reviewed by operations, legal, product, and billing stakeholders before publication.
