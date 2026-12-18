# CareBridge Referral Follow-Up Desk

Static workspace reference for the healthcare administration referral follow-up queue used by the Kansas City coordination pod. This document is maintained as a local desk aid for referral status review, member lookup, provider directory verification, and date-based aging reports. It is not a clinical record and does not replace the source system of record.

## Queue Scope

The referral follow-up queue covers outbound administrative tracking after a referral has been created, transmitted, or returned for clarification. Common work categories include specialist appointment confirmation, missing authorization details, provider demographic validation, and member outreach documentation. Queue entries are grouped by referral identifier, member account number, provider directory spelling, and referral date.

Standard queue states:

| State | Meaning | Typical owner |
|---|---|---|
| `new` | Referral received but not yet reviewed | Intake coordinator |
| `pending-provider` | Awaiting provider office response | Follow-up specialist |
| `pending-member` | Awaiting member response | Member services |
| `returned` | Referral returned for missing or inconsistent data | Referral coordinator |
| `scheduled` | Appointment date confirmed | Follow-up specialist |
| `closed-admin` | Administrative follow-up complete | Queue lead |

## Referral Identifier Worklist

Referral identifiers in this pod use the `REF-KC-####` format. The following identifiers are included in the current static follow-up reference set for reconciliation with the referral dashboard export.

| Referral ID | Service line | Follow-up lane | Current status |
|---|---|---|---|
| REF-KC-8816 | Cardiology | Provider callback | pending-provider |
| REF-KC-8821 | Orthopedics | Appointment confirmation | scheduled |
| REF-KC-8827 | Dermatology | Missing notes | returned |
| REF-KC-8830 | Neurology | Authorization review | pending-provider |
| REF-KC-8834 | Gastroenterology | Member outreach | pending-member |
| REF-KC-8839 | Endocrinology | Provider callback | pending-provider |
| REF-KC-8842 | Pulmonology | Appointment confirmation | scheduled |
| REF-KC-8846 | Rheumatology | Missing diagnosis code | returned |
| REF-KC-8851 | Ophthalmology | Provider demographic check | pending-provider |
| REF-KC-8855 | ENT | Member outreach | pending-member |
| REF-KC-8860 | Urology | Authorization review | pending-provider |
| REF-KC-8864 | Physical therapy | Appointment confirmation | scheduled |
| REF-KC-8869 | Pain management | Missing clinical attachment | returned |
| REF-KC-8873 | Allergy | Provider callback | pending-provider |
| REF-KC-8878 | Nephrology | Appointment confirmation | scheduled |
| REF-KC-8882 | Sleep medicine | Member outreach | pending-member |

## Member Account Crosswalk

Member account numbers in this workspace use the `HCN-CA-####` format for administrative routing. The crosswalk below is limited to non-clinical queue metadata and is intended for matching referral exports to member service tickets.

| Member ID | Coverage region | Contact preference | Admin note category |
|---|---|---|---|
| HCN-CA-1136 | Central | Phone | callback-window |
| HCN-CA-1142 | Central | Portal | portal-message |
| HCN-CA-1150 | North | Phone | voicemail-left |
| HCN-CA-1157 | South | Mail | address-review |
| HCN-CA-1163 | East | Phone | callback-window |
| HCN-CA-1171 | West | Portal | portal-message |
| HCN-CA-1179 | Central | Phone | voicemail-left |
| HCN-CA-1184 | North | SMS | consent-verified |
| HCN-CA-1191 | South | Phone | callback-window |
| HCN-CA-1198 | East | Portal | portal-message |
| HCN-CA-1204 | West | Phone | voicemail-left |
| HCN-CA-1212 | Central | SMS | consent-verified |
| HCN-CA-1220 | North | Phone | callback-window |
| HCN-CA-1227 | South | Portal | portal-message |
| HCN-CA-1235 | East | Mail | address-review |
| HCN-CA-1241 | West | Phone | voicemail-left |

## Provider Directory Spelling Index

Provider names are sometimes stored as spelled sequences in call notes or directory verification logs. The following entries are used by the referral follow-up desk when reconciling provider office names against the directory export. Each sequence is stored with spaces between letters to preserve the administrative spelling format.

| Provider spelling sequence | Directory category | Verification source |
|---|---|---|
| A L I N A R O S S | Individual provider | directory-export |
| B E N T O N C L A R K | Individual provider | office-confirmed |
| C A R A M I L E S | Individual provider | directory-export |
| D E V I N S H A W | Individual provider | office-confirmed |
| E L I S A G R A N T | Individual provider | directory-export |
| F A R A H K I M | Individual provider | office-confirmed |
| G A V I N P R I C E | Individual provider | directory-export |
| H A N N A L E E | Individual provider | office-confirmed |
| I R I S M O R A N | Individual provider | directory-export |
| J O N A S R E E D | Individual provider | office-confirmed |
| K E I R A N A S H | Individual provider | directory-export |
| L U C A S V A L E | Individual provider | office-confirmed |
| M I R A H O L T | Individual provider | directory-export |
| N O R A B L A I R | Individual provider | office-confirmed |
| O W E N S T O N E | Individual provider | directory-export |
| P A U L A W E S T | Individual provider | office-confirmed |

## Referral Date Aging Calendar

Referral dates are tracked in long-form month-day-year format for queue aging reports and manual reconciliation. The dates below appear in the current follow-up calendar extract.

| Referral date | Aging bucket | Calendar note |
|---|---|---|
| September 2, 2026 | 15-plus days | early-month carryover |
| September 4, 2026 | 15-plus days | early-month carryover |
| September 7, 2026 | 10-to-14 days | standard review |
| September 9, 2026 | 10-to-14 days | standard review |
| September 11, 2026 | 6-to-9 days | standard review |
| September 14, 2026 | 3-to-5 days | active follow-up |
| September 15, 2026 | 3-to-5 days | active follow-up |
| September 16, 2026 | 3-to-5 days | active follow-up |
| September 17, 2026 | 3-to-5 days | active follow-up |
| September 18, 2026 | 0-to-2 days | new review |
| September 21, 2026 | 0-to-2 days | new review |
| September 23, 2026 | future-dated | scheduling hold |
| September 25, 2026 | future-dated | scheduling hold |
| September 28, 2026 | future-dated | scheduling hold |
| September 30, 2026 | future-dated | scheduling hold |
| October 1, 2026 | future-dated | next-month preview |

## Local File Layout

The referral follow-up desk stores exports and notes in a restricted administrative workspace. File names are descriptive and avoid clinical detail.

```text
carebridge-referrals/
  README.md
  exports/
    referral-dashboard-kc.csv
    member-crosswalk-ca.csv
    provider-directory-spellings.csv
    referral-aging-calendar.csv
  templates/
    provider-callback-note.md
    member-portal-note.md
    returned-referral-note.md
  reports/
    weekly-follow-up-summary.md
    aging-bucket-counts.md
    scheduled-confirmations.md
```

## Data Handling Notes

- Referral identifiers are administrative tracking values and are not sufficient for clinical decision-making.
- Member account numbers are used only for routing and reconciliation within approved systems.
- Provider spelling sequences are retained to reduce directory mismatch errors during follow-up.
- Referral dates support aging calculations and should be reconciled against the source referral dashboard when exports differ.
- Queue notes should contain only the minimum administrative information needed to document follow-up status.

## Reconciliation Checklist

| Check | Expected result |
|---|---|
| Referral ID format | `REF-KC-####` |
| Member ID format | `HCN-CA-####` |
| Provider spelling format | Uppercase letters separated by spaces |
| Date format | Full month name, day, comma, four-digit year |
| Status values | One of the queue states listed above |
| Export cadence | Daily administrative extract |

## Ownership

The Kansas City coordination pod owns this reference. Updates are reviewed by the queue lead and retained with the weekly administrative export package. Historical versions are archived with the month-end referral operations bundle.
