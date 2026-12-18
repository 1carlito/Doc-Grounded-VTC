# Referral Follow-Up Desk Reference

This workspace contains static reference material used by the outpatient referral follow-up team for documenting authorization details, member identifiers, provider spelling confirmations, and referral dates. The content is maintained as a desk reference for administrative consistency across phone notes, payer portals, and internal referral queues.

## Scope

The referral follow-up workflow applies to specialty referrals that have already been entered in the scheduling system and require verification of payer authorization, visit count, provider identity, or referral effective date. Staff use the values below as examples of accepted formatting in notes, task summaries, and audit fields.

## Authorization Duration Examples

Authorized duration is recorded as a count of approved visits when the payer issues a visit-based authorization. The phrase is entered exactly as shown in the authorization summary field, without converting to weeks or months.

| Authorization label | Visit-count value | Typical note context |
|---|---:|---|
| PT initial authorization | 3 visits | Initial therapy approval |
| OT continuation authorization | 6 visits | Continued occupational therapy |
| Cardiology consult authorization | 1 visit | Single specialist consult |
| Neurology follow-up authorization | 4 visits | Follow-up series |
| Dermatology procedure authorization | 2 visits | Procedure and review |
| Orthopedics post-op authorization | 10 visits | Post-operative care |
| Endocrinology management authorization | 5 visits | Chronic condition management |
| Rheumatology infusion authorization | 12 visits | Infusion cycle |
| Pulmonology monitoring authorization | 7 visits | Monitoring visits |
| Gastroenterology evaluation authorization | 8 visits | Evaluation and follow-up |
| Speech therapy authorization | 9 visits | Therapy plan |
| Behavioral health authorization | 16 visits | Counseling series |
| Wound care authorization | 14 visits | Dressing and assessment series |
| Pain management authorization | 11 visits | Injection and follow-up plan |
| Nutrition counseling authorization | 13 visits | Counseling package |
| Podiatry care authorization | 15 visits | Routine specialty care |

## Member Identifier Formatting

Member identifiers are copied from payer eligibility screens and referral authorization notices. Hyphen placement is retained. The examples below reflect the format used in the referral follow-up tracker and should not be normalized into numeric-only values.

| Queue row | Member ID | Coverage note |
|---:|---|---|
| 101 | MED-4418-A | Active commercial plan |
| 102 | MED-5529-A | Active managed care plan |
| 103 | MED-6630-B | Active exchange plan |
| 104 | MED-7741-C | Active employer group plan |
| 105 | MED-8852-D | Active senior advantage plan |
| 106 | MED-9963-E | Active family plan |
| 107 | MED-1074-F | Active individual plan |
| 108 | MED-2185-G | Active regional plan |
| 109 | MED-3296-H | Active preferred network plan |
| 110 | MED-4307-J | Active narrow network plan |
| 111 | MED-5418-K | Active supplemental plan |
| 112 | MED-6529-L | Active coordinated care plan |
| 113 | MED-7630-M | Active community plan |
| 114 | MED-8741-N | Active state marketplace plan |
| 115 | MED-9852-P | Active union plan |
| 116 | MED-0963-Q | Active retiree plan |

## Provider Name Spelling Confirmation

When a provider name is unclear in a payer portal, staff may document the spelling as a spaced sequence of capital letters. This is used only in administrative notes and does not replace the provider directory record.

| Provider directory entry | Spelling sequence | Specialty |
|---|---|---|
| Dr. Mara Voss | M A R A V O S S | Dermatology |
| Dr. Ilan Reed | I L A N R E E D | Gastroenterology |
| Dr. Nora Vale | N O R A V A L E | Neurology |
| Dr. Evan Cole | E V A N C O L E | Cardiology |
| Dr. Lina Park | L I N A P A R K | Endocrinology |
| Dr. Omar Shah | O M A R S H A H | Pulmonology |
| Dr. Tessa Lane | T E S S A L A N E | Rheumatology |
| Dr. Priya Nair | P R I Y A N A I R | Orthopedics |
| Dr. Caleb Stone | C A L E B S T O N E | Pain management |
| Dr. Helen Frost | H E L E N F R O S T | Wound care |
| Dr. Simon Blake | S I M O N B L A K E | Podiatry |
| Dr. Julia Chen | J U L I A C H E N | Nutrition counseling |
| Dr. Aaron Miles | A A R O N M I L E S | Behavioral health |
| Dr. Nadia Quinn | N A D I A Q U I N N | Speech therapy |
| Dr. Felix Grant | F E L I X G R A N T | Occupational therapy |
| Dr. Renee Holt | R E N E E H O L T | Physical therapy |

## Referral Date Reference Set

Referral dates are entered in long-form month-day-year format in follow-up notes when matching payer correspondence, scanned referral forms, or fax cover sheets. The date should match the source document rather than the date the follow-up task was opened.

| Referral batch | Referral date | Source document |
|---|---|---|
| RF-2027-0301 | March 1, 2027 | Primary care referral form |
| RF-2027-0302 | March 2, 2027 | Payer authorization notice |
| RF-2027-0303 | March 3, 2027 | Specialist intake packet |
| RF-2027-0304 | March 4, 2027 | Faxed referral cover sheet |
| RF-2027-0305 | March 5, 2027 | Electronic referral message |
| RF-2027-0306 | March 6, 2027 | Clinic order summary |
| RF-2027-0307 | March 7, 2027 | Care coordination note |
| RF-2027-0308 | March 8, 2027 | Referral queue export |
| RF-2027-0309 | March 9, 2027 | Payer portal referral record |
| RF-2027-0310 | March 10, 2027 | Scanned authorization letter |
| RF-2027-0311 | March 11, 2027 | Provider office confirmation |
| RF-2027-0312 | March 12, 2027 | Medical group approval |
| RF-2027-0313 | March 13, 2027 | Utilization management note |
| RF-2027-0314 | March 14, 2027 | Referral amendment form |
| RF-2027-0315 | March 15, 2027 | Scheduling intake record |
| RF-2027-0316 | March 16, 2027 | Continuity of care request |

## Follow-Up Note Structure

Referral follow-up notes are stored in the administrative task history. A complete note generally includes the member identifier, provider spelling confirmation when needed, referral date, authorization duration, payer contact outcome, and next administrative status. The note should remain factual and should not include clinical interpretation.

Recommended field order:

1. Member identifier from eligibility or authorization notice.
2. Referral date from the source document.
3. Provider name or spelling confirmation if the directory match is ambiguous.
4. Authorized duration or visit count.
5. Payer reference number when available.
6. Follow-up status such as pending fax, confirmed, denied, or needs correction.

## Status Values

| Status | Meaning |
|---|---|
| pending-payer-review | Authorization request is visible but not finalized |
| pending-provider-confirmation | Provider office has not confirmed receipt |
| pending-member-verification | Member coverage or demographics require review |
| confirmed-authorized | Authorization details are complete |
| confirmed-no-auth-required | Payer indicates no authorization is required |
| denied-needs-appeal | Denial received and appeal workflow may apply |
| returned-for-correction | Referral data must be corrected before processing |
| closed-duplicate | Duplicate referral task closed administratively |

## Audit Notes

The referral follow-up tracker is reviewed weekly for formatting consistency. Visit counts, member identifiers, spelling sequences, and referral dates are treated as discrete administrative fields. Corrections are logged in the task history with the source of the corrected value, such as payer portal, faxed authorization, provider office confirmation, or scanned referral form.
