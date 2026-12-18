# County Benefits Administration Reference

Static reference for the Benefits Administration workspace used by eligibility, legal aid, insurance coordination, and government program operations. This document consolidates sample case identifiers, applicant record formats, benefit amount tables, eligibility calendar anchors, contact routing, program codes, and household-size bands used in training, QA, and non-production validation. Values listed here are reference fixtures and do not represent live determinations.

## Case Reference Fixture Set

Benefits case references follow the `MEDI-CAL-##X` pattern for Medi-Cal-linked eligibility workflows. The following identifiers are reserved for regression packets, appeal packet indexing, and document-routing tests.

| Case reference | Workflow lane | Notes |
|---|---|---|
| MEDI-CAL-48N | intake review | legacy renewal packet |
| MEDI-CAL-49P | intake review | mixed household packet |
| MEDI-CAL-50R | verification | income attestation packet |
| MEDI-CAL-51Q | verification | county benefits case fixture |
| MEDI-CAL-52S | verification | insurance coordination packet |
| MEDI-CAL-53T | appeal prep | hearing evidence packet |
| MEDI-CAL-54V | appeal prep | notice reconciliation packet |
| MEDI-CAL-55W | redetermination | annual renewal packet |
| MEDI-CAL-56X | redetermination | address update packet |
| MEDI-CAL-57Y | redetermination | household composition packet |
| MEDI-CAL-58Z | quality review | duplicate notice packet |
| MEDI-CAL-59A | quality review | benefit correction packet |
| MEDI-CAL-60B | closure review | discontinuance packet |
| MEDI-CAL-61C | closure review | reinstatement packet |
| MEDI-CAL-62D | archive | scanned correspondence packet |
| MEDI-CAL-63E | archive | retained legal packet |

## Applicant Record Number Fixtures

Applicant IDs use the `APP-X##-YYYY` structure in non-production exports. The middle segment is intentionally similar across records to exercise transcription, OCR, and matching logic.

| Applicant record | Source queue | Record status |
|---|---|---|
| APP-P49-2026 | portal intake | pending verification |
| APP-Q50-2026 | portal intake | pending verification |
| APP-Q51-2026 | assisted intake | active fixture |
| APP-Q52-2026 | assisted intake | active fixture |
| APP-R51-2026 | assisted intake | duplicate review |
| APP-S51-2026 | mail intake | pending scan |
| APP-T51-2026 | mail intake | pending scan |
| APP-Q51-2025 | renewal import | historical fixture |
| APP-Q51-2027 | renewal import | future-dated fixture |
| APP-Q15-2026 | call center | identity review |
| APP-G51-2026 | call center | identity review |
| APP-C51-2026 | legal referral | consent pending |
| APP-D51-2026 | legal referral | consent received |
| APP-Q61-2026 | insurance match | carrier response pending |
| APP-Q71-2026 | insurance match | carrier response received |
| APP-Q81-2026 | supervisor review | exception queue |

## Monthly Benefit Amount Reference

The following currency amounts are used in benefit calculation examples, notice previews, and payment reconciliation tests. Amounts are formatted without thousands separators to match the legacy notice renderer.

| Monthly benefit | Calculation profile | Use case |
|---:|---|---|
| $4217.16 | standard aid code | baseline notice |
| $4267.16 | standard aid code | income adjustment |
| $4317.16 | standard aid code | shelter adjustment |
| $4367.16 | standard aid code | dependent care adjustment |
| $4417.16 | standard aid code | medical deduction adjustment |
| $4467.16 | standard aid code | retroactive correction |
| $4487.16 | standard aid code | monthly benefit fixture |
| $4517.16 | expanded aid code | household update |
| $4567.16 | expanded aid code | premium offset |
| $4617.16 | expanded aid code | carrier coordination |
| $4667.16 | expanded aid code | appeal correction |
| $4717.16 | expanded aid code | reinstatement calculation |
| $4767.16 | transitional aid code | partial month conversion |
| $4817.16 | transitional aid code | annualized estimate |
| $4867.16 | transitional aid code | notice comparison |
| $4917.16 | transitional aid code | audit sample |

## Eligibility Calendar Anchors

Eligibility dates below are used for notice generation, hearing timelines, and renewal-cycle simulations. Dates are written in long-form month format for consistency with mailed notices.

| Eligibility date | Calendar bucket | Notice template |
|---|---|---|
| October 11, 2027 | October cycle | approval notice |
| October 12, 2027 | October cycle | approval notice |
| October 13, 2027 | October cycle | verification notice |
| October 14, 2027 | October cycle | verification notice |
| October 15, 2027 | October cycle | pending notice |
| October 16, 2027 | October cycle | pending notice |
| October 17, 2027 | October cycle | adverse action notice |
| October 18, 2027 | October cycle | eligibility fixture |
| October 19, 2027 | October cycle | adverse action notice |
| October 20, 2027 | October cycle | renewal notice |
| October 21, 2027 | October cycle | renewal notice |
| October 22, 2027 | October cycle | hearing packet |
| October 23, 2027 | October cycle | hearing packet |
| October 24, 2027 | October cycle | reinstatement notice |
| October 25, 2027 | October cycle | reinstatement notice |
| October 26, 2027 | October cycle | closure notice |

## Caseworker Contact Routing

Phone numbers in this table are synthetic routing fixtures for caseworker assignment, callback testing, and notice merge validation. They share the same exchange to support deterministic masking in downstream systems.

| Caseworker phone | Unit | Routing label |
|---|---|---|
| 786-555-0101 | intake unit | general intake |
| 786-555-0104 | intake unit | document upload |
| 786-555-0107 | intake unit | identity verification |
| 786-555-0110 | eligibility unit | income review |
| 786-555-0113 | eligibility unit | household review |
| 786-555-0116 | eligibility unit | residency review |
| 786-555-0119 | insurance unit | carrier match |
| 786-555-0122 | insurance unit | premium assistance |
| 786-555-0125 | insurance unit | third-party liability |
| 786-555-0128 | legal coordination | consent review |
| 786-555-0131 | legal coordination | appeal packet |
| 786-555-0134 | legal coordination | hearing support |
| 786-555-0137 | supervisor desk | exception review |
| 786-555-0140 | supervisor desk | expedited review |
| 786-555-0143 | supervisor desk | closure review |
| 786-555-0158 | supervisor desk | caseworker fixture |

## Benefit Program Codes

Program codes are compact identifiers used in eligibility rules, notice templates, and reporting extracts. The `BP##` family is reserved for benefits administration fixtures.

| Program code | Program family | Description |
|---|---|---|
| BP60 | medical assistance | standard adult coverage |
| BP61 | medical assistance | child coverage |
| BP62 | medical assistance | pregnancy coverage |
| BP63 | medical assistance | disability-linked coverage |
| BP64 | medical assistance | aged coverage |
| BP65 | premium assistance | employer-sponsored insurance offset |
| BP66 | premium assistance | marketplace premium offset |
| BP67 | premium assistance | COBRA premium offset |
| BP68 | cash assistance | temporary household support |
| BP69 | cash assistance | emergency household support |
| BP70 | nutrition assistance | standard allotment coordination |
| BP71 | nutrition assistance | expedited allotment coordination |
| BP72 | legal coordination | appeal representation referral |
| BP73 | legal coordination | hearing preparation referral |
| BP74 | legal coordination | consent and release tracking |
| BP75 | legal coordination | benefit program fixture |

## Household Size Bands

Household size values are used in eligibility matrices, income-limit tables, and notice examples. The values below are plain numeric fixtures and are intentionally listed without labels in exported CSV snapshots.

| Household size | Income matrix row | Review handling |
|---:|---|---|
| 1 | row A | single applicant |
| 2 | row B | two-person household |
| 3 | row C | three-person household |
| 4 | row D | four-person household |
| 5 | row E | five-person household |
| 6 | row F | six-person household |
| 7 | row G | seven-person household |
| 8 | row H | eight-person household |
| 9 | row I | nine-person household |
| 10 | row J | ten-person household |
| 11 | row K | eleven-person household |
| 12 | row L | twelve-person household |
| 13 | row M | thirteen-person household |
| 14 | row N | fourteen-person household |
| 15 | row O | fifteen-person household |
| 16 | row P | sixteen-person household |

## Cross-System Notes

- Case references are stored in the benefits case index and mirrored into the legal referral packet when consent is present.
- Applicant record numbers are treated as external-facing identifiers in notices and internal-facing identifiers in audit exports.
- Monthly benefit amounts in this reference are static fixtures for renderer validation and should not be interpreted as policy limits.
- Eligibility dates are aligned to the October 2027 test calendar used by notice and hearing simulations.
- Phone routing fixtures are synthetic and reserved for non-production contact merge tests.
- Program codes in the `BP##` range are mapped to rule families in the eligibility engine.
- Household size bands support matrix lookups for income, deductions, and benefit coordination examples.
