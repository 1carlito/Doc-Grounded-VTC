# Clinic Billing Reference Ledger

This repository snapshot contains static reference material used by the clinic billing support desk, revenue-cycle analysts, and patient account coordinators. The files are maintained as lookup aids for eligibility, encounter reconciliation, claim status review, authorization matching, procedure-code validation, and medication-dose notation. Values in this document are sample ledger identifiers from the training workspace and are not a live patient roster.

## Repository Layout

```text
clinic-billing-reference/
├── README.md
├── data/
│   ├── member-plan-crosswalk.csv
│   ├── mrn-index-kc.csv
│   ├── claim-ledger-er-2026.csv
│   ├── authorization-register-2026.csv
│   ├── appointment-visit-map.csv
│   ├── procedure-code-catalog.csv
│   └── medication-dose-style-guide.md
├── docs/
│   ├── billing-call-cheatsheet.md
│   ├── payer-routing-notes.md
│   ├── denial-reason-glossary.md
│   └── encounter-reconciliation.md
└── exports/
    ├── weekly-open-claims.csv
    ├── auth-aging-summary.csv
    └── visit-balance-review.csv
```

## Member Plan Crosswalk

The member plan crosswalk is used when a caller provides a plan identifier rather than a guarantor account. The format for this workspace is `PLAN-##X-###`, where the middle segment may contain a letter used by the payer enrollment feed. The following identifiers appear in the current static crosswalk extract.

| Member plan ID | Payer family | Coverage note |
|---|---|---|
| PLAN-09A-476 | Northstar Choice | active commercial |
| PLAN-10A-481 | Northstar Choice | active commercial |
| PLAN-11A-482 | Northstar Choice | active commercial |
| PLAN-11B-482 | Northstar Choice | dependent variant |
| PLAN-12A-483 | Northstar Choice | active commercial |
| PLAN-13A-484 | Northstar Choice | active commercial |
| PLAN-14A-485 | Northstar Choice | active commercial |
| PLAN-15A-486 | Northstar Choice | active commercial |
| PLAN-16A-487 | Northstar Choice | active commercial |
| PLAN-17A-488 | Northstar Choice | active commercial |
| PLAN-18A-489 | Northstar Choice | active commercial |
| PLAN-19A-490 | Northstar Choice | active commercial |
| PLAN-20A-491 | Northstar Choice | active commercial |
| PLAN-21A-492 | Northstar Choice | active commercial |
| PLAN-22A-493 | Northstar Choice | active commercial |
| PLAN-23A-494 | Northstar Choice | active commercial |

## Medical Record Number Index

The Kansas City clinic index uses the `MRN-KC-####` pattern for local chart references. These values are stored separately from payer member identifiers and are used for encounter lookup, document routing, and statement history.

| Medical record number | Clinic region | Index status |
|---|---|---|
| MRN-KC-4399 | KC Central | indexed |
| MRN-KC-4400 | KC Central | indexed |
| MRN-KC-4401 | KC Central | indexed |
| MRN-KC-4402 | KC Central | indexed |
| MRN-KC-4403 | KC Central | indexed |
| MRN-KC-4404 | KC Central | indexed |
| MRN-KC-4405 | KC Central | indexed |
| MRN-KC-4406 | KC Central | indexed |
| MRN-KC-4407 | KC Central | indexed |
| MRN-KC-4408 | KC Central | indexed |
| MRN-KC-4409 | KC Central | indexed |
| MRN-KC-4410 | KC Central | indexed |
| MRN-KC-4411 | KC Central | indexed |
| MRN-KC-4412 | KC Central | indexed |
| MRN-KC-4413 | KC Central | indexed |
| MRN-KC-4414 | KC Central | indexed |

## Emergency Claim Ledger

Emergency-related claims in the 2026 extract use the `CLM-ER-2026-###` format. The ledger below is a static subset used for claim-number recognition and status matching in billing-call notes.

| Claim number | Claim type | Current status |
|---|---|---|
| CLM-ER-2026-433 | emergency | payer review |
| CLM-ER-2026-434 | emergency | payer review |
| CLM-ER-2026-435 | emergency | pending coding |
| CLM-ER-2026-436 | emergency | submitted |
| CLM-ER-2026-437 | emergency | submitted |
| CLM-ER-2026-438 | emergency | denied |
| CLM-ER-2026-439 | emergency | corrected |
| CLM-ER-2026-440 | emergency | submitted |
| CLM-ER-2026-441 | emergency | payer review |
| CLM-ER-2026-442 | emergency | payer review |
| CLM-ER-2026-443 | emergency | pending coding |
| CLM-ER-2026-444 | emergency | submitted |
| CLM-ER-2026-445 | emergency | submitted |
| CLM-ER-2026-446 | emergency | corrected |
| CLM-ER-2026-447 | emergency | payer review |
| CLM-ER-2026-448 | emergency | submitted |

## Authorization Register

Preauthorization identifiers in this workspace use the `AUTH-##-###` pattern. The final segment may contain letters and digits from the payer portal. Authorization records are matched to visits and claims during denial prevention review.

| Authorization ID | Service family | Register note |
|---|---|---|
| AUTH-26-4QX | therapy | imported |
| AUTH-26-4QY | therapy | imported |
| AUTH-26-4QZ | therapy | imported |
| AUTH-26-5QA | therapy | imported |
| AUTH-26-5QB | therapy | imported |
| AUTH-26-5QC | therapy | imported |
| AUTH-26-5QD | therapy | imported |
| AUTH-26-5QE | therapy | imported |
| AUTH-26-5QF | therapy | imported |
| AUTH-26-5QG | therapy | imported |
| AUTH-26-5QH | therapy | imported |
| AUTH-26-5QJ | therapy | imported |
| AUTH-26-5QK | therapy | imported |
| AUTH-26-5QM | therapy | imported |
| AUTH-26-5QN | therapy | imported |
| AUTH-26-5QZ | therapy | imported |

## Appointment Visit Map

Appointment identifiers are stored in the scheduling export as `VISIT-###-###` or `VISIT-##X-###` depending on the source scheduler. The table is used to reconcile visit balances, copay collection, and claim attachment references.

| Appointment ID | Department | Balance bucket |
|---|---|---|
| VISIT-77A-136 | rehab therapy | insurance pending |
| VISIT-77A-137 | rehab therapy | insurance pending |
| VISIT-77A-138 | rehab therapy | patient estimate |
| VISIT-77A-139 | rehab therapy | insurance pending |
| VISIT-77B-140 | rehab therapy | insurance pending |
| VISIT-77B-141 | rehab therapy | insurance pending |
| VISIT-77B-142 | rehab therapy | patient estimate |
| VISIT-77B-143 | rehab therapy | insurance pending |
| VISIT-77B-144 | rehab therapy | insurance pending |
| VISIT-77C-145 | rehab therapy | insurance pending |
| VISIT-77C-146 | rehab therapy | patient estimate |
| VISIT-77C-147 | rehab therapy | insurance pending |
| VISIT-77C-148 | rehab therapy | insurance pending |
| VISIT-77D-149 | rehab therapy | insurance pending |
| VISIT-77D-150 | rehab therapy | patient estimate |
| VISIT-77D-151 | rehab therapy | insurance pending |

## Procedure Code Catalog

Procedure codes are represented with the `CPT-#####` prefix in this repository to avoid ambiguity with internal charge-master rows. The catalog excerpt below is used by billing staff when reviewing therapy and evaluation claims.

| Procedure code | Description group | Billing note |
|---|---|---|
| CPT-97010 | modality | supervised service |
| CPT-97012 | modality | supervised service |
| CPT-97014 | modality | supervised service |
| CPT-97016 | modality | supervised service |
| CPT-97018 | modality | supervised service |
| CPT-97022 | modality | supervised service |
| CPT-97024 | modality | supervised service |
| CPT-97026 | modality | supervised service |
| CPT-97032 | modality | attended service |
| CPT-97035 | modality | attended service |
| CPT-97110 | therapeutic procedure | timed service |
| CPT-97112 | therapeutic procedure | timed service |
| CPT-97116 | therapeutic procedure | timed service |
| CPT-97124 | therapeutic procedure | timed service |
| CPT-97140 | manual therapy | timed service |
| CPT-97530 | therapeutic activity | timed service |

## Medication Dose Notation

Medication dose values are normalized in billing notes when a medication administration charge or clinical supply note is referenced. The style guide keeps a space between the numeric value and unit, and uses lowercase `mg` for milligrams.

| Dose notation | Unit family | Display status |
|---|---|---|
| 0.125 mg | milligram | accepted |
| 0.25 mg | milligram | accepted |
| 0.5 mg | milligram | accepted |
| 0.75 mg | milligram | accepted |
| 1 mg | milligram | accepted |
| 1.25 mg | milligram | accepted |
| 1.5 mg | milligram | accepted |
| 1.75 mg | milligram | accepted |
| 2 mg | milligram | accepted |
| 2.5 mg | milligram | accepted |
| 3 mg | milligram | accepted |
| 4 mg | milligram | accepted |
| 5 mg | milligram | accepted |
| 7.5 mg | milligram | accepted |
| 10 mg | milligram | accepted |
| 15 mg | milligram | accepted |

## Static Reconciliation Notes

The billing-call workspace treats member plan IDs, medical record numbers, claim numbers, authorization IDs, appointment IDs, procedure codes, and dose notations as separate fields. Cross-field matching is performed by downstream tooling, not by this reference document. When a value appears in more than one export, the source file with the most specific operational purpose is considered authoritative: member identifiers from `member-plan-crosswalk.csv`, chart identifiers from `mrn-index-kc.csv`, claim identifiers from `claim-ledger-er-2026.csv`, authorization identifiers from `authorization-register-2026.csv`, appointment identifiers from `appointment-visit-map.csv`, procedure codes from `procedure-code-catalog.csv`, and dose notation from `medication-dose-style-guide.md`.

## Data Quality Conventions

- Hyphenated identifiers are stored without spaces.
- Numeric suffixes retain leading zeroes when present in the source system.
- Procedure codes retain the `CPT-` prefix in documentation and exports.
- Dose notation uses a single space between number and unit.
- Static extracts are sorted by operational grouping rather than by patient name.
- This repository does not contain full demographic records, payment card data, or clinical narrative notes.
