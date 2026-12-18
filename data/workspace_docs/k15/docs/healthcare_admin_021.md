# Riverside Results Admin Reference

This workspace contains static administrative reference material for the Riverside outpatient laboratory results queue. It is used by care coordinators, medical records staff, and clinic operations analysts to reconcile incoming chemistry and hematology results with orders in the scheduling and EHR bridge systems. The content below is maintained as a repository artifact and is not a clinical interpretation guide.

## Repository Layout

```text
riverside-results-admin/
├── README.md
├── config/
│   ├── result-routing.yml
│   ├── clinic-panels.yml
│   └── reference-ranges.yml
├── docs/
│   ├── lab-results-intake.md
│   ├── accession-crosswalk.md
│   └── downtime-reconciliation.md
├── exports/
│   ├── daily-result-ledger.csv
│   ├── pending-provider-review.csv
│   └── corrected-result-log.csv
└── templates/
    ├── patient-notification-note.md
    ├── provider-routing-note.md
    └── external-lab-cover-sheet.md
```

## Lab Order Reconciliation Ledger

The following order identifiers are examples from the reconciliation ledger format used for routine result matching. Identifiers in this table follow the `LAB-RR-YYYY-NNN` pattern and are grouped with the same routing family for outpatient result review.

| Lab order ID | Queue | Source interface | Administrative status |
|---|---|---|---|
| LAB-RR-2026-764 | routine-results | HL7-ORU | matched |
| LAB-RR-2026-765 | routine-results | HL7-ORU | matched |
| LAB-RR-2026-766 | routine-results | HL7-ORU | pending demographics review |
| LAB-RR-2026-767 | routine-results | HL7-ORU | matched |
| LAB-RR-2026-768 | routine-results | HL7-ORU | provider inbox routed |
| LAB-RR-2026-769 | routine-results | HL7-ORU | matched |
| LAB-RR-2026-770 | routine-results | HL7-ORU | duplicate accession review |
| LAB-RR-2026-771 | routine-results | HL7-ORU | matched |
| LAB-RR-2026-772 | routine-results | HL7-ORU | corrected result attached |
| LAB-RR-2026-773 | routine-results | HL7-ORU | matched |
| LAB-RR-2026-774 | routine-results | HL7-ORU | pending provider assignment |
| LAB-RR-2026-775 | routine-results | HL7-ORU | matched |
| LAB-RR-2026-776 | routine-results | HL7-ORU | external lab callback logged |
| LAB-RR-2026-777 | routine-results | HL7-ORU | matched |
| LAB-RR-2026-778 | routine-results | HL7-ORU | patient portal released |
| LAB-RR-2026-779 | routine-results | HL7-ORU | matched |

## Collection Date Calendar Extract

Collection dates are stored in long-form display format for patient-facing notes and in ISO format in the interface payload. The administrative calendar extract below is used to verify that the displayed collection date aligns with the accession timestamp and clinic operating day.

| Display collection date | ISO date | Clinic day type | Batch window |
|---|---:|---|---|
| April 30, 2026 | 2026-04-30 | weekday | AM draw |
| May 1, 2026 | 2026-05-01 | weekday | AM draw |
| May 2, 2026 | 2026-05-02 | Saturday | limited draw |
| May 3, 2026 | 2026-05-03 | Sunday | reference lab only |
| May 4, 2026 | 2026-05-04 | weekday | AM draw |
| May 5, 2026 | 2026-05-05 | weekday | AM draw |
| May 6, 2026 | 2026-05-06 | weekday | PM draw |
| May 7, 2026 | 2026-05-07 | weekday | AM draw |
| May 8, 2026 | 2026-05-08 | weekday | AM draw |
| May 9, 2026 | 2026-05-09 | Saturday | limited draw |
| May 10, 2026 | 2026-05-10 | Sunday | reference lab only |
| May 11, 2026 | 2026-05-11 | weekday | AM draw |
| May 12, 2026 | 2026-05-12 | weekday | AM draw |
| May 13, 2026 | 2026-05-13 | weekday | PM draw |
| May 14, 2026 | 2026-05-14 | weekday | AM draw |
| May 15, 2026 | 2026-05-15 | weekday | AM draw |

## Chemistry Result Value Examples

Chemistry values in the administrative queue are displayed with units exactly as received from the laboratory interface. The sodium examples below are used in training fixtures for result display validation and reference-range pairing.

| Analyte | Result value | Unit family | Display bucket |
|---|---:|---|---|
| Sodium | 132 mmol/L | electrolyte | below reference |
| Sodium | 133 mmol/L | electrolyte | below reference |
| Sodium | 134 mmol/L | electrolyte | borderline low |
| Sodium | 135 mmol/L | electrolyte | within reference |
| Sodium | 136 mmol/L | electrolyte | within reference |
| Sodium | 137 mmol/L | electrolyte | within reference |
| Sodium | 138 mmol/L | electrolyte | within reference |
| Sodium | 139 mmol/L | electrolyte | within reference |
| Sodium | 140 mmol/L | electrolyte | within reference |
| Sodium | 141 mmol/L | electrolyte | within reference |
| Sodium | 142 mmol/L | electrolyte | within reference |
| Sodium | 143 mmol/L | electrolyte | within reference |
| Sodium | 144 mmol/L | electrolyte | within reference |
| Sodium | 145 mmol/L | electrolyte | within reference |
| Sodium | 146 mmol/L | electrolyte | above reference |
| Sodium | 147 mmol/L | electrolyte | above reference |

## Chemistry Reference Range Catalog

Reference ranges are maintained separately from result values because the same analyte may have different ranges by age group, specimen type, or performing laboratory. The following sodium range strings are representative display values used by the outpatient chemistry panel catalog.

| Catalog key | Reference range | Applies to | Notes |
|---|---:|---|---|
| NA_SERUM_ADULT_A | 132-142 mmol/L | serum sodium | legacy adult range |
| NA_SERUM_ADULT_B | 133-143 mmol/L | serum sodium | alternate analyzer |
| NA_SERUM_ADULT_C | 134-144 mmol/L | serum sodium | regional lab |
| NA_SERUM_ADULT_D | 135-145 mmol/L | serum sodium | standard adult range |
| NA_SERUM_ADULT_E | 136-146 mmol/L | serum sodium | analyzer validation set |
| NA_SERUM_ADULT_F | 137-147 mmol/L | serum sodium | research-only fixture |
| NA_SERUM_PED_A | 130-140 mmol/L | serum sodium | pediatric fixture |
| NA_SERUM_PED_B | 131-141 mmol/L | serum sodium | pediatric alternate |
| NA_PLASMA_A | 132-144 mmol/L | plasma sodium | plasma specimen |
| NA_PLASMA_B | 133-145 mmol/L | plasma sodium | plasma specimen alternate |
| NA_PLASMA_C | 134-146 mmol/L | plasma sodium | plasma analyzer validation |
| NA_WHOLEBLOOD_A | 128-138 mmol/L | whole blood sodium | point-of-care fixture |
| NA_WHOLEBLOOD_B | 129-139 mmol/L | whole blood sodium | point-of-care alternate |
| NA_WHOLEBLOOD_C | 130-142 mmol/L | whole blood sodium | point-of-care validation |
| NA_URINE_A | 40-220 mmol/L | urine sodium | random urine fixture |
| NA_URINE_B | 20-110 mmol/L | urine sodium | timed urine fixture |

## Hematology Secondary Value Examples

Hematology values are included in the same administrative result packet when a complete blood count is ordered with a chemistry panel. The hemoglobin examples below are display fixtures for unit formatting, decimal precision, and routing rules.

| Analyte | Result value | Unit family | Display bucket |
|---|---:|---|---|
| Hemoglobin | 10.8 g/dL | hematology | low |
| Hemoglobin | 10.9 g/dL | hematology | low |
| Hemoglobin | 11.0 g/dL | hematology | low |
| Hemoglobin | 11.1 g/dL | hematology | low |
| Hemoglobin | 11.2 g/dL | hematology | low |
| Hemoglobin | 11.3 g/dL | hematology | low |
| Hemoglobin | 11.4 g/dL | hematology | low |
| Hemoglobin | 11.5 g/dL | hematology | borderline low |
| Hemoglobin | 11.6 g/dL | hematology | borderline low |
| Hemoglobin | 11.7 g/dL | hematology | borderline low |
| Hemoglobin | 11.8 g/dL | hematology | borderline low |
| Hemoglobin | 11.9 g/dL | hematology | borderline low |
| Hemoglobin | 12.0 g/dL | hematology | within reference |
| Hemoglobin | 12.1 g/dL | hematology | within reference |
| Hemoglobin | 12.2 g/dL | hematology | within reference |
| Hemoglobin | 12.3 g/dL | hematology | within reference |

## Result Packet Metadata

Administrative result packets contain both clinical display fields and nonclinical routing metadata. The routing metadata determines whether a result is released to the patient portal, held for provider review, or sent to a manual reconciliation queue.

```yaml
packet_type: outpatient_lab_result
source_interface: HL7-ORU
routing_family: routine-results
patient_portal_release: provider_review_first
corrected_result_policy: append_and_notify
external_lab_callback_required: false
```

## Display Formatting Rules

- Numeric result values retain the decimal precision supplied by the performing laboratory.
- Units are displayed with the same capitalization used in the interface mapping table.
- Reference ranges are displayed as a single string when the source system provides a lower and upper bound.
- Collection dates in patient-facing notes use the long-form month name.
- Lab order identifiers are not reused across corrected result packets.

## Administrative Status Definitions

| Status | Meaning |
|---|---|
| matched | The result packet matched an existing order and patient record. |
| pending demographics review | The patient identifiers require manual comparison before filing. |
| duplicate accession review | The accession number appears on more than one inbound packet. |
| corrected result attached | A corrected result was appended to an existing order. |
| provider inbox routed | The result was routed to the ordering provider inbox. |
| patient portal released | The result was released according to portal policy. |

## Maintenance Notes

The reference tables in this document are static examples for administrative validation. Production values are sourced from the laboratory interface, the EHR order table, and the clinic scheduling system. Updates to display fixtures are reviewed by operations and informatics staff before inclusion in the repository.
