# Referral Follow-Up Desk Reference

Service area: ambulatory referral coordination, authorization tracking, and specialty scheduling support. This reference is maintained for the administrative queue used by referral follow-up staff, call center liaisons, and clinic authorization coordinators. It is a static workspace artifact for routing, documentation, and queue normalization.

## Scope

The referral follow-up workspace covers outbound status checks, payer authorization verification, provider office callbacks, and specialty team handoffs. Entries in this document are not patient records and do not contain protected health information. Staff use the values below to keep internal notes consistent across scheduling, referral management, and payer portal documentation.

## Provider Callback Extension Directory

Use the extension token exactly as listed when documenting a provider-office callback route. These extensions are maintained by the referral operations desk and may map to shared lines, voicemail boxes, or clinic liaison pools.

| Extension | Desk label | Typical use |
|---|---|---|
| ext1648 | North intake liaison | New referral receipt confirmation |
| ext1651 | Cardiology records desk | Missing EKG or echo documentation |
| ext1654 | Orthopedics scheduling | Appointment availability checks |
| ext1657 | Neurology referral desk | Prior imaging and consult status |
| ext1660 | Pulmonary coordinator | Authorization and PFT packet review |
| ext1663 | Endocrine clinic line | Lab attachment confirmation |
| ext1666 | Gastroenterology intake | Procedure referral triage |
| ext1669 | Provider callback pool | Follow-up on pending specialty referral |
| ext1672 | Rheumatology coordinator | Outside note reconciliation |
| ext1675 | Dermatology scheduling | Biopsy referral status |
| ext1678 | ENT referral desk | Audiology attachment review |
| ext1681 | Urology intake | Imaging and lab packet confirmation |
| ext1684 | Ophthalmology coordinator | Retinal referral routing |
| ext1687 | Pain management desk | Conservative therapy documentation |
| ext1690 | Vascular clinic liaison | Duplex report confirmation |
| ext1693 | Sleep medicine intake | Study order and authorization status |

## Authorization Duration Reference

Referral notes should preserve the authorized duration exactly as shown on the payer response or authorization letter. The following common duration phrases are normalized for internal queue filters and reporting. Do not convert visits to months or sessions unless the payer document explicitly uses that wording.

| Authorized duration | Queue category | Notes |
|---|---|---|
| 1 visit | Single consult | Initial evaluation only |
| 2 visits | Limited follow-up | Consult plus one return |
| 3 visits | Short episode | Common for diagnostic review |
| 4 visits | Standard short authorization | Often used for therapy-adjacent specialties |
| 5 visits | Extended consult series | Requires expiration date review |
| 6 visits | Standard specialty authorization | Common referral follow-up allowance |
| 7 visits | Expanded episode | Verify service dates carefully |
| 8 visits | Therapy-style authorization | May require discipline-specific notes |
| 9 visits | Multi-visit authorization | Confirm remaining count before scheduling |
| 10 visits | High-volume authorization | Track utilization in referral comments |
| 11 visits | Extended authorization | Review payer portal for caps |
| 12 visits | Annualized episode | Often paired with date range limits |
| 13 visits | Exception authorization | Confirm payer letter attachment |
| 14 visits | Exception authorization | Escalate only if mismatch appears |
| 15 visits | Long episode | Monitor expiration and remaining visits |
| 16 visits | Long episode | Requires careful utilization tracking |

## Provider Name Spelling Index

The spelling index is used when a provider name is dictated, faxed with low image quality, or entered inconsistently across payer and scheduling systems. Store the spaced-letter sequence in administrative notes only when needed to disambiguate a provider record.

| Spelled sequence | Provider display label | Specialty context |
|---|---|---|
| A R M E N T A | Armenta | Primary care referral source |
| B E L T R A N | Beltran | Community clinic provider |
| C H A V E Z | Chavez | Family medicine provider |
| D E L A C R U Z | De La Cruz | Internal medicine provider |
| E S C O B A R | Escobar | Pediatric referral source |
| F A R I A S | Farias | Urgent care provider |
| G A L V E Z | Galvez | Hospitalist referral source |
| H E R R E R A | Herrera | Primary care provider |
| I B A R R A | Ibarra | Community health provider |
| J I M E N E Z | Jimenez | Family medicine provider |
| V I K L A R K | Viklark | Specialty referral provider |
| K A P L A N | Kaplan | Internal medicine provider |
| L O Z A N O | Lozano | Primary care provider |
| M E N D O Z A | Mendoza | Community clinic provider |
| N A V A R R O | Navarro | Pediatric provider |
| O R T E G A | Ortega | Family medicine provider |

## Specialty Team Routing Matrix

Specialty team names are written in lowercase in queue tags to match the referral management system. The team name should reflect the operational owner of the next action, not necessarily the clinical specialty on the referral.

| Team name | Queue ownership | Common referral follow-up reason |
|---|---|---|
| access coordination | Central access | Appointment availability and scheduling barriers |
| authorization review | Auth desk | Payer approval mismatch or missing authorization |
| benefits verification | Eligibility desk | Coverage or plan restriction review |
| care navigation | Navigation team | Patient outreach and appointment readiness |
| chart abstraction | Records team | Missing clinical documentation extraction |
| claims liaison | Revenue support | Claim-linked referral questions |
| clinical triage | Nurse triage | Medical necessity or urgency review |
| cloud escalation | Systems support | Referral platform routing or queue visibility issue |
| community outreach | Outreach desk | External provider communication |
| contract review | Network operations | Out-of-network or contract limitation review |
| document intake | Fax and scan team | Incoming referral packet indexing |
| eligibility support | Eligibility desk | Active coverage confirmation |
| imaging coordination | Imaging desk | Prior imaging report or disc coordination |
| network resolution | Network operations | Provider directory or network status issue |
| payer followup | Authorization desk | Portal status check or payer callback |
| scheduling support | Scheduling desk | Appointment booking and template access |

## Referral Follow-Up Note Template

Use concise administrative language in referral notes. The template below is intended for internal queue consistency and should not be copied into patient-facing communications.

```text
Referral follow-up status:
- Contact route:
- Provider office response:
- Authorization status:
- Authorized duration:
- Specialty team owner:
- Next administrative milestone:
- Supporting document location:
```

## Queue Status Values

The referral management workspace uses the following status values for non-clinical follow-up. These values are separate from clinical triage outcomes.

| Status value | Meaning |
|---|---|
| new referral received | Referral packet has been indexed but not reviewed |
| awaiting provider callback | Provider office response is pending |
| awaiting payer response | Authorization or eligibility response is pending |
| missing clinical notes | Required notes are absent or incomplete |
| missing diagnostic report | Imaging, lab, or procedure report is absent |
| authorization verified | Authorization details have been confirmed |
| scheduling ready | Referral can proceed to scheduling |
| patient outreach pending | Patient contact attempt is needed |
| external office follow-up | Outside office must provide clarification |
| team handoff complete | Ownership has moved to another internal team |
| closed duplicate | Duplicate referral has been closed administratively |
| closed no action | No further administrative action is required |

## Documentation Standards

Administrative notes should include the date of contact, the source of the information, and the next operational owner. Avoid abbreviations that are not used in the referral management system. When a payer portal and a provider office give conflicting information, record both sources and assign the queue to the team responsible for reconciliation.

For authorization entries, preserve the payer wording for visit count, date range, and service category. For provider names, use the scheduling system display name unless a spelling index entry is needed to resolve ambiguity. For team routing, use the lowercase team name from the routing matrix.

## Audit and Maintenance

This document is reviewed monthly by referral operations. Extension ownership is validated against the call routing export. Authorization duration phrases are compared with payer portal examples. Provider spelling entries are updated only when repeated ambiguity appears in referral notes. Specialty team names are synchronized with queue tags in the referral management system.

Change history is maintained in the administrative workspace repository under the referral-follow-up reference folder. Retired values remain in historical notes but should not be used for new queue entries unless they still appear in an active payer or provider-office document.
