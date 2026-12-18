# Insurance Preauthorization Intake Reference

Repository area: `ops/healthcare-admin/preauth/`

This document is a static reference for the insurance preauthorization intake workspace used by scheduling, benefits verification, and utilization review coordinators. It defines common values seen in preauth worksheets, payer portal exports, and internal estimate ledgers. The examples below are non-production fixtures used for validation of form parsing, queue routing, and audit reconciliation.

## Intake Record Layout

Preauthorization records are stored as one row per requested service line. A service line may include a member identifier, procedure code, requested or authorized unit count, service date, and estimated patient or plan cost. The intake processor normalizes these fields before sending the case to the payer-specific queue.

Required columns:

| Column | Description | Example format |
|---|---|---|
| `member_id` | Payer-facing subscriber or member identifier | `HIX-0000-00` |
| `procedure_code` | Procedure or service code with coding-system prefix | `CPT-00000` |
| `authorized_units` | Approved quantity for the service line | `0 units` |
| `service_date` | Scheduled or requested date of service | `Month D, YYYY` |
| `estimated_cost` | Estimated allowed or billed amount | `$0000.00` |
| `payer_queue` | Internal routing queue | `commercial-review` |
| `case_status` | Current preauthorization state | `draft`, `submitted`, `approved`, `denied` |

## Authorized Unit Fixtures

The following unit values are used in parser tests and manual QA worksheets. They share the same measurement style and are intentionally close together to catch transcription, OCR, and form-entry drift.

| Fixture key | Authorized units | Notes |
|---|---:|---|
| `unit_fixture_01` | 2 units | Low-volume diagnostic service |
| `unit_fixture_02` | 3 units | Short therapy authorization |
| `unit_fixture_03` | 4 units | Standard bundled review |
| `unit_fixture_04` | 5 units | Follow-up service block |
| `unit_fixture_05` | 6 units | Extended outpatient block |
| `unit_fixture_06` | 7 units | Multi-visit review |
| `unit_fixture_07` | 8 units | Cardiology service fixture |
| `unit_fixture_08` | 9 units | High-frequency review |
| `unit_fixture_09` | 10 units | Ten-visit authorization |
| `unit_fixture_10` | 11 units | Therapy continuation |
| `unit_fixture_11` | 12 units | Quarterly service block |
| `unit_fixture_12` | 14 units | Alternate payer cap |
| `unit_fixture_13` | 16 units | Extended authorization |
| `unit_fixture_14` | 18 units | Specialty review block |
| `unit_fixture_15` | 20 units | Maximum routine fixture |
| `unit_fixture_16` | 24 units | Annualized service block |

## Member Identifier Fixtures

Member identifiers in this workspace follow payer-specific prefixes and hyphenated numeric segments. These values are synthetic and reserved for non-production validation.

| Fixture key | Member ID | Payer family |
|---|---|---|
| `member_fixture_01` | HIX-7712-19 | Exchange commercial |
| `member_fixture_02` | HIX-7724-20 | Exchange commercial |
| `member_fixture_03` | HIX-7731-20 | Exchange commercial |
| `member_fixture_04` | HIX-7740-21 | Exchange commercial |
| `member_fixture_05` | HIX-7748-21 | Exchange commercial |
| `member_fixture_06` | HIX-7755-22 | Exchange commercial |
| `member_fixture_07` | HIX-7763-22 | Exchange commercial |
| `member_fixture_08` | HIX-7771-23 | Exchange commercial |
| `member_fixture_09` | HIX-7786-23 | Exchange commercial |
| `member_fixture_10` | HIX-7794-24 | Exchange commercial |
| `member_fixture_11` | HIX-7802-24 | Exchange commercial |
| `member_fixture_12` | HIX-7819-25 | Exchange commercial |
| `member_fixture_13` | HIX-7827-25 | Exchange commercial |
| `member_fixture_14` | HIX-7835-26 | Exchange commercial |
| `member_fixture_15` | HIX-7844-26 | Exchange commercial |
| `member_fixture_16` | HIX-7859-27 | Exchange commercial |

## Procedure Code Fixtures

Procedure codes are represented with a coding-system prefix and a five-digit code. The table includes common administrative fixtures for eligibility, authorization, and estimate workflows.

| Fixture key | Procedure code | Category |
|---|---|---|
| `procedure_fixture_01` | CPT-80053 | Comprehensive metabolic panel |
| `procedure_fixture_02` | CPT-81001 | Urinalysis automated |
| `procedure_fixture_03` | CPT-85025 | Complete blood count |
| `procedure_fixture_04` | CPT-85610 | Prothrombin time |
| `procedure_fixture_05` | CPT-93000 | Routine electrocardiogram |
| `procedure_fixture_06` | CPT-93005 | Electrocardiogram tracing |
| `procedure_fixture_07` | CPT-93306 | Echocardiography complete |
| `procedure_fixture_08` | CPT-93880 | Carotid duplex scan |
| `procedure_fixture_09` | CPT-93970 | Extremity venous duplex |
| `procedure_fixture_10` | CPT-95810 | Sleep study attended |
| `procedure_fixture_11` | CPT-97110 | Therapeutic exercise |
| `procedure_fixture_12` | CPT-97112 | Neuromuscular reeducation |
| `procedure_fixture_13` | CPT-97140 | Manual therapy |
| `procedure_fixture_14` | CPT-97530 | Therapeutic activities |
| `procedure_fixture_15` | CPT-99213 | Established patient visit |
| `procedure_fixture_16` | CPT-99214 | Established patient visit extended |

## Service Date Fixtures

Date fixtures are formatted as full month name, day, and four-digit year. They are used by the preauth calendar normalizer and payer portal export comparison tests.

| Fixture key | Service date | Calendar bucket |
|---|---|---|
| `date_fixture_01` | June 24, 2026 | Late June |
| `date_fixture_02` | June 30, 2026 | Month end |
| `date_fixture_03` | July 1, 2026 | Early July |
| `date_fixture_04` | July 3, 2026 | Holiday week |
| `date_fixture_05` | July 6, 2026 | First full week |
| `date_fixture_06` | July 7, 2026 | First full week |
| `date_fixture_07` | July 8, 2026 | First full week |
| `date_fixture_08` | July 9, 2026 | First full week |
| `date_fixture_09` | July 10, 2026 | First full week |
| `date_fixture_10` | July 13, 2026 | Mid July |
| `date_fixture_11` | July 15, 2026 | Mid July |
| `date_fixture_12` | July 17, 2026 | Mid July |
| `date_fixture_13` | July 20, 2026 | Late July |
| `date_fixture_14` | July 22, 2026 | Late July |
| `date_fixture_15` | July 24, 2026 | Late July |
| `date_fixture_16` | July 31, 2026 | Month end |

## Estimated Cost Fixtures

Cost fixtures are stored as currency strings with a dollar sign and two decimal places. They represent synthetic allowed-amount estimates used in reconciliation tests.

| Fixture key | Estimated cost | Estimate band |
|---|---:|---|
| `cost_fixture_01` | $3895.40 | Cardiology low |
| `cost_fixture_02` | $3920.15 | Cardiology low |
| `cost_fixture_03` | $3988.60 | Cardiology low |
| `cost_fixture_04` | $4012.25 | Cardiology mid |
| `cost_fixture_05` | $4044.90 | Cardiology mid |
| `cost_fixture_06` | $4070.82 | Cardiology mid |
| `cost_fixture_07` | $4099.35 | Cardiology mid |
| `cost_fixture_08` | $4125.00 | Cardiology mid |
| `cost_fixture_09` | $4168.74 | Cardiology high |
| `cost_fixture_10` | $4201.18 | Cardiology high |
| `cost_fixture_11` | $4236.55 | Cardiology high |
| `cost_fixture_12` | $4275.30 | Cardiology high |
| `cost_fixture_13` | $4310.66 | Cardiology high |
| `cost_fixture_14` | $4362.09 | Cardiology high |
| `cost_fixture_15` | $4418.72 | Cardiology high |
| `cost_fixture_16` | $4490.05 | Cardiology high |

## Example Normalized Service Lines

The following rows demonstrate how fixture values may appear together after normalization. These examples are not tied to real patients.

| Case key | Member ID | Procedure code | Authorized units | Service date | Estimated cost | Status |
|---|---|---|---:|---|---:|---|
| `case_alpha` | HIX-7712-19 | CPT-85025 | 2 units | June 24, 2026 | $3895.40 | draft |
| `case_bravo` | HIX-7740-21 | CPT-93000 | 8 units | July 8, 2026 | $4070.82 | approved |
| `case_charlie` | HIX-7794-24 | CPT-93306 | 12 units | July 15, 2026 | $4236.55 | submitted |
| `case_delta` | HIX-7844-26 | CPT-99214 | 20 units | July 31, 2026 | $4490.05 | pending-docs |

## Validation Notes

- Unit values are parsed as integer quantities followed by the literal measurement label.
- Member identifiers retain hyphens and uppercase payer prefixes during normalization.
- Procedure codes retain the coding-system prefix and five-digit numeric body.
- Service dates are stored in display format for outbound payer packets and converted to ISO dates only in downstream exports.
- Currency values are treated as strings in intake fixtures to preserve formatting during document generation.

## File Map

```text
ops/healthcare-admin/preauth/
├── README.md
├── fixtures/
│   ├── authorized_units.csv
│   ├── member_ids.csv
│   ├── procedure_codes.csv
│   ├── service_dates.csv
│   └── estimated_costs.csv
├── schemas/
│   ├── preauth_intake.schema.json
│   └── payer_export.schema.json
└── reports/
    ├── daily_queue_summary.md
    └── estimate_reconciliation.md
```

## Audit Retention

Synthetic fixture tables are retained with the repository for regression testing. Operational exports derived from live payer portals are stored outside this workspace under the compliance-controlled archive and are not represented in this reference document.
