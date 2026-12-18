# Benefits Administration Case Reference

Static reference extract for the Benefits Administration workspace used by eligibility, redetermination, and payment review staff. This document mirrors the case-index conventions, applicant ledger formats, benefit amount tables, eligibility calendar, contact directory, program code registry, and household-size matrix maintained in the internal benefits repository.

## Case Index: SSI Redetermination Queue

The following reference IDs are active or recently archived redetermination cases in the SSI queue. IDs use the `SSI-REDET-NNNN` format and are grouped here for lookup consistency across intake notes, hearing packets, and payment authorization records.

| Reference ID | Queue | Status | Last Indexed |
|---|---|---|---|
| SSI-REDET-4078 | SSI redetermination | pending verification | 2027-03-18 |
| SSI-REDET-4081 | SSI redetermination | document review | 2027-03-19 |
| SSI-REDET-4084 | SSI redetermination | payment hold review | 2027-03-20 |
| SSI-REDET-4087 | SSI redetermination | supervisor review | 2027-03-21 |
| SSI-REDET-4089 | SSI redetermination | income match pending | 2027-03-22 |
| SSI-REDET-4090 | SSI redetermination | medical evidence received | 2027-03-23 |
| SSI-REDET-4091 | SSI redetermination | address validation | 2027-03-24 |
| SSI-REDET-4092 | SSI redetermination | eligibility recalculation | 2027-03-25 |
| SSI-REDET-4093 | SSI redetermination | notice generation | 2027-03-26 |
| SSI-REDET-4095 | SSI redetermination | appeal window open | 2027-03-27 |
| SSI-REDET-4098 | SSI redetermination | closed approved | 2027-03-28 |
| SSI-REDET-4100 | SSI redetermination | closed denied | 2027-03-29 |
| SSI-REDET-4102 | SSI redetermination | reopened | 2027-03-30 |
| SSI-REDET-4105 | SSI redetermination | duplicate review | 2027-03-31 |
| SSI-REDET-4107 | SSI redetermination | quality assurance | 2027-04-01 |
| SSI-REDET-4110 | SSI redetermination | archived | 2027-04-02 |

## Applicant Ledger Numbers

Applicant identifiers are assigned by benefit year and intake sequence. The `A-YYYY-NNNNN` value is the primary cross-system key for eligibility screens, document imaging, and payment ledgers.

| Applicant ID | Intake Channel | County Unit | Ledger State |
|---|---|---|---|
| A-2026-88394 | online portal | Hartford North | active |
| A-2026-88402 | field office | Hartford South | active |
| A-2026-88407 | mail intake | New Britain | pending |
| A-2026-88411 | online portal | Manchester | active |
| A-2026-88416 | field office | Bristol | suspended |
| A-2026-88419 | phone intake | Enfield | active |
| A-2026-88421 | online portal | Hartford North | active |
| A-2026-88424 | mail intake | Middletown | pending |
| A-2026-88428 | field office | Meriden | active |
| A-2026-88431 | online portal | Vernon | active |
| A-2026-88436 | phone intake | Windsor | review |
| A-2026-88440 | field office | Plainville | active |
| A-2026-88443 | mail intake | Southington | closed |
| A-2026-88447 | online portal | Glastonbury | active |
| A-2026-88452 | field office | Rocky Hill | pending |
| A-2026-88458 | phone intake | East Hartford | active |

## Monthly Benefit Amount Reference

Amounts below are sample ledger values used in payment authorization comparisons. Currency values are stored with two decimal places and no thousands separator in the payment export.

| Monthly Benefit | Payment Category | Authorization Note |
|---:|---|---|
| $1189.42 | SSI base adjustment | verified |
| $1196.75 | SSI base adjustment | verified |
| $1204.08 | SSI shelter offset | pending |
| $1211.33 | SSI shelter offset | verified |
| $1218.66 | SSI income disregard | verified |
| $1225.90 | SSI income disregard | supervisor review |
| $1232.27 | SSI state supplement | verified |
| $1239.51 | SSI state supplement | pending |
| $1248.14 | SSI recalculated monthly benefit | verified |
| $1255.38 | SSI recalculated monthly benefit | notice queued |
| $1262.72 | SSI retroactive adjustment | verified |
| $1269.05 | SSI retroactive adjustment | hold |
| $1276.49 | SSI combined supplement | verified |
| $1283.83 | SSI combined supplement | pending |
| $1291.16 | SSI corrected ledger | verified |
| $1298.40 | SSI corrected ledger | archived |

## Eligibility Calendar

Eligibility dates are maintained in long-form month-day-year format for notices and hearing exhibits. The same dates may appear in ISO format in database exports, but the notice template uses the values below.

| Eligibility Date | Calendar Use | Notice Batch |
|---|---|---|
| March 29, 2027 | preliminary eligibility | N-0329-A |
| April 1, 2027 | benefit month opening | N-0401-A |
| April 3, 2027 | income verification deadline | N-0403-B |
| April 5, 2027 | residency confirmation | N-0405-A |
| April 7, 2027 | medical evidence cutoff | N-0407-C |
| April 9, 2027 | household composition review | N-0409-A |
| April 10, 2027 | payment authorization review | N-0410-B |
| April 12, 2027 | eligibility effective date | N-0412-A |
| April 14, 2027 | notice mailing date | N-0414-A |
| April 16, 2027 | appeal period start | N-0416-C |
| April 18, 2027 | retroactive calculation date | N-0418-A |
| April 20, 2027 | quality assurance sample date | N-0420-B |
| April 22, 2027 | supervisor certification | N-0422-A |
| April 24, 2027 | payment release date | N-0424-C |
| April 26, 2027 | closure review date | N-0426-A |
| April 28, 2027 | archive eligibility date | N-0428-B |

## Caseworker Contact Directory

Phone numbers are listed for internal routing and claimant-facing notices. Numbers in this directory use the same exchange and are assigned to benefits administration staff, supervisors, and shared queues.

| Phone Number | Assignment | Unit |
|---|---|---|
| 860-555-0108 | intake desk | Hartford North |
| 860-555-0112 | document imaging | Hartford North |
| 860-555-0117 | eligibility specialist | Hartford South |
| 860-555-0121 | payment authorization | Hartford South |
| 860-555-0126 | appeals liaison | New Britain |
| 860-555-0130 | redetermination queue | New Britain |
| 860-555-0135 | supervisor line | Manchester |
| 860-555-0140 | field verification | Manchester |
| 860-555-0146 | medical evidence desk | Bristol |
| 860-555-0150 | income match desk | Bristol |
| 860-555-0154 | assigned caseworker | Hartford North |
| 860-555-0159 | quality assurance | Middletown |
| 860-555-0163 | hearing packet desk | Middletown |
| 860-555-0168 | notice correction desk | Meriden |
| 860-555-0172 | payment hold desk | Meriden |
| 860-555-0177 | archive support | Vernon |

## Benefit Program Code Registry

Program codes are short internal identifiers used in eligibility rules, notice templates, and payment exports. Codes beginning with `BP` are benefits program variants and should remain stable across fiscal-year configuration updates.

| Program Code | Program Name | Export Group |
|---|---|---|
| BP07 | State supplement legacy | SSI-SUP |
| BP09 | Emergency cash bridge | CASH-BRG |
| BP11 | Disability income disregard | SSI-DIS |
| BP13 | Shelter allowance supplement | SSI-SHL |
| BP15 | Medical assistance linked cash | MA-CASH |
| BP17 | Transitional benefit review | TRANS-REV |
| BP19 | Household composition adjustment | HH-ADJ |
| BP20 | Income reconciliation program | INC-REC |
| BP21 | SSI redetermination benefit program | SSI-RED |
| BP22 | Retroactive payment correction | RETRO-COR |
| BP24 | Appeal continuation benefit | APL-CONT |
| BP26 | Interim assistance reimbursement | IAR-INT |
| BP28 | State-only disability supplement | ST-DIS |
| BP30 | Long-term care cash offset | LTC-OFF |
| BP32 | Representative payee review | REP-PAY |
| BP34 | Closed-period benefit adjustment | CLP-ADJ |

## Household Size Matrix

Household size is stored as a plain integer in eligibility calculations. The matrix below is used by rules analysts when validating income thresholds, shelter standards, and notice language.

| Household Size | Income Threshold Band | Shelter Standard Band |
|---:|---|---|
| 1 | single applicant | S1 |
| 2 | applicant plus one | S2 |
| 3 | small household | S3 |
| 4 | standard household | S4 |
| 5 | expanded household | S5 |
| 6 | large household | S6 |
| 7 | large household plus | S7 |
| 8 | extended household | S8 |
| 9 | extended household plus | S9 |
| 10 | multi-family household | S10 |
| 11 | multi-family household plus | S11 |
| 12 | congregate household | S12 |
| 13 | congregate household plus | S13 |
| 14 | institutional transition household | S14 |
| 15 | institutional transition plus | S15 |
| 16 | exceptional household review | S16 |

## Repository Notes

- Case reference IDs, applicant IDs, and program codes are immutable once published to the notice-generation system.
- Monthly benefit amounts are reconciled against the payment ledger before notice batches are finalized.
- Eligibility dates in this document reflect notice-facing values rather than database timestamps.
- Contact directory entries are maintained by the benefits administration operations coordinator.
- Household size values above the standard matrix require manual policy review before payment authorization.
