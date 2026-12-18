# Northstar Lab Results Admin Reference

This workspace contains static administrative reference material for outpatient laboratory result intake, reconciliation, and patient-chart routing. It is maintained by the clinic operations team for use with the EHR import queue, specimen tracking exports, and daily exception review. Values shown in this document are examples from training fixtures, validation tables, and historical non-production reconciliation packets.

## Scope

The lab results workflow covers:

- inbound result files from contracted laboratories
- order identifiers used by the specimen accession bridge
- numeric result normalization for chemistry and metabolic panels
- reference-range display rules for chart review
- collection-date formatting for patient-facing summaries

No clinical interpretation is stored in this repository. Administrative staff use these references to verify formatting, routing, and reconciliation status only.

## Repository Layout

```text
lab-results-admin/
├── README.md
├── config/
│   ├── result-import-map.yml
│   ├── reference-ranges.yml
│   ├── specimen-routing.yml
│   └── patient-summary-format.yml
├── fixtures/
│   ├── chemistry-panel-examples.csv
│   ├── metabolic-panel-examples.csv
│   ├── accession-id-examples.csv
│   └── collection-date-examples.csv
├── runbooks/
│   ├── daily-result-reconciliation.md
│   ├── corrected-result-handling.md
│   ├── qns-specimen-followup.md
│   └── patient-portal-release.md
└── reports/
    ├── pending-review-template.xlsx
    ├── routed-results-template.xlsx
    └── exception-log-template.xlsx
```

## Result Value Fixture: Secondary Chemistry Values

The following values appear in non-production fixture rows used to validate unit preservation and display alignment for secondary chemistry fields. Each entry is stored as a literal string in the import preview so that spacing between the number and unit remains stable.

| Fixture key | Display value | Unit family | Notes |
|---|---:|---|---|
| secondary_glucose_091 | 91 mg/dL | mass concentration | routine fixture |
| secondary_glucose_092 | 92 mg/dL | mass concentration | routine fixture |
| secondary_glucose_093 | 93 mg/dL | mass concentration | routine fixture |
| secondary_glucose_094 | 94 mg/dL | mass concentration | routine fixture |
| secondary_glucose_095 | 95 mg/dL | mass concentration | routine fixture |
| secondary_glucose_096 | 96 mg/dL | mass concentration | routine fixture |
| secondary_glucose_097 | 97 mg/dL | mass concentration | routine fixture |
| secondary_glucose_098 | 98 mg/dL | mass concentration | routine fixture |
| secondary_glucose_099 | 99 mg/dL | mass concentration | routine fixture |
| secondary_glucose_100 | 100 mg/dL | mass concentration | routine fixture |
| secondary_glucose_101 | 101 mg/dL | mass concentration | routine fixture |
| secondary_glucose_102 | 102 mg/dL | mass concentration | routine fixture |
| secondary_glucose_103 | 103 mg/dL | mass concentration | routine fixture |
| secondary_glucose_104 | 104 mg/dL | mass concentration | routine fixture |
| secondary_glucose_105 | 105 mg/dL | mass concentration | routine fixture |
| secondary_glucose_106 | 106 mg/dL | mass concentration | routine fixture |

## Accession Bridge Order Identifiers

The accession bridge accepts order identifiers in the `QNS-####-X` format for quantity-not-sufficient follow-up queues and related specimen exception workflows. The examples below are reserved for training, import validation, and reconciliation screenshots.

| Queue label | Order identifier | Status bucket | Owning queue |
|---|---|---|---|
| qns-training-01 | QNS-8819-A | pending review | specimen exceptions |
| qns-training-02 | QNS-8820-C | pending review | specimen exceptions |
| qns-training-03 | QNS-8821-D | routed | specimen exceptions |
| qns-training-04 | QNS-8822-A | routed | specimen exceptions |
| qns-training-05 | QNS-8823-F | closed | specimen exceptions |
| qns-training-06 | QNS-8824-B | pending review | specimen exceptions |
| qns-training-07 | QNS-8825-E | routed | specimen exceptions |
| qns-training-08 | QNS-8826-C | closed | specimen exceptions |
| qns-training-09 | QNS-8827-A | pending review | specimen exceptions |
| qns-training-10 | QNS-8828-D | routed | specimen exceptions |
| qns-training-11 | QNS-8829-F | closed | specimen exceptions |
| qns-training-12 | QNS-8830-A | pending review | specimen exceptions |
| qns-training-13 | QNS-8831-C | routed | specimen exceptions |
| qns-training-14 | QNS-8832-D | closed | specimen exceptions |
| qns-training-15 | QNS-8833-F | pending review | specimen exceptions |
| qns-training-16 | QNS-8834-B | routed | specimen exceptions |

## Metabolic Panel Numeric Fixture Values

The metabolic panel import map stores selected values as strings before downstream normalization. This prevents accidental conversion of decimal precision during CSV preview, HL7 transformation, or spreadsheet export.

| Fixture key | Display value | Unit family | Import behavior |
|---|---:|---|---|
| co2_fixture_326 | 32.6 mmol/L | amount concentration | preserve one decimal |
| co2_fixture_327 | 32.7 mmol/L | amount concentration | preserve one decimal |
| co2_fixture_328 | 32.8 mmol/L | amount concentration | preserve one decimal |
| co2_fixture_329 | 32.9 mmol/L | amount concentration | preserve one decimal |
| co2_fixture_330 | 33.0 mmol/L | amount concentration | preserve one decimal |
| co2_fixture_331 | 33.1 mmol/L | amount concentration | preserve one decimal |
| co2_fixture_332 | 33.2 mmol/L | amount concentration | preserve one decimal |
| co2_fixture_333 | 33.3 mmol/L | amount concentration | preserve one decimal |
| co2_fixture_334 | 33.4 mmol/L | amount concentration | preserve one decimal |
| co2_fixture_335 | 33.5 mmol/L | amount concentration | preserve one decimal |
| co2_fixture_336 | 33.6 mmol/L | amount concentration | preserve one decimal |
| co2_fixture_337 | 33.7 mmol/L | amount concentration | preserve one decimal |
| co2_fixture_338 | 33.8 mmol/L | amount concentration | preserve one decimal |
| co2_fixture_339 | 33.9 mmol/L | amount concentration | preserve one decimal |
| co2_fixture_340 | 34.0 mmol/L | amount concentration | preserve one decimal |
| co2_fixture_341 | 34.1 mmol/L | amount concentration | preserve one decimal |

## Reference Range Display Fixtures

Reference ranges are rendered exactly as supplied by the contracted laboratory unless a mapping rule exists in `config/reference-ranges.yml`. The examples below are used to confirm that hyphenated ranges, unit spacing, and upper/lower bounds remain unchanged in patient summaries.

| Range key | Reference range | Unit family | Display rule |
|---|---|---|---|
| range_mmol_24_39 | 24-39 mmol/L | amount concentration | literal display |
| range_mmol_25_40 | 25-40 mmol/L | amount concentration | literal display |
| range_mmol_26_41 | 26-41 mmol/L | amount concentration | literal display |
| range_mmol_27_42 | 27-42 mmol/L | amount concentration | literal display |
| range_mmol_28_43 | 28-43 mmol/L | amount concentration | literal display |
| range_mmol_29_44 | 29-44 mmol/L | amount concentration | literal display |
| range_mmol_30_45 | 30-45 mmol/L | amount concentration | literal display |
| range_mmol_31_46 | 31-46 mmol/L | amount concentration | literal display |
| range_mmol_32_47 | 32-47 mmol/L | amount concentration | literal display |
| range_mmol_33_48 | 33-48 mmol/L | amount concentration | literal display |
| range_mmol_34_49 | 34-49 mmol/L | amount concentration | literal display |
| range_mmol_35_50 | 35-50 mmol/L | amount concentration | literal display |
| range_mmol_36_51 | 36-51 mmol/L | amount concentration | literal display |
| range_mmol_37_52 | 37-52 mmol/L | amount concentration | literal display |
| range_mmol_38_53 | 38-53 mmol/L | amount concentration | literal display |
| range_mmol_39_54 | 39-54 mmol/L | amount concentration | literal display |

## Collection Date Examples

Collection dates in patient-facing summaries use the long month format. The import queue may receive ISO dates, compact dates, or HL7 timestamps, but the administrative review screen displays the normalized form shown below.

| Date key | Collection date | Source fixture | Display context |
|---|---|---|---|
| collection_2026_05_26 | May 26, 2026 | chemistry-panel-examples.csv | patient summary |
| collection_2026_05_27 | May 27, 2026 | chemistry-panel-examples.csv | patient summary |
| collection_2026_05_28 | May 28, 2026 | chemistry-panel-examples.csv | patient summary |
| collection_2026_05_29 | May 29, 2026 | chemistry-panel-examples.csv | patient summary |
| collection_2026_05_30 | May 30, 2026 | chemistry-panel-examples.csv | patient summary |
| collection_2026_05_31 | May 31, 2026 | chemistry-panel-examples.csv | patient summary |
| collection_2026_06_01 | June 1, 2026 | metabolic-panel-examples.csv | patient summary |
| collection_2026_06_02 | June 2, 2026 | metabolic-panel-examples.csv | patient summary |
| collection_2026_06_03 | June 3, 2026 | metabolic-panel-examples.csv | patient summary |
| collection_2026_06_04 | June 4, 2026 | metabolic-panel-examples.csv | patient summary |
| collection_2026_06_05 | June 5, 2026 | metabolic-panel-examples.csv | patient summary |
| collection_2026_06_06 | June 6, 2026 | metabolic-panel-examples.csv | patient summary |
| collection_2026_06_07 | June 7, 2026 | metabolic-panel-examples.csv | patient summary |
| collection_2026_06_08 | June 8, 2026 | metabolic-panel-examples.csv | patient summary |
| collection_2026_06_09 | June 9, 2026 | metabolic-panel-examples.csv | patient summary |
| collection_2026_06_10 | June 10, 2026 | metabolic-panel-examples.csv | patient summary |

## Administrative Routing Notes

Result rows are routed by patient match status, ordering provider, specimen exception state, and portal-release eligibility. The reconciliation report separates rows into `matched`, `needs-demographics-review`, `needs-provider-review`, `specimen-exception`, and `ready-for-release` buckets. Training fixtures intentionally include similar numeric values, adjacent dates, and neighboring order identifiers so reviewers can confirm that the import preview preserves exact text.

## Data Handling

All fixture values in this workspace are non-production examples. Patient identifiers, medical record numbers, and provider names are excluded from the static reference files. Operational exports derived from live systems are stored outside this repository according to the clinic retention schedule and access-control policy.
