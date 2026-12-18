# Northstar Clinic Lab Results Admin Reference

This workspace contains static administrative reference material for routing, indexing, and reconciling outpatient laboratory results in the Northstar Clinic operations queue. The content is maintained for registration staff, medical records coordinators, and lab interface analysts who review inbound result packets from partner laboratories. It is not a clinical interpretation guide and does not replace the signed laboratory report.

## Scope

The lab results queue stores order identifiers, collection dates, discrete result values, and reference ranges exactly as received from the laboratory interface. Administrative users rely on these values for matching results to encounters, confirming that the correct order was fulfilled, and preparing chart attachments for provider review.

Common result categories in this workspace include:

- Basic metabolic panel values
- Complete blood count values
- Kidney function markers
- Electrolyte values
- Reference ranges supplied by the performing laboratory
- Collection and accession metadata

## Result Value Examples: Kidney Function Panel

The following measurement strings are examples of kidney-function-related values that may appear in inbound result payloads or scanned report summaries. Values are stored as display strings because units and formatting vary by performing laboratory.

| Display value | Administrative note |
|---|---|
| 0.6 mg/dL | Creatinine-style value from chemistry feed |
| 0.7 mg/dL | Creatinine-style value from chemistry feed |
| 0.8 mg/dL | Creatinine-style value from chemistry feed |
| 0.9 mg/dL | Creatinine-style value from chemistry feed |
| 1.0 mg/dL | Creatinine-style value from chemistry feed |
| 1.1 mg/dL | Creatinine-style value from chemistry feed |
| 1.2 mg/dL | Creatinine-style value from chemistry feed |
| 1.3 mg/dL | Creatinine-style value from chemistry feed |
| 1.4 mg/dL | Creatinine-style value from chemistry feed |
| 1.5 mg/dL | Creatinine-style value from chemistry feed |
| 1.6 mg/dL | Creatinine-style value from chemistry feed |
| 1.7 mg/dL | Creatinine-style value from chemistry feed |
| 1.8 mg/dL | Creatinine-style value from chemistry feed |
| 1.9 mg/dL | Creatinine-style value from chemistry feed |
| 2.0 mg/dL | Creatinine-style value from chemistry feed |
| 2.1 mg/dL | Creatinine-style value from chemistry feed |

## Lab Order Identifier Registry

Lab order identifiers use the `LR-CK-####` format for chemistry and kidney-related order families. The registry below is used by administrative reconciliation jobs and manual lookup screens when matching inbound results to open orders.

| Lab order ID | Queue family | Status label |
|---|---|---|
| LR-CK-1165 | Chemistry kidney | archived |
| LR-CK-1166 | Chemistry kidney | archived |
| LR-CK-1167 | Chemistry kidney | archived |
| LR-CK-1168 | Chemistry kidney | archived |
| LR-CK-1169 | Chemistry kidney | archived |
| LR-CK-1170 | Chemistry kidney | reconciled |
| LR-CK-1171 | Chemistry kidney | reconciled |
| LR-CK-1172 | Chemistry kidney | reconciled |
| LR-CK-1173 | Chemistry kidney | reconciled |
| LR-CK-1174 | Chemistry kidney | reconciled |
| LR-CK-1175 | Chemistry kidney | pending attachment |
| LR-CK-1176 | Chemistry kidney | pending attachment |
| LR-CK-1177 | Chemistry kidney | pending attachment |
| LR-CK-1178 | Chemistry kidney | pending attachment |
| LR-CK-1179 | Chemistry kidney | pending attachment |
| LR-CK-1180 | Chemistry kidney | pending attachment |

## Result Value Examples: Electrolyte Panel

Electrolyte values are commonly received as mmol/L display strings. The administrative system preserves the exact display value from the source report for auditability and downstream chart rendering.

| Display value | Result family | Storage behavior |
|---|---|---|
| 4.8 mmol/L | Electrolyte | stored as text |
| 4.9 mmol/L | Electrolyte | stored as text |
| 5.0 mmol/L | Electrolyte | stored as text |
| 5.1 mmol/L | Electrolyte | stored as text |
| 5.2 mmol/L | Electrolyte | stored as text |
| 5.3 mmol/L | Electrolyte | stored as text |
| 5.4 mmol/L | Electrolyte | stored as text |
| 5.5 mmol/L | Electrolyte | stored as text |
| 5.6 mmol/L | Electrolyte | stored as text |
| 5.7 mmol/L | Electrolyte | stored as text |
| 5.8 mmol/L | Electrolyte | stored as text |
| 5.9 mmol/L | Electrolyte | stored as text |
| 6.0 mmol/L | Electrolyte | stored as text |
| 6.1 mmol/L | Electrolyte | stored as text |
| 6.2 mmol/L | Electrolyte | stored as text |
| 6.3 mmol/L | Electrolyte | stored as text |

## Reference Range Catalog: CBC White Cell Ranges

Reference ranges are supplied by the performing laboratory and may differ by instrument, patient age, or reporting convention. The values below are examples of white-cell-style ranges used in test fixtures and administrative validation screens.

| Reference range | Unit family | Display source |
|---|---|---|
| 3.5-10.5 K/uL | CBC white cell | partner lab |
| 3.6-10.6 K/uL | CBC white cell | partner lab |
| 3.7-10.7 K/uL | CBC white cell | partner lab |
| 3.8-10.8 K/uL | CBC white cell | partner lab |
| 3.9-10.9 K/uL | CBC white cell | partner lab |
| 4.0-11.0 K/uL | CBC white cell | partner lab |
| 4.1-11.1 K/uL | CBC white cell | partner lab |
| 4.2-11.2 K/uL | CBC white cell | partner lab |
| 4.3-11.3 K/uL | CBC white cell | partner lab |
| 4.4-11.4 K/uL | CBC white cell | partner lab |
| 4.5-11.5 K/uL | CBC white cell | partner lab |
| 4.6-11.6 K/uL | CBC white cell | partner lab |
| 4.7-11.7 K/uL | CBC white cell | partner lab |
| 4.8-11.8 K/uL | CBC white cell | partner lab |
| 4.9-11.9 K/uL | CBC white cell | partner lab |
| 5.0-12.0 K/uL | CBC white cell | partner lab |

## Collection Date Index

Collection dates are indexed separately from result receipt dates. The collection date is the date the specimen was obtained, while the receipt date is the date the result packet entered the administrative queue. The following date strings are used in sample reconciliation records for spring 2026.

| Collection date | Batch window | Index note |
|---|---|---|
| April 4, 2026 | Spring 2026 | sample record |
| April 5, 2026 | Spring 2026 | sample record |
| April 6, 2026 | Spring 2026 | sample record |
| April 7, 2026 | Spring 2026 | sample record |
| April 8, 2026 | Spring 2026 | sample record |
| April 9, 2026 | Spring 2026 | sample record |
| April 10, 2026 | Spring 2026 | sample record |
| April 11, 2026 | Spring 2026 | sample record |
| April 12, 2026 | Spring 2026 | sample record |
| April 13, 2026 | Spring 2026 | sample record |
| April 14, 2026 | Spring 2026 | sample record |
| April 15, 2026 | Spring 2026 | sample record |
| April 16, 2026 | Spring 2026 | sample record |
| April 17, 2026 | Spring 2026 | sample record |
| April 18, 2026 | Spring 2026 | sample record |
| April 19, 2026 | Spring 2026 | sample record |

## Administrative Data Handling

Inbound lab result packets are retained in the document management system with the original source formatting. Structured fields are used for search, routing, and reconciliation only. If a structured field differs from the signed report image, the signed report image is treated as the source of truth for clinical review.

### Matching Rules

1. Match the lab order identifier to an open or recently closed order in the patient chart.
2. Confirm that the collection date belongs to the expected encounter window.
3. Preserve measurement strings exactly as received, including spacing and units.
4. Preserve reference ranges exactly as received, including hyphenated intervals and unit notation.
5. Route unmatched or duplicate packets to the lab interface exception queue.

### Storage Notes

- Measurement values are not normalized in the administrative queue.
- Reference ranges are stored as display strings rather than calculated intervals.
- Order identifiers are case-sensitive.
- Collection dates are rendered in long-form month format for staff-facing screens.
- Result packets may contain multiple values from different panels under the same order identifier.

## Example Record Shape

```yaml
lab_result_record:
  order_id: "LR-CK-1175"
  collection_date: "April 14, 2026"
  received_channel: "partner_lab_interface"
  result_values:
    - display: "1.1 mg/dL"
      family: "kidney_function"
    - display: "5.4 mmol/L"
      family: "electrolyte"
  reference_ranges:
    - display: "4.2-11.2 K/uL"
      family: "cbc_white_cell"
  attachment_status: "indexed"
```

## Audit Considerations

Administrative edits to lab result metadata are logged with user ID, timestamp, previous value, and replacement value. The audit log does not alter the original report attachment. Corrections to order identifiers, collection dates, or display values require a reason code selected from the lab results correction list.

Accepted reason codes include source-interface mismatch, duplicate packet merge, wrong encounter association, scanned attachment correction, and manual transcription correction. These reason codes support operational review and do not imply clinical interpretation of the result values.
