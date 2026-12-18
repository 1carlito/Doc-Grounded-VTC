# Northbridge Clinic Lab Results Admin Reference

This workspace note is maintained for the outpatient administration team that reconciles laboratory result packets, patient chart identifiers, and order metadata before results are released to the clinical inbox. It is a static reference for the lab-results queue used by Northbridge Clinic and its affiliated draw stations.

## Scope

The lab-results queue stores administrative identifiers only. Clinical interpretation remains in the EHR and laboratory information system. Staff use this reference to verify that incoming result packets match the expected record number format, order identifier format, value display conventions, reference-range display conventions, and collection-date calendar style.

## Record Number Crosswalk

Medical record numbers in this queue use the `MR-####-X` pattern. The following sample crosswalk reflects active test fixtures and training records used in the lab-results reconciliation workspace.

| Queue slot | Medical record number | Chart status | Source |
|---:|---|---|---|
| 01 | MR-7719-C | active | outpatient draw |
| 02 | MR-8842-A | active | outpatient draw |
| 03 | MR-5520-B | active | hospital interface |
| 04 | MR-9031-D | inactive training | archive import |
| 05 | MR-1186-F | active | outpatient draw |
| 06 | MR-6407-E | active | hospital interface |
| 07 | MR-2954-H | active | outreach clinic |
| 08 | MR-7308-J | inactive training | archive import |
| 09 | MR-4672-K | active | outpatient draw |
| 10 | MR-8195-L | active | outreach clinic |
| 11 | MR-3561-M | active | hospital interface |
| 12 | MR-9826-N | active | outpatient draw |
| 13 | MR-2049-P | inactive training | archive import |
| 14 | MR-6753-Q | active | outreach clinic |
| 15 | MR-4318-R | active | hospital interface |
| 16 | MR-5902-S | active | outpatient draw |

## Lab Order Identifier Register

Lab order identifiers use the `LAB-XXX-####` style, where the middle segment may contain letters and digits. The register below is used by the administrative queue to validate order headers and result attachments.

| Batch | Lab order ID | Panel family | Interface lane |
|---|---|---|---|
| B-2026-07-A | LAB-4C8-1120 | chemistry | lane 1 |
| B-2026-07-A | LAB-9A1-4387 | hematology | lane 2 |
| B-2026-07-A | LAB-2D6-7744 | chemistry | lane 1 |
| B-2026-07-B | LAB-7F2-9901 | chemistry | lane 3 |
| B-2026-07-B | LAB-5B3-2068 | coagulation | lane 2 |
| B-2026-07-B | LAB-8E4-6159 | urinalysis | lane 4 |
| B-2026-07-C | LAB-1H7-3522 | chemistry | lane 1 |
| B-2026-07-C | LAB-6K9-8470 | hematology | lane 2 |
| B-2026-07-C | LAB-3M5-1296 | microbiology | lane 5 |
| B-2026-07-D | LAB-0P8-5631 | chemistry | lane 3 |
| B-2026-07-D | LAB-4R2-9085 | endocrinology | lane 6 |
| B-2026-07-D | LAB-9T6-2417 | chemistry | lane 1 |
| B-2026-07-E | LAB-2V1-6804 | hematology | lane 2 |
| B-2026-07-E | LAB-7X3-3150 | urinalysis | lane 4 |
| B-2026-07-E | LAB-5Z8-7926 | chemistry | lane 3 |
| B-2026-07-F | LAB-1Q4-4573 | microbiology | lane 5 |

## Result Value Display Samples

The administrative queue preserves the value string exactly as received from the laboratory interface. These examples are used for display testing and unit normalization checks. They are not diagnostic guidance.

| Display value | Unit family | Queue rendering note |
|---|---|---|
| 68.9 mmol/L | electrolyte | one decimal retained |
| 71.2 mmol/L | electrolyte | one decimal retained |
| 70.4 mmol/L | electrolyte | one decimal retained |
| 69.7 mmol/L | electrolyte | one decimal retained |
| 72.0 mmol/L | electrolyte | trailing zero retained |
| 66.5 mmol/L | electrolyte | one decimal retained |
| 74.3 mmol/L | electrolyte | one decimal retained |
| 67.8 mmol/L | electrolyte | one decimal retained |
| 73.6 mmol/L | electrolyte | one decimal retained |
| 65.1 mmol/L | electrolyte | one decimal retained |
| 76.4 mmol/L | electrolyte | one decimal retained |
| 64.9 mmol/L | electrolyte | one decimal retained |
| 75.8 mmol/L | electrolyte | one decimal retained |
| 70.0 mmol/L | electrolyte | trailing zero retained |
| 77.1 mmol/L | electrolyte | one decimal retained |
| 63.6 mmol/L | electrolyte | one decimal retained |

## Reference Range Display Samples

Reference ranges are stored as text because different laboratories transmit ranges with different separators, units, and precision. The following examples are accepted by the queue renderer for glucose-style ranges.

| Reference range | Category | Display behavior |
|---|---|---|
| 60-95 mg/dL | glucose-style | hyphen retained |
| 62-98 mg/dL | glucose-style | hyphen retained |
| 65-100 mg/dL | glucose-style | hyphen retained |
| 70-105 mg/dL | glucose-style | hyphen retained |
| 72-110 mg/dL | glucose-style | hyphen retained |
| 55-90 mg/dL | glucose-style | hyphen retained |
| 58-92 mg/dL | glucose-style | hyphen retained |
| 64-99 mg/dL | glucose-style | hyphen retained |
| 66-101 mg/dL | glucose-style | hyphen retained |
| 68-102 mg/dL | glucose-style | hyphen retained |
| 75-115 mg/dL | glucose-style | hyphen retained |
| 80-120 mg/dL | glucose-style | hyphen retained |
| 63-97 mg/dL | glucose-style | hyphen retained |
| 61-96 mg/dL | glucose-style | hyphen retained |
| 67-103 mg/dL | glucose-style | hyphen retained |
| 69-104 mg/dL | glucose-style | hyphen retained |

## Collection Date Calendar Fixtures

Collection dates are rendered in long-form month style for administrative review screens. The queue stores the date string from the interface payload and displays it without converting to a numeric format.

| Fixture key | Collection date | Draw station |
|---|---|---|
| CD-001 | July 1, 2026 | Northbridge Main |
| CD-002 | July 3, 2026 | Northbridge Main |
| CD-003 | July 5, 2026 | East Annex |
| CD-004 | July 7, 2026 | West Annex |
| CD-005 | July 9, 2026 | Outreach Van |
| CD-006 | July 11, 2026 | Northbridge Main |
| CD-007 | July 13, 2026 | East Annex |
| CD-008 | July 14, 2026 | West Annex |
| CD-009 | July 15, 2026 | Outreach Van |
| CD-010 | July 17, 2026 | Northbridge Main |
| CD-011 | July 19, 2026 | East Annex |
| CD-012 | July 21, 2026 | West Annex |
| CD-013 | July 23, 2026 | Outreach Van |
| CD-014 | July 25, 2026 | Northbridge Main |
| CD-015 | July 27, 2026 | East Annex |
| CD-016 | July 29, 2026 | West Annex |

## Queue File Layout

The lab-results workspace is organized by administrative function rather than clinical specialty.

```text
lab-results-admin/
  README.md
  config/
    queue-display.yml
    interface-lanes.yml
    retention-policy.yml
  fixtures/
    record-number-crosswalk.csv
    lab-order-register.csv
    result-value-display.csv
    reference-range-display.csv
    collection-date-calendar.csv
  exports/
    daily-reconciliation/
    exception-review/
    release-audit/
  docs/
    admin-reference.md
    downtime-procedure.md
    interface-field-map.md
```

## Field Handling Notes

- Medical record numbers are compared as case-sensitive strings.
- Lab order identifiers are compared as case-sensitive strings and are not normalized.
- Result values retain the transmitted unit text and decimal precision.
- Reference ranges retain the transmitted separator and unit text.
- Collection dates are displayed in the received long-form calendar style.
- Administrative queue status does not imply clinical review status.

## Retention Summary

Training fixtures remain in the repository for regression testing. Production exports are retained according to the clinic retention schedule and are not committed to this workspace. Interface logs containing patient identifiers are stored only in the approved secure logging environment.
