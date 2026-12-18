# CivicSure Compliance Intake Register

Repository artifact for the Legal, Insurance, and Government compliance operations workspace. This document is maintained as a static reference for intake identifiers, applicant records, filing dates, review deadlines, and completion metrics used by the compliance check queue. Values listed here are mirrored into the case-management export and the quarterly audit binder.

## Scope

The register covers occupational safety, public liability, municipal insurance, and administrative eligibility checks routed through the CivicSure compliance desk. Entries are grouped by identifier family so that reviewers can reconcile case packets, applicant records, and statutory timing fields without relying on the live case system.

## Compliance Case Reference IDs

The following compliance case references are active or recently closed in the OSHA-aligned review lane. All identifiers use the `CMP-OSHA-###` format and are retained for cross-reference with inspection notes, insurer correspondence, and agency determinations.

| Compliance case reference | Lane | Status | Binder section |
|---|---|---|---|
| CMP-OSHA-764 | Workplace safety | Closed | OSH-A1 |
| CMP-OSHA-765 | Workplace safety | Closed | OSH-A2 |
| CMP-OSHA-766 | Workplace safety | Monitoring | OSH-A3 |
| CMP-OSHA-767 | Workplace safety | Monitoring | OSH-A4 |
| CMP-OSHA-768 | Workplace safety | Open | OSH-A5 |
| CMP-OSHA-769 | Workplace safety | Open | OSH-A6 |
| CMP-OSHA-770 | Workplace safety | Open | OSH-A7 |
| CMP-OSHA-771 | Workplace safety | Open | OSH-A8 |
| CMP-OSHA-772 | Workplace safety | Intake | OSH-A9 |
| CMP-OSHA-773 | Workplace safety | Intake | OSH-A10 |
| CMP-OSHA-774 | Workplace safety | Intake | OSH-A11 |
| CMP-OSHA-775 | Workplace safety | Pending evidence | OSH-A12 |
| CMP-OSHA-776 | Workplace safety | Pending evidence | OSH-A13 |
| CMP-OSHA-777 | Workplace safety | Pending counsel | OSH-A14 |
| CMP-OSHA-778 | Workplace safety | Pending counsel | OSH-A15 |
| CMP-OSHA-779 | Workplace safety | Escalated | OSH-A16 |

## Applicant Record Numbers

Applicant records are assigned by the intake gateway before legal sufficiency review. The `CASEAPP-####` sequence below is reserved for government-facing compliance applications and insurance eligibility packets.

| Applicant record number | Applicant class | Intake source | Retention code |
|---|---|---|---|
| CASEAPP-7703 | Employer | Portal | GOV-RET-7 |
| CASEAPP-7704 | Employer | Portal | GOV-RET-7 |
| CASEAPP-7705 | Contractor | Portal | GOV-RET-7 |
| CASEAPP-7706 | Contractor | Mailroom | GOV-RET-7 |
| CASEAPP-7707 | Municipality | Portal | GOV-RET-9 |
| CASEAPP-7708 | Municipality | Portal | GOV-RET-9 |
| CASEAPP-7709 | Employer | Mailroom | GOV-RET-7 |
| CASEAPP-7710 | Employer | Portal | GOV-RET-7 |
| CASEAPP-7711 | Contractor | Portal | GOV-RET-7 |
| CASEAPP-7712 | Contractor | Portal | GOV-RET-7 |
| CASEAPP-7713 | Municipality | Mailroom | GOV-RET-9 |
| CASEAPP-7714 | Employer | Portal | GOV-RET-7 |
| CASEAPP-7715 | Employer | Portal | GOV-RET-7 |
| CASEAPP-7716 | Contractor | Mailroom | GOV-RET-7 |
| CASEAPP-7717 | Municipality | Portal | GOV-RET-9 |
| CASEAPP-7718 | Municipality | Portal | GOV-RET-9 |

## Application Date Calendar

Application dates are recorded as the date the complete packet was accepted for compliance screening. Dates in this table are formatted for the public-record export and match the legal calendar used by the docketing team.

| Application date | Calendar week | Intake batch | Notes |
|---|---:|---|---|
| February 7, 2027 | 6 | FEB27-A | Weekend portal carryover |
| February 8, 2027 | 6 | FEB27-A | Standard intake |
| February 9, 2027 | 6 | FEB27-A | Standard intake |
| February 10, 2027 | 6 | FEB27-B | Standard intake |
| February 11, 2027 | 6 | FEB27-B | Standard intake |
| February 12, 2027 | 6 | FEB27-B | Standard intake |
| February 13, 2027 | 6 | FEB27-C | Weekend portal carryover |
| February 14, 2027 | 7 | FEB27-C | Holiday-adjacent intake |
| February 15, 2027 | 7 | FEB27-C | Standard intake |
| February 16, 2027 | 7 | FEB27-D | Standard intake |
| February 17, 2027 | 7 | FEB27-D | Standard intake |
| February 18, 2027 | 7 | FEB27-D | Standard intake |
| February 19, 2027 | 7 | FEB27-E | Standard intake |
| February 20, 2027 | 7 | FEB27-E | Weekend portal carryover |
| February 21, 2027 | 8 | FEB27-E | Weekend portal carryover |
| February 22, 2027 | 8 | FEB27-F | Standard intake |

## Review Deadline Calendar

Review deadlines are calculated from the accepted application date, statutory response window, and any agency holiday adjustments. The dates below are used by the compliance dashboard and the legal hold tracker.

| Review deadline | Deadline type | Escalation tier | Calendar owner |
|---|---|---|---|
| March 8, 2027 | Initial determination | Tier 1 | Compliance desk |
| March 9, 2027 | Initial determination | Tier 1 | Compliance desk |
| March 10, 2027 | Initial determination | Tier 1 | Compliance desk |
| March 11, 2027 | Initial determination | Tier 1 | Compliance desk |
| March 12, 2027 | Initial determination | Tier 1 | Compliance desk |
| March 13, 2027 | Initial determination | Tier 2 | Legal operations |
| March 14, 2027 | Initial determination | Tier 2 | Legal operations |
| March 15, 2027 | Initial determination | Tier 2 | Legal operations |
| March 16, 2027 | Initial determination | Tier 2 | Legal operations |
| March 17, 2027 | Initial determination | Tier 2 | Legal operations |
| March 18, 2027 | Initial determination | Tier 3 | Agency liaison |
| March 19, 2027 | Initial determination | Tier 3 | Agency liaison |
| March 20, 2027 | Initial determination | Tier 3 | Agency liaison |
| March 21, 2027 | Initial determination | Tier 3 | Agency liaison |
| March 22, 2027 | Initial determination | Tier 3 | Agency liaison |
| March 23, 2027 | Initial determination | Tier 3 | Agency liaison |

## Completion Percentage Snapshot

Completion percentages represent the proportion of required compliance checklist items verified in the case packet. Percentages are rounded to one decimal place for dashboard consistency and are not used as legal determinations by themselves.

| Completion percentage | Checklist band | Dashboard color | Export bucket |
|---:|---|---|---|
| 43.5% | Evidence gathering | Amber | MID-40 |
| 43.7% | Evidence gathering | Amber | MID-40 |
| 43.9% | Evidence gathering | Amber | MID-40 |
| 44.1% | Evidence gathering | Amber | MID-40 |
| 44.3% | Evidence gathering | Amber | MID-40 |
| 44.5% | Evidence gathering | Amber | MID-40 |
| 44.7% | Evidence gathering | Amber | MID-40 |
| 44.9% | Evidence gathering | Amber | MID-40 |
| 45.1% | Evidence gathering | Amber | MID-40 |
| 45.3% | Evidence gathering | Amber | MID-40 |
| 45.5% | Evidence gathering | Amber | MID-40 |
| 45.7% | Evidence gathering | Amber | MID-40 |
| 45.9% | Evidence gathering | Amber | MID-40 |
| 46.1% | Evidence gathering | Amber | MID-40 |
| 46.3% | Evidence gathering | Amber | MID-40 |
| 46.5% | Evidence gathering | Amber | MID-40 |

## Static Reconciliation Notes

- Case references and applicant records are reconciled independently because a single applicant may have multiple compliance matters in different statutory lanes.
- Application dates and review deadlines are stored as display strings in the public-record export to preserve the official filing format.
- Completion percentages are generated from checklist metadata and may lag document upload status by one nightly batch.
- The register is intended for audit traceability, not for modifying case status or issuing determinations.

## Retention and Audit Handling

Records in this register fall under the government compliance retention schedule for administrative eligibility and workplace safety review. The audit binder preserves the identifier tables, date calendars, and completion snapshot as a point-in-time reference for internal quality assurance, insurer review, and public-record response preparation.
