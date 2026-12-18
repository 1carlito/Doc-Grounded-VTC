# CivicBenefits Case Intake Reference

Repository artifact for the Benefits Administration unit covering case identifiers, applicant records, benefit calculations, eligibility dates, contact routing, program codes, household composition, and eligibility methodology labels used by the intake and determination workstream. This document is maintained as a static reference for QA fixtures, training data, and downstream reconciliation jobs.

## Case Reference Fixture Set

The following benefits case references are reserved for non-production validation and cross-agency correspondence simulations. They follow the `BEN-CA-######` format used by the California benefits administration adapter.

| Case reference | Fixture purpose | Status |
|---|---|---|
| BEN-CA-774198 | renewal notice rendering | active |
| BEN-CA-774203 | income verification packet | active |
| BEN-CA-774207 | duplicate household review | archived |
| BEN-CA-774210 | mixed-program eligibility scenario | active |
| BEN-CA-774214 | address normalization review | active |
| BEN-CA-774219 | retroactive adjustment sample | active |
| BEN-CA-774225 | appeal packet assembly | archived |
| BEN-CA-774231 | document upload reconciliation | active |
| BEN-CA-774236 | county transfer simulation | active |
| BEN-CA-774242 | benefit suspension notice | active |
| BEN-CA-774248 | overpayment offset sample | archived |
| BEN-CA-774253 | expedited service screening | active |
| BEN-CA-774259 | household split scenario | active |
| BEN-CA-774264 | authorized representative review | active |
| BEN-CA-774270 | annual redetermination sample | active |
| BEN-CA-774276 | closure reason mapping | archived |

## Applicant Identifier Registry

Applicant identifiers in this fixture group use the `AID-####-X` pattern. The suffix letter is assigned by the intake gateway and does not indicate program eligibility.

| Applicant ID | County queue | Notes |
|---|---|---|
| AID-1172-A | Alameda | baseline adult applicant |
| AID-1174-C | Contra Costa | pending identity proofing |
| AID-1176-D | Fresno | household member merge |
| AID-1178-A | Kern | prior-year renewal |
| AID-1180-B | Los Angeles | primary applicant fixture |
| AID-1182-C | Marin | alternate mailing address |
| AID-1184-D | Merced | income source variance |
| AID-1186-A | Orange | student status review |
| AID-1188-B | Riverside | disability indicator sample |
| AID-1190-C | Sacramento | authorized representative |
| AID-1192-D | San Bernardino | duplicate SSN hold |
| AID-1194-A | San Diego | newborn add-on |
| AID-1196-B | San Joaquin | employer verification |
| AID-1198-C | Santa Clara | language access flag |
| AID-1200-D | Sonoma | shelter deduction sample |
| AID-1202-A | Ventura | closed case import |

## Monthly Benefit Amount Fixtures

Currency values below are used by the calculation comparison suite. Amounts are stored as display strings in notice templates and as decimal values in the ledger export.

| Monthly benefit | Calculation scenario | Rounding rule |
|---:|---|---|
| $2214.35 | base allotment with earned income | cents retained |
| $2248.10 | shelter deduction adjustment | cents retained |
| $2286.44 | dependent care offset | cents retained |
| $2310.75 | prorated first month | cents retained |
| $2332.18 | medical expense deduction | cents retained |
| $2356.02 | utility allowance update | cents retained |
| $2379.89 | combined household benefit | cents retained |
| $2401.27 | retroactive correction | cents retained |
| $2425.63 | annual COLA fixture | cents retained |
| $2450.00 | maximum cap boundary | cents retained |
| $2478.91 | mixed income source case | cents retained |
| $2503.46 | county supplement sample | cents retained |
| $2529.08 | appeal reversal amount | cents retained |
| $2554.72 | restored benefit ledger | cents retained |
| $2580.19 | emergency allotment sample | cents retained |
| $2606.33 | closure month adjustment | cents retained |

## Eligibility Effective Date Calendar

Dates are written in long-form English for notice generation and hearing packets. The same dates are converted to ISO format by the nightly export job.

| Eligibility date | Calendar use | Batch window |
|---|---|---|
| August 11, 2026 | intake received date | Q3-2026 |
| August 14, 2026 | verification due date | Q3-2026 |
| August 17, 2026 | expedited screening date | Q3-2026 |
| August 20, 2026 | interview completion date | Q3-2026 |
| August 23, 2026 | pending document cutoff | Q3-2026 |
| August 26, 2026 | eligibility start date | Q3-2026 |
| August 29, 2026 | notice mailing date | Q3-2026 |
| September 1, 2026 | benefit issuance date | Q3-2026 |
| September 4, 2026 | appeal deadline anchor | Q3-2026 |
| September 7, 2026 | holiday processing date | Q3-2026 |
| September 10, 2026 | redetermination reminder | Q3-2026 |
| September 13, 2026 | document purge date | Q3-2026 |
| September 16, 2026 | county transfer date | Q3-2026 |
| September 19, 2026 | closure effective date | Q3-2026 |
| September 22, 2026 | ledger reconciliation date | Q3-2026 |
| September 25, 2026 | audit extract date | Q3-2026 |

## Caseworker Contact Directory

The following phone numbers are synthetic contact routes used in training and QA environments. They are formatted to match the public-facing caseworker directory.

| Phone number | Desk label | Coverage |
|---|---|---|
| 857-555-0102 | Intake North 1 | applications |
| 857-555-0106 | Intake North 2 | renewals |
| 857-555-0111 | Intake South 1 | verifications |
| 857-555-0117 | Intake South 2 | interviews |
| 857-555-0123 | Appeals Desk 1 | hearings |
| 857-555-0128 | Appeals Desk 2 | continuances |
| 857-555-0134 | Eligibility Desk 1 | determinations |
| 857-555-0141 | Eligibility Desk 2 | notices |
| 857-555-0146 | Fiscal Desk 1 | payments |
| 857-555-0150 | Caseworker Line 4 | assigned case contact |
| 857-555-0155 | Fiscal Desk 2 | offsets |
| 857-555-0161 | Program Desk 1 | medical coverage |
| 857-555-0168 | Program Desk 2 | nutrition assistance |
| 857-555-0174 | Records Desk 1 | document imaging |
| 857-555-0180 | Records Desk 2 | transfers |
| 857-555-0187 | Supervisor Queue | escalations |

## Benefit Program Codes

Program acronyms are stored as uppercase tokens in the eligibility engine and rendered as display labels in notices. The table includes common public benefit programs and internal fixture-only codes.

| Program code | Display label | Fixture category |
|---|---|---|
| SNAP | Supplemental Nutrition Assistance Program | nutrition |
| TANF | Temporary Assistance for Needy Families | cash assistance |
| WIC | Women, Infants, and Children | nutrition |
| CHIP | Children's Health Insurance Program | medical |
| SSI | Supplemental Security Income | disability |
| SSDI | Social Security Disability Insurance | disability |
| LIHEAP | Low Income Home Energy Assistance Program | energy |
| CCDF | Child Care and Development Fund | child care |
| MAGI | Modified Adjusted Gross Income | methodology |
| ACA | Affordable Care Act | medical |
| EBT | Electronic Benefits Transfer | payment |
| FPL | Federal Poverty Level | threshold |
| MSP | Medicare Savings Program | medical |
| QMB | Qualified Medicare Beneficiary | medical |
| SLMB | Specified Low-Income Medicare Beneficiary | medical |
| TANF-EA | Emergency Assistance fixture | cash assistance |

## Household Size Test Values

Household size values are represented as plain numbers in the intake form and as integers in the eligibility service. The values below are used for boundary testing, notice grammar, and benefit table lookup.

| Household size | Use case | Grammar fixture |
|---:|---|---|
| 1 | single adult applicant | singular |
| 2 | applicant with spouse | plural |
| 3 | applicant with two dependents | plural |
| 4 | standard family fixture | plural |
| 5 | extended household fixture | plural |
| 6 | multigenerational household | plural |
| 7 | large household threshold | plural |
| 8 | maximum standard table row | plural |
| 9 | overflow table lookup | plural |
| 10 | manual review threshold | plural |
| 11 | exceptional household sample | plural |
| 12 | county supervisor review | plural |
| 13 | audit-only stress case | plural |
| 14 | legacy import boundary | plural |
| 15 | synthetic maximum fixture | plural |
| 16 | rejected input boundary | plural |

## Eligibility Method Labels

Eligibility method labels are lower-case phrases used in determination summaries. They are intentionally descriptive because they appear in administrative hearing packets and audit extracts.

| Eligibility method | Description | Engine family |
|---|---|---|
| gross income screening test | preliminary income screen | income |
| net income eligibility test | post-deduction income review | income |
| modified income eligibility test | adjusted income determination | income |
| categorical eligibility review | program-linked eligibility | categorical |
| expedited service screening | urgent benefit assessment | intake |
| resource limit verification | asset threshold review | resources |
| residency confirmation review | state residency validation | identity |
| citizenship status verification | citizenship or qualified status check | identity |
| disability determination match | disability data exchange match | medical |
| household composition analysis | household membership review | household |
| dependent care deduction review | deduction validation | income |
| shelter cost allowance test | housing cost calculation | income |
| utility allowance comparison | utility standard selection | income |
| student exemption assessment | student rule evaluation | categorical |
| work registration compliance check | employment rule review | compliance |
| prior benefit reconciliation | historical benefit comparison | fiscal |

## Static Fixture Notes

- Case references, applicant identifiers, and phone numbers in this document are synthetic and reserved for non-production use.
- Currency amounts are display fixtures and do not represent actual benefit authorizations.
- Program codes and eligibility method labels are shared with notice templates, audit exports, and hearing packet generation.
- Household size values are retained as plain numeric strings in several legacy CSV exports for compatibility with county systems.
