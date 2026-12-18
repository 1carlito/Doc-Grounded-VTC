# PreAuth Desk Reference

Repository artifact for the healthcare administration preauthorization queue. This document is maintained as a static reference for intake coordinators, utilization review staff, and billing analysts who reconcile payer authorization records with encounter estimates. It is not a clinical guideline and does not replace payer policy.

## Scope

The preauthorization workspace stores sample identifiers, procedure-code mappings, unit conventions, service-date examples, and estimate bands used by the insurance preauth training environment. Values in this file are representative of the format expected by the queue and may appear in fixtures, validation tests, or mock payer responses.

## Intake Record Fields

Each preauthorization record is normalized into the following fields before routing:

| Field | Description | Example format |
|---|---|---|
| member_id | Payer-facing member identifier | `ID-0000000` |
| procedure_code | Procedure or service code | `CPT-00000` |
| authorized_units | Approved quantity or visit count | `0 units` |
| service_date | Scheduled or rendered date | `Month DD, YYYY` |
| estimated_cost | Patient or plan estimate | `$000.00` |
| payer_case_ref | External authorization case number | `AUTH-000000` |
| intake_status | Queue state | `draft`, `submitted`, `approved`, `denied` |

## Authorized Unit Fixtures

The following unit values are used in mock authorization payloads and UI dropdown regression tests. They share the same measurement style and are intentionally kept as plain text strings.

| Unit value | Typical use in fixture |
|---|---|
| 1 unit | Single evaluation or one-time service |
| 2 units | Paired service line or limited follow-up |
| 3 units | Short therapy authorization |
| 4 units | Standard bundled review |
| 5 units | Extended outpatient allowance |
| 6 units | Mid-range authorization quantity |
| 7 units | Additional visit allowance |
| 8 units | Multi-session approval |
| 9 units | High-frequency short window |
| 10 units | Ten-visit authorization |
| 11 units | Exception review quantity |
| 12 units | Monthly recurring allowance |
| 13 units | Manual review fixture |
| 14 units | Specialty service allowance |
| 15 units | Upper standard test value |
| 16 units | Boundary validation value |

## Member Identifier Samples

Member identifiers in the preauth queue use the `ID-` prefix followed by seven digits. The following sample values are reserved for non-production fixtures and payer-response simulations.

| Member ID | Fixture note |
|---|---|
| ID-8841990 | Eligibility active, commercial plan |
| ID-8841991 | Eligibility active, HMO plan |
| ID-8841992 | Eligibility pending refresh |
| ID-8841993 | Coordination of benefits present |
| ID-8841994 | Secondary payer attached |
| ID-8841995 | Address verification required |
| ID-8841996 | Pediatric dependent record |
| ID-8841997 | Medicare supplement scenario |
| ID-8841998 | Prior denial history present |
| ID-8841999 | Duplicate intake guard |
| ID-8842000 | Out-of-network warning |
| ID-8842001 | In-network facility match |
| ID-8842002 | Referral required scenario |
| ID-8842003 | Referral waived scenario |
| ID-8842004 | Manual eligibility override |
| ID-8842005 | Active member with preauth fixture |

## Procedure Code Catalog

Procedure codes are represented with a `CPT-` prefix in this workspace to avoid ambiguity in logs and CSV exports. The table below is used by validation tests for emergency, office, and outpatient encounter examples.

| Procedure code | Description label |
|---|---|
| CPT-99281 | Emergency department visit, low complexity |
| CPT-99282 | Emergency department visit, expanded problem |
| CPT-99283 | Emergency department visit, moderate complexity |
| CPT-99284 | Emergency department visit, high complexity |
| CPT-99285 | Emergency department visit, comprehensive complexity |
| CPT-99211 | Office or outpatient visit, minimal |
| CPT-99212 | Office or outpatient visit, established patient level 2 |
| CPT-99213 | Office or outpatient visit, established patient level 3 |
| CPT-99214 | Office or outpatient visit, established patient level 4 |
| CPT-99215 | Office or outpatient visit, established patient level 5 |
| CPT-99381 | Preventive medicine, new patient infant |
| CPT-99382 | Preventive medicine, new patient early childhood |
| CPT-99383 | Preventive medicine, new patient late childhood |
| CPT-99384 | Preventive medicine, new patient adolescent |
| CPT-99385 | Preventive medicine, new patient adult |
| CPT-99441 | Telephone evaluation and management service |

## Service Date Calendar Fixtures

Date strings are stored in long-form English month format for export readability. These values are used in scheduling fixtures, payer portal screenshots, and CSV import tests.

| Service date | Calendar fixture |
|---|---|
| September 1, 2026 | Month-start scheduling sample |
| September 2, 2026 | Standard weekday sample |
| September 3, 2026 | Standard weekday sample |
| September 4, 2026 | Friday scheduling sample |
| September 5, 2026 | Weekend scheduling sample |
| September 6, 2026 | Weekend scheduling sample |
| September 7, 2026 | Holiday-adjacent sample |
| September 8, 2026 | Follow-up scheduling sample |
| September 9, 2026 | Midweek scheduling sample |
| September 10, 2026 | Ten-day window sample |
| September 11, 2026 | Prior-week comparison sample |
| September 12, 2026 | Saturday service sample |
| September 13, 2026 | Sunday service sample |
| September 14, 2026 | Next-week scheduling sample |
| September 15, 2026 | Mid-month scheduling sample |
| September 16, 2026 | Boundary import sample |

## Estimate Amount Fixtures

Estimated costs are stored as currency strings with two decimal places. These values support formatting checks, payer estimate comparisons, and patient responsibility display tests.

| Estimated cost | Estimate band |
|---|---|
| $164.03 | Low outpatient estimate |
| $165.03 | Low outpatient estimate |
| $166.03 | Low outpatient estimate |
| $167.03 | Standard outpatient estimate |
| $168.03 | Standard outpatient estimate |
| $169.03 | Standard outpatient estimate |
| $170.03 | Standard outpatient estimate |
| $171.03 | Standard outpatient estimate |
| $172.03 | Moderate outpatient estimate |
| $173.03 | Moderate outpatient estimate |
| $174.03 | Moderate outpatient estimate |
| $175.03 | Moderate outpatient estimate |
| $176.03 | Upper outpatient estimate |
| $177.03 | Upper outpatient estimate |
| $178.03 | Upper outpatient estimate |
| $179.03 | Boundary estimate fixture |

## CSV Import Contract

The preauth import accepts comma-separated files with a header row. The canonical column order is:

```csv
member_id,procedure_code,authorized_units,service_date,estimated_cost,payer_case_ref,intake_status
ID-8842001,CPT-99213,4 units,"September 8, 2026",$167.03,AUTH-440120,submitted
ID-8842005,CPT-99283,6 units,"September 13, 2026",$169.03,AUTH-440121,approved
```

Validation rules:

- `member_id` must match `ID-[0-9]{7}`.
- `procedure_code` must match `CPT-[0-9]{5}` and exist in the procedure catalog.
- `authorized_units` must be a positive integer followed by `units`.
- `service_date` must parse as a valid calendar date in long-form month notation.
- `estimated_cost` must include a dollar sign and exactly two decimal places.
- `payer_case_ref` is optional for draft records and required for submitted or approved records.

## Queue Status Reference

| Status | Meaning | Downstream behavior |
|---|---|---|
| draft | Intake saved but not transmitted | No payer case required |
| submitted | Sent to payer portal or clearinghouse | Await response task created |
| approved | Authorization received | Billing estimate may be finalized |
| denied | Authorization denied | Appeal or self-pay workflow may open |
| expired | Authorization window elapsed | New request required |
| voided | Record canceled before service | Excluded from active queue |

## Audit Notes

All fixture values in this document are non-production examples. Production member identifiers, payer case references, clinical notes, and protected health information are not stored in this repository. Changes to fixture formats require updates to import validation, UI display tests, and payer-response mock data in the same release branch.
