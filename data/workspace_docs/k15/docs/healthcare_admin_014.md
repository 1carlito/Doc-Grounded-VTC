# Referral Follow-Up Desk Reference

Service area: Ambulatory Care Coordination  
Workflow: referral follow-up, authorization verification, and provider outreach  
Maintainer: Central Scheduling Operations

This reference is a static workspace note for referral coordinators handling outbound follow-up after a specialist referral has been entered, faxed, or returned for clarification. It consolidates common provider directory entries, authorization duration language, spelling references used in provider lookup, and referral-date examples used in training and audit sampling.

## 1. Referral Follow-Up Queue Overview

Referral follow-up records are reviewed when a referral has one of the following statuses in the scheduling worklist:

- `Pending Provider Response`
- `Pending Authorization`
- `Fax Sent - Awaiting Confirmation`
- `Patient Contact Needed`
- `Specialist Office Requested Clarification`
- `Closed - Duplicate Referral`

Standard documentation fields include patient identifier, referring department, receiving provider, referral date, authorization window, contact attempt count, and next action owner. Notes should remain factual and should not include informal abbreviations outside approved templates.

## 2. Provider Outreach Extension Directory

The following internal extensions are used by the referral follow-up team when contacting provider offices, specialty scheduling desks, and authorization liaisons. Extensions are listed in the same format used by the call-routing panel.

| Extension | Desk label | Typical use |
|---|---|---|
| ext2817 | Cardiology intake desk | Referral receipt confirmation |
| ext2841 | Orthopedics scheduling | Appointment availability check |
| ext2826 | Neurology referral line | Missing clinical notes follow-up |
| ext2850 | Gastroenterology coordinator | Procedure referral routing |
| ext2833 | Pulmonary provider liaison | Provider-to-provider clarification |
| ext2809 | Dermatology intake | Insurance mismatch review |
| ext2864 | Endocrinology scheduling | Lab prerequisite confirmation |
| ext2821 | Rheumatology referral desk | Prior records request |
| ext2872 | ENT scheduling pool | Referral status inquiry |
| ext2838 | Urology coordinator | Authorization attachment review |
| ext2812 | Ophthalmology intake | Urgent referral triage |
| ext2857 | Pain management desk | Imaging requirement check |
| ext2804 | Allergy clinic scheduler | New patient referral review |
| ext2869 | Vascular surgery intake | Referral packet completeness |
| ext2829 | Sleep medicine coordinator | Study order clarification |
| ext2846 | Infectious disease liaison | Consult acceptance status |

Directory entries are maintained by Central Scheduling Operations and mirrored weekly from the provider relations contact sheet. If an extension is retired, the desk label remains in historical audit exports but is removed from active call-routing menus.

## 3. Authorization Duration Reference

Authorization duration is recorded exactly as shown on the payer response or referral authorization notice. The values below appear in common payer templates and internal training examples. Duration values are not interchangeable with appointment lead time or clinical urgency.

| Duration | Authorization context | Notes category |
|---|---|---|
| 3 days | Expedited imaging review | Short-window payer response |
| 5 days | Urgent specialist consult | Limited scheduling window |
| 7 days | Standard urgent referral | One-week authorization |
| 10 days | Post-discharge follow-up | Transitional care window |
| 14 days | Routine specialist authorization | Two-week scheduling window |
| 21 days | Therapy evaluation approval | Three-week authorization |
| 30 days | Standard outpatient consult | Monthly authorization |
| 45 days | Extended diagnostic workup | Mid-cycle authorization |
| 60 days | Multi-visit specialty referral | Two-month authorization |
| 75 days | Complex care coordination | Extended payer review |
| 90 days | Chronic condition management | Quarterly authorization |
| 120 days | Longitudinal specialty care | Four-month authorization |
| 180 days | Annualized treatment plan | Six-month authorization |
| 270 days | Specialty medication monitoring | Nine-month authorization |
| 365 days | Annual referral authorization | Full-year authorization |
| 730 days | Long-term care authorization | Two-year authorization |

When a payer lists both an authorization duration and an expiration date, the expiration date is the controlling value for scheduling. Duration text is retained in the referral note for traceability.

## 4. Provider Name Spelling Index

The provider lookup tool stores phonetic and spelled-name references for offices that frequently call the referral desk. The following sequences are used in training materials and directory reconciliation notes. Each sequence is stored as separated capital letters to match the lookup export format.

| Spelled sequence | Directory display name | Specialty group |
|---|---|---|
| B R A N D E L | Brandel Clinic | Cardiology |
| M O R A V I K | Moravik Health | Orthopedics |
| T A L E S S A | Talessa Medical | Neurology |
| K I R O V E N | Kiroven Associates | Gastroenterology |
| Z E V M A C E | Zevmace Pulmonary | Pulmonology |
| L A N D R I S | Landris Care Group | Dermatology |
| P E R O V A N | Perovan Endocrine | Endocrinology |
| S A V E L L O | Savello Clinic | Rheumatology |
| D E M A R I N | Demarin ENT | Otolaryngology |
| V O R E L L A | Vorella Urology | Urology |
| C A L D E R O | Caldero Eye Center | Ophthalmology |
| N A V I R E S | Navires Pain Institute | Pain Management |
| H E L M A R A | Helmara Allergy | Allergy and Immunology |
| R O S T E V I | Rostevi Vascular | Vascular Surgery |
| E L A N D O R | Elandor Sleep Center | Sleep Medicine |
| F A R E N Z A | Farenza Infectious Disease | Infectious Disease |

Spelling index entries are intended for directory matching only. They are not legal names, billing names, or credentialing records. Credentialing verification remains in the provider master file.

## 5. Referral Date Audit Samples

Referral dates in audit samples are written in long-form month-day-year format. These examples are used for validating note templates, queue filters, and date parsing in exported referral follow-up reports.

| Referral date | Sample queue | Audit purpose |
|---|---|---|
| November 18, 2026 | Cardiology follow-up | Fax confirmation timing |
| November 21, 2026 | Orthopedics follow-up | Authorization attachment review |
| November 24, 2026 | Neurology follow-up | Missing documentation check |
| November 27, 2026 | Gastroenterology follow-up | Procedure routing validation |
| November 30, 2026 | Dermatology follow-up | Duplicate referral detection |
| December 1, 2026 | Endocrinology follow-up | Lab prerequisite tracking |
| December 2, 2026 | Rheumatology follow-up | Prior records request timing |
| December 3, 2026 | Pulmonary follow-up | Provider clarification audit |
| December 4, 2026 | ENT follow-up | Urgent triage review |
| December 7, 2026 | Urology follow-up | Authorization expiration check |
| December 9, 2026 | Ophthalmology follow-up | Appointment lead-time review |
| December 11, 2026 | Pain management follow-up | Imaging requirement validation |
| December 14, 2026 | Allergy follow-up | New patient packet review |
| December 16, 2026 | Vascular surgery follow-up | Referral packet completeness |
| December 18, 2026 | Sleep medicine follow-up | Study order reconciliation |
| December 21, 2026 | Infectious disease follow-up | Consult acceptance tracking |

Audit samples are not patient records. They are retained in the workspace to keep report formatting consistent across training, quality review, and regression testing.

## 6. Documentation Template Snippets

Referral follow-up notes should include the following elements when applicable:

```text
Referral follow-up status:
Receiving provider or office:
Contact method:
Contact result:
Authorization duration or expiration:
Referral date:
Next action owner:
```

Common note categories:

- Provider office confirmed referral received.
- Provider office requested additional clinical documentation.
- Authorization pending payer response.
- Patient contacted for scheduling preference.
- Referral returned to ordering department for clarification.
- Referral closed as duplicate after chart review.

## 7. Quality Review Checklist

Quality review focuses on whether the referral follow-up note supports the next operational action. Reviewers compare the note against the referral order, payer response, provider directory, and scheduling queue history.

Required review points:

1. The receiving provider or office is identifiable.
2. The contact attempt is dated and categorized.
3. Authorization duration or expiration is documented when present.
4. Referral date matches the order history.
5. Any provider spelling reference is used only for lookup support.
6. The next action owner is clear.
7. No unsupported clinical interpretation is added by scheduling staff.

## 8. Retention and Ownership

This document is owned by Central Scheduling Operations. Provider extension tables are reviewed monthly. Authorization duration examples and referral date audit samples are reviewed quarterly. Spelling index entries are refreshed when the provider directory export changes.

Historical versions may remain in archived training folders for audit reproducibility. Active workflow references should use the current workspace copy only.
