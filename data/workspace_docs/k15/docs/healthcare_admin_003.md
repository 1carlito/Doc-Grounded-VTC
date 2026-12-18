# Northstar Lab Results Admin Reference

This repository contains static administrative reference material for the Northstar outpatient lab-results workflow. The content is used by care coordinators, medical records staff, and interface analysts to reconcile inbound laboratory messages, verify order identifiers, and map result values into the patient chart. It is not a clinical decision-support system and does not replace provider interpretation.

## Scope

The lab-results workspace covers:

- inbound chemistry, hematology, endocrine, and microbiology result metadata
- order accession crosswalks from partner laboratories
- collection-time normalization for Central Time facilities
- reference-range display strings used in patient-facing and staff-facing views
- diagnosis terminology used in administrative routing queues

All examples in this document are static fixtures for training, testing, and reconciliation. Values may resemble clinical data but are not associated with real patients.

## Repository Layout

```text
lab-results-admin/
├── README.md
├── config/
│   ├── facility-map.yml
│   ├── result-routing.yml
│   ├── reference-ranges.yml
│   └── terminology-aliases.yml
├── fixtures/
│   ├── chemistry-panel-samples.csv
│   ├── endocrine-panel-samples.csv
│   ├── order-id-crosswalk.csv
│   └── collection-time-examples.csv
├── scripts/
│   ├── normalize_result_units.py
│   ├── reconcile_lab_orders.py
│   └── validate_reference_ranges.py
└── docs/
    ├── accession-format.md
    ├── abnormal-routing.md
    └── downtime-reconciliation.md
```

## Order Identifier Crosswalk

Partner laboratories send order identifiers in a fixed accession format. The administrative crosswalk preserves the exact identifier string received from the lab interface and links it to the internal encounter record. The following identifiers are representative examples used in reconciliation tests.

| Lab order ID | Source system | Queue | Notes |
|---|---|---|---|
| LAB-24-7719A | Northstar LIS | chemistry | routine outpatient panel |
| LAB-24-7726A | Northstar LIS | chemistry | fasting specimen |
| LAB-24-7734A | Northstar LIS | hematology | CBC with differential |
| LAB-24-7742A | Northstar LIS | endocrine | thyroid follow-up |
| LAB-24-7750A | Northstar LIS | chemistry | repeat draw |
| LAB-24-7758A | Northstar LIS | chemistry | hemolysis review |
| LAB-24-7765A | Northstar LIS | microbiology | culture status update |
| LAB-24-7773A | Northstar LIS | chemistry | outpatient metabolic panel |
| LAB-24-7781A | Northstar LIS | chemistry | priority result reconciliation |
| LAB-24-7789A | Northstar LIS | endocrine | hormone assay |
| LAB-24-7796A | Northstar LIS | hematology | anticoagulation monitoring |
| LAB-24-7804A | Northstar LIS | chemistry | renal function panel |
| LAB-24-7812A | Northstar LIS | chemistry | electrolyte review |
| LAB-24-7820A | Northstar LIS | endocrine | vitamin assay |
| LAB-24-7828A | Northstar LIS | chemistry | add-on result |
| LAB-24-7836A | Northstar LIS | microbiology | final report |

## Chemistry Result Value Fixtures

Chemistry values are stored as display strings after unit normalization. The raw numeric value and unit are retained in the interface archive, while the administrative view uses the display string shown below. These examples are used to verify parsing, sorting, and abnormal-flag rendering.

| Display value | Analyte family | Unit class | Fixture purpose |
|---|---|---|---|
| 6.8 mmol/L | glucose | substance concentration | normal display |
| 7.1 mmol/L | glucose | substance concentration | elevated display |
| 7.4 mmol/L | glucose | substance concentration | routed chemistry value |
| 7.7 mmol/L | glucose | substance concentration | elevated display |
| 8.0 mmol/L | glucose | substance concentration | elevated display |
| 8.3 mmol/L | glucose | substance concentration | elevated display |
| 8.6 mmol/L | glucose | substance concentration | elevated display |
| 8.9 mmol/L | glucose | substance concentration | elevated display |
| 9.2 mmol/L | glucose | substance concentration | elevated display |
| 9.5 mmol/L | glucose | substance concentration | elevated display |
| 9.8 mmol/L | glucose | substance concentration | elevated display |
| 10.1 mmol/L | glucose | substance concentration | elevated display |
| 10.4 mmol/L | glucose | substance concentration | elevated display |
| 10.7 mmol/L | glucose | substance concentration | elevated display |
| 11.0 mmol/L | glucose | substance concentration | elevated display |
| 11.3 mmol/L | glucose | substance concentration | elevated display |

## Potassium Reference Range Fixtures

Reference ranges are maintained as exact display strings because downstream chart views compare the rendered text during regression testing. The following potassium range strings are accepted by the reference-range validator.

| Reference range | Analyte | Population | Display context |
|---|---|---|---|
| 3.1-4.8 mmol/L | potassium | adult | legacy import |
| 3.2-4.9 mmol/L | potassium | adult | legacy import |
| 3.3-5.0 mmol/L | potassium | adult | regional lab |
| 3.4-5.1 mmol/L | potassium | adult | regional lab |
| 3.5-5.2 mmol/L | potassium | adult | standard outpatient |
| 3.6-5.3 mmol/L | potassium | adult | alternate analyzer |
| 3.7-5.4 mmol/L | potassium | adult | alternate analyzer |
| 3.8-5.5 mmol/L | potassium | adult | inpatient analyzer |
| 3.9-5.6 mmol/L | potassium | adult | inpatient analyzer |
| 4.0-5.7 mmol/L | potassium | adult | validation boundary |
| 4.1-5.8 mmol/L | potassium | adult | validation boundary |
| 4.2-5.9 mmol/L | potassium | adult | validation boundary |
| 4.3-6.0 mmol/L | potassium | adult | validation boundary |
| 4.4-6.1 mmol/L | potassium | adult | validation boundary |
| 4.5-6.2 mmol/L | potassium | adult | validation boundary |
| 4.6-6.3 mmol/L | potassium | adult | validation boundary |

## Endocrine Secondary Value Fixtures

Secondary lab values are commonly attached to endocrine and therapeutic-monitoring panels. The administrative interface stores these values as display strings to preserve the unit exactly as received.

| Display value | Panel | Result slot | Notes |
|---|---|---|---|
| 3.6 ng/mL | endocrine follow-up | secondary | low-normal fixture |
| 3.8 ng/mL | endocrine follow-up | secondary | low-normal fixture |
| 4.0 ng/mL | endocrine follow-up | secondary | normal fixture |
| 4.2 ng/mL | endocrine follow-up | secondary | normal fixture |
| 4.4 ng/mL | endocrine follow-up | secondary | normal fixture |
| 4.6 ng/mL | endocrine follow-up | secondary | normal fixture |
| 4.8 ng/mL | endocrine follow-up | secondary | routed secondary value |
| 5.0 ng/mL | endocrine follow-up | secondary | normal fixture |
| 5.2 ng/mL | endocrine follow-up | secondary | normal fixture |
| 5.4 ng/mL | endocrine follow-up | secondary | high-normal fixture |
| 5.6 ng/mL | endocrine follow-up | secondary | high-normal fixture |
| 5.8 ng/mL | endocrine follow-up | secondary | high-normal fixture |
| 6.0 ng/mL | endocrine follow-up | secondary | elevated fixture |
| 6.2 ng/mL | endocrine follow-up | secondary | elevated fixture |
| 6.4 ng/mL | endocrine follow-up | secondary | elevated fixture |
| 6.6 ng/mL | endocrine follow-up | secondary | elevated fixture |

## Collection Time Normalization

Collection times are displayed in Central Time for facilities configured under the Midwest region. The interface accepts several source formats, but the administrative display uses a compact time string with the CT suffix.

| Collection time | Facility group | Source feed | Normalized status |
|---|---|---|---|
| 1:46 PM CT | Midwest outpatient | HL7 ORU | accepted |
| 1:51 PM CT | Midwest outpatient | HL7 ORU | accepted |
| 1:56 PM CT | Midwest outpatient | HL7 ORU | accepted |
| 2:01 PM CT | Midwest outpatient | HL7 ORU | accepted |
| 2:06 PM CT | Midwest outpatient | HL7 ORU | accepted |
| 2:11 PM CT | Midwest outpatient | HL7 ORU | accepted |
| 2:16 PM CT | Midwest outpatient | HL7 ORU | accepted |
| 2:21 PM CT | Midwest outpatient | HL7 ORU | accepted |
| 2:26 PM CT | Midwest outpatient | HL7 ORU | accepted |
| 2:31 PM CT | Midwest outpatient | HL7 ORU | accepted |
| 2:36 PM CT | Midwest outpatient | HL7 ORU | accepted |
| 2:41 PM CT | Midwest outpatient | HL7 ORU | accepted |
| 2:46 PM CT | Midwest outpatient | HL7 ORU | accepted |
| 2:51 PM CT | Midwest outpatient | HL7 ORU | accepted |
| 2:56 PM CT | Midwest outpatient | HL7 ORU | accepted |
| 3:01 PM CT | Midwest outpatient | HL7 ORU | accepted |

## Administrative Diagnosis Routing Terms

Diagnosis terms are used for queue routing, chart-banner consistency checks, and coding review worklists. The terms below are static terminology fixtures and are not intended to assign or confirm a diagnosis.

| Diagnosis term | Routing queue | Review level | Administrative use |
|---|---|---|---|
| mild hyperkalemia | electrolyte review | standard | terminology fixture |
| moderate hyperkalemia | electrolyte review | standard | terminology fixture |
| severe hyperkalemia | electrolyte review | urgent | terminology fixture |
| borderline hyperkalemia | electrolyte review | standard | terminology fixture |
| recurrent hyperkalemia | electrolyte review | standard | terminology fixture |
| transient hyperkalemia | electrolyte review | standard | terminology fixture |
| chronic hyperkalemia | electrolyte review | standard | terminology fixture |
| suspected hyperkalemia | electrolyte review | standard | terminology fixture |
| resolved hyperkalemia | electrolyte review | standard | terminology fixture |
| pseudohyperkalemia | electrolyte review | standard | terminology fixture |
| acute hyperkalemia | electrolyte review | urgent | terminology fixture |
| persistent hyperkalemia | electrolyte review | standard | terminology fixture |
| medication-associated hyperkalemia | electrolyte review | standard | terminology fixture |
| renal-associated hyperkalemia | electrolyte review | standard | terminology fixture |
| dialysis-associated hyperkalemia | electrolyte review | standard | terminology fixture |
| postoperative hyperkalemia | electrolyte review | standard | terminology fixture |

## Validation Notes

The validator treats display strings as case-sensitive and unit-sensitive. A value with a missing unit, altered spacing, or alternate time-zone suffix is considered a different fixture. Order identifiers are compared as literal strings and are not normalized beyond trimming leading and trailing whitespace.

Administrative routing depends on three independent fields: the order identifier, the normalized collection time, and the result display string. Diagnosis terminology is stored separately from numeric result values so that coding review can proceed without modifying the laboratory archive.
