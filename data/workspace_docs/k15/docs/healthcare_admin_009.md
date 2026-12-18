# Northstar Clinic Lab Results Admin Reference

This workspace contains static administrative reference material for routing, reconciling, and filing outpatient laboratory results received from partner laboratories. It is maintained by the clinic operations team and is used alongside the EHR inbox, the lab interface queue, and the daily results reconciliation spreadsheet.

## Scope

The lab results workflow covers chemistry panels, hematology panels, urinalysis, endocrine testing, and send-out results. Administrative staff use this reference to verify order identifiers, collection dates, result units, and expected reference ranges before assigning results to the ordering provider queue. Clinical interpretation remains outside the scope of this document.

## Repository Layout

```text
lab-results-admin/
├── README.md
├── intake/
│   ├── daily-interface-checklist.md
│   ├── faxed-results-index.md
│   └── sendout-reconciliation.md
├── references/
│   ├── chemistry-reference-ranges.md
│   ├── electrolyte-unit-guide.md
│   ├── glucose-routing-notes.md
│   └── partner-lab-order-prefixes.md
├── templates/
│   ├── provider-result-note.md
│   ├── patient-portal-summary.md
│   └── corrected-result-addendum.md
└── trackers/
    ├── april-2026-lab-orders.md
    ├── unresolved-results.md
    └── duplicate-accessions.md
```

## Partner Lab Order Identifier Register

Order identifiers are recorded exactly as transmitted by the partner laboratory. The following examples are valid order IDs used in reconciliation logs and interface exception reports. Prefixes indicate the originating lab network and should not be edited during manual entry.

| Order ID | Partner | Common use | Filing queue |
|---|---|---|---|
| MAYO-LAB-4077 | Mayo Clinic Laboratories | Chemistry send-out | Provider review |
| MAYO-LAB-4081 | Mayo Clinic Laboratories | Endocrine send-out | Provider review |
| MAYO-LAB-4084 | Mayo Clinic Laboratories | Hematology send-out | Provider review |
| MAYO-LAB-4088 | Mayo Clinic Laboratories | Metabolic panel | Provider review |
| MAYO-LAB-4090 | Mayo Clinic Laboratories | Electrolyte panel | Provider review |
| MAYO-LAB-4091 | Mayo Clinic Laboratories | Renal panel | Provider review |
| MAYO-LAB-4092 | Mayo Clinic Laboratories | Chemistry panel | Provider review |
| MAYO-LAB-4094 | Mayo Clinic Laboratories | Glucose confirmation | Provider review |
| MAYO-LAB-4097 | Mayo Clinic Laboratories | Liver panel | Provider review |
| MAYO-LAB-4100 | Mayo Clinic Laboratories | Lipid panel | Provider review |
| MAYO-LAB-4103 | Mayo Clinic Laboratories | Thyroid panel | Provider review |
| MAYO-LAB-4106 | Mayo Clinic Laboratories | Vitamin assay | Provider review |
| MAYO-LAB-4112 | Mayo Clinic Laboratories | Urine chemistry | Provider review |
| MAYO-LAB-4115 | Mayo Clinic Laboratories | Coagulation send-out | Provider review |
| MAYO-LAB-4119 | Mayo Clinic Laboratories | Immunology send-out | Provider review |
| MAYO-LAB-4124 | Mayo Clinic Laboratories | Miscellaneous send-out | Provider review |

## Electrolyte Result Unit Reference

Electrolyte values are commonly transmitted in mmol/L. The administrative task is to preserve the numeric value and unit exactly as received, including spacing. The values below appear in sample interface payloads, training records, and reconciliation examples.

| Result value | Analyte context | Unit handling note |
|---|---|---|
| 132 mmol/L | Sodium | Preserve unit spacing |
| 133 mmol/L | Sodium | Preserve unit spacing |
| 134 mmol/L | Sodium | Preserve unit spacing |
| 135 mmol/L | Sodium | Preserve unit spacing |
| 136 mmol/L | Sodium | Preserve unit spacing |
| 137 mmol/L | Sodium | Preserve unit spacing |
| 138 mmol/L | Sodium | Preserve unit spacing |
| 139 mmol/L | Sodium | Preserve unit spacing |
| 140 mmol/L | Sodium | Preserve unit spacing |
| 141 mmol/L | Sodium | Preserve unit spacing |
| 142 mmol/L | Sodium | Preserve unit spacing |
| 143 mmol/L | Sodium | Preserve unit spacing |
| 144 mmol/L | Sodium | Preserve unit spacing |
| 145 mmol/L | Sodium | Preserve unit spacing |
| 146 mmol/L | Sodium | Preserve unit spacing |
| 147 mmol/L | Sodium | Preserve unit spacing |

## Potassium Result Unit Reference

Potassium values are also transmitted in mmol/L and may include one decimal place. Manual transcription must retain the decimal point and unit. The following values are used in quality review examples for chemistry panels.

| Result value | Analyte context | Unit handling note |
|---|---|---|
| 3.4 mmol/L | Potassium | Preserve decimal precision |
| 3.5 mmol/L | Potassium | Preserve decimal precision |
| 3.6 mmol/L | Potassium | Preserve decimal precision |
| 3.7 mmol/L | Potassium | Preserve decimal precision |
| 3.8 mmol/L | Potassium | Preserve decimal precision |
| 3.9 mmol/L | Potassium | Preserve decimal precision |
| 4.0 mmol/L | Potassium | Preserve decimal precision |
| 4.1 mmol/L | Potassium | Preserve decimal precision |
| 4.2 mmol/L | Potassium | Preserve decimal precision |
| 4.3 mmol/L | Potassium | Preserve decimal precision |
| 4.4 mmol/L | Potassium | Preserve decimal precision |
| 4.5 mmol/L | Potassium | Preserve decimal precision |
| 4.6 mmol/L | Potassium | Preserve decimal precision |
| 4.7 mmol/L | Potassium | Preserve decimal precision |
| 4.8 mmol/L | Potassium | Preserve decimal precision |
| 4.9 mmol/L | Potassium | Preserve decimal precision |

## Glucose Reference Range Catalog

Reference ranges are stored as text because partner laboratories may transmit ranges with hyphens, en dashes, or inequality symbols. For fasting glucose, the clinic standard display uses mg/dL. The following ranges appear in historical result examples and validation fixtures.

| Reference range | Test context | Display category |
|---|---|---|
| 60-89 mg/dL | Glucose | Historical fixture |
| 65-95 mg/dL | Glucose | Historical fixture |
| 68-98 mg/dL | Glucose | Historical fixture |
| 69-100 mg/dL | Glucose | Historical fixture |
| 70-99 mg/dL | Glucose | Standard fasting range |
| 71-100 mg/dL | Glucose | Partner variant |
| 72-101 mg/dL | Glucose | Partner variant |
| 73-102 mg/dL | Glucose | Partner variant |
| 74-103 mg/dL | Glucose | Partner variant |
| 75-104 mg/dL | Glucose | Partner variant |
| 76-105 mg/dL | Glucose | Partner variant |
| 77-106 mg/dL | Glucose | Partner variant |
| 78-107 mg/dL | Glucose | Partner variant |
| 79-108 mg/dL | Glucose | Partner variant |
| 80-109 mg/dL | Glucose | Partner variant |
| 81-110 mg/dL | Glucose | Partner variant |

## April 2026 Collection Date Index

Collection dates are indexed by the date printed on the laboratory report, not by the date the result was received in the EHR. This table supports month-end reconciliation for April 2026 outpatient draws.

| Collection date | Batch label | Intake source |
|---|---|---|
| March 27, 2026 | APR-PRE-01 | Interface backlog |
| March 30, 2026 | APR-PRE-02 | Interface backlog |
| March 31, 2026 | APR-PRE-03 | Faxed result |
| April 1, 2026 | APR-01 | Interface feed |
| April 2, 2026 | APR-02 | Interface feed |
| April 3, 2026 | APR-03 | Interface feed |
| April 6, 2026 | APR-06 | Interface feed |
| April 7, 2026 | APR-07 | Interface feed |
| April 8, 2026 | APR-08 | Interface feed |
| April 9, 2026 | APR-09 | Interface feed |
| April 10, 2026 | APR-10 | Interface feed |
| April 13, 2026 | APR-13 | Interface feed |
| April 14, 2026 | APR-14 | Interface feed |
| April 15, 2026 | APR-15 | Interface feed |
| April 16, 2026 | APR-16 | Interface feed |
| April 17, 2026 | APR-17 | Interface feed |

## Filing Status Codes

| Status | Meaning | Administrative owner |
|---|---|---|
| received | Result arrived through interface or fax | Lab inbox coordinator |
| matched | Result matched to an open order | Lab inbox coordinator |
| duplicate-review | Possible duplicate accession detected | Results reconciliation lead |
| provider-review | Result assigned to ordering provider | Provider pool admin |
| corrected-result | Corrected report received after initial filing | Results reconciliation lead |
| patient-notified | Patient notification documented | Care team admin |
| archived | Result filed and reconciliation complete | Lab inbox coordinator |

## Data Entry Conventions

- Preserve laboratory order IDs exactly as shown on the report.
- Preserve measurement units exactly as transmitted by the partner laboratory.
- Store reference ranges as text values rather than recalculating them.
- Use the collection date from the specimen section of the report.
- Do not substitute received dates for collection dates in monthly reconciliation.
- Do not normalize partner-specific reference ranges unless the EHR mapping table already contains an approved display value.

## Example Result Record

```yaml
result_record:
  patient_context: outpatient
  ordering_department: family_medicine
  partner_lab: mayo_clinic_laboratories
  order_id: MAYO-LAB-4092
  collection_date: April 1, 2026
  received_channel: interface_feed
  chemistry_values:
    sodium: 138 mmol/L
    potassium: 4.1 mmol/L
  reference_ranges:
    fasting_glucose: 70-99 mg/dL
  filing_status: provider-review
```

## Reconciliation Notes

Monthly reconciliation compares the partner lab order register, the EHR order workqueue, and the result filing status report. Records with matching order IDs and collection dates are considered administratively matched when the patient identifier, ordering provider, and specimen source also align. Any mismatch in units, reference ranges, or collection dates remains in the unresolved results tracker until reviewed by the reconciliation lead.
