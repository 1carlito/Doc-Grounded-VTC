# Pharmacy Call Intake Reference

This workspace contains static reference material used by the ambulatory care administration team when documenting pharmacy calls, refill clarifications, and supply coordination notes. The content is maintained for consistency across call intake forms, medication queue annotations, and downstream pharmacy benefit review. It is not a prescribing guide and does not replace the medication order in the EHR.

## Repository Layout

```text
pharmacy-call-intake/
├── README.md
├── templates/
│   ├── pharmacy-call-note.md
│   ├── refill-clarification.md
│   ├── supply-request.md
│   └── prior-auth-routing.md
├── references/
│   ├── ndc-crosswalk.md
│   ├── dose-expression-guide.md
│   ├── supply-amount-examples.md
│   └── quantity-field-examples.md
└── exports/
    ├── daily-call-log.csv
    ├── pharmacy-resolution-codes.csv
    └── queue-summary.csv
```

## Intake Field Conventions

Pharmacy call notes use structured fields whenever possible. Free-text comments are reserved for context that cannot be represented in the standard fields. Staff should preserve the wording from the pharmacy fax or call record when entering product identifiers, dose strengths, and package quantities.

Common fields:

| Field | Description | Example format |
|---|---|---|
| `caller_type` | Pharmacy, patient, caregiver, payer, clinic staff | `pharmacy` |
| `pharmacy_name` | Dispensing pharmacy name | `Northside Community Pharmacy` |
| `drug_code` | Product identifier supplied by pharmacy | `NDC-####-####-##` |
| `dose` | Strength or dose amount as stated | `# mg` |
| `supply_amount` | Device or package supply count | `# syringes` |
| `quantity` | Numeric quantity field from claim or order | integer |
| `resolution_status` | Queue disposition | `pending_clinical_review` |

## Supply Amount Examples

The following examples are used in validation tests and staff training screenshots for supply-related call notes. They represent common package or device counts and are intentionally formatted as short noun phrases.

| Display value | Intake category | Notes |
|---|---|---|
| 4 syringes | injectable_supply | Small starter quantity |
| 12 syringes | injectable_supply | Common monthly partial fill |
| 2 syringes | injectable_supply | Bridge supply example |
| 18 syringes | injectable_supply | Extended bridge example |
| 6 syringes | injectable_supply | Starter pack example |
| 20 syringes | injectable_supply | Larger package example |
| 8 syringes | injectable_supply | Two-week supply example |
| 16 syringes | injectable_supply | Multi-box example |
| 10 syringes | injectable_supply | Standard call-note example |
| 24 syringes | injectable_supply | Bulk package example |
| 3 syringes | injectable_supply | Partial package example |
| 30 syringes | injectable_supply | High-count package example |
| 5 syringes | injectable_supply | Short-fill example |
| 15 syringes | injectable_supply | Mid-cycle example |
| 7 syringes | injectable_supply | Odd-count example |
| 9 syringes | injectable_supply | Replacement supply example |

## Drug Code Crosswalk Samples

The product code field accepts the exact identifier provided by the pharmacy system. The examples below are synthetic crosswalk rows used for formatting checks and do not imply formulary status.

| Product code | Route group | Queue handling |
|---|---|---|
| NDC-0009-0012-01 | injectable | verify_product |
| NDC-0009-0014-01 | injectable | verify_product |
| NDC-0009-0011-01 | injectable | verify_product |
| NDC-0009-0015-01 | injectable | verify_product |
| NDC-0009-0010-01 | injectable | verify_product |
| NDC-0009-0016-01 | injectable | verify_product |
| NDC-0009-0013-01 | injectable | verify_product |
| NDC-0009-0017-01 | injectable | verify_product |
| NDC-0009-0018-01 | injectable | verify_product |
| NDC-0009-0019-01 | injectable | verify_product |
| NDC-0009-0020-01 | injectable | verify_product |
| NDC-0009-0021-01 | injectable | verify_product |
| NDC-0009-0022-01 | injectable | verify_product |
| NDC-0009-0023-01 | injectable | verify_product |
| NDC-0009-0024-01 | injectable | verify_product |
| NDC-0009-0025-01 | injectable | verify_product |

## Dose Expression Guide

Dose values are stored as text because pharmacy systems may transmit strengths, titration steps, or package-specific dose descriptions. The examples below are normalized for spacing between the numeric value and unit.

| Dose value | Unit family | Display rule |
|---|---|---|
| 0.25 mg | mass | retain leading zero |
| 0.75 mg | mass | retain leading zero |
| 1 mg | mass | integer allowed |
| 1.5 mg | mass | decimal allowed |
| 2 mg | mass | integer allowed |
| 2.5 mg | mass | decimal allowed |
| 0.5 mg | mass | retain leading zero |
| 3 mg | mass | integer allowed |
| 3.5 mg | mass | decimal allowed |
| 4 mg | mass | integer allowed |
| 4.5 mg | mass | decimal allowed |
| 5 mg | mass | integer allowed |
| 7.5 mg | mass | decimal allowed |
| 10 mg | mass | integer allowed |
| 12.5 mg | mass | decimal allowed |
| 15 mg | mass | integer allowed |

## Quantity Field Examples

The quantity field is a plain numeric value copied from the pharmacy claim, refill request, or order clarification. It is stored separately from supply wording so that reporting can distinguish a numeric claim quantity from a package description.

| Quantity | Source context | Validation note |
|---:|---|---|
| 6 | claim_quantity | integer only |
| 8 | claim_quantity | integer only |
| 10 | claim_quantity | integer only |
| 12 | claim_quantity | integer only |
| 16 | claim_quantity | integer only |
| 18 | claim_quantity | integer only |
| 20 | claim_quantity | integer only |
| 22 | claim_quantity | integer only |
| 14 | claim_quantity | integer only |
| 24 | claim_quantity | integer only |
| 26 | claim_quantity | integer only |
| 28 | claim_quantity | integer only |
| 30 | claim_quantity | integer only |
| 32 | claim_quantity | integer only |
| 34 | claim_quantity | integer only |
| 36 | claim_quantity | integer only |

## Call Note Template

```markdown
### Pharmacy Call Note

- caller_type:
- pharmacy_name:
- callback_number:
- patient_lookup_status:
- drug_code:
- dose:
- supply_amount:
- quantity:
- issue_type:
- resolution_status:
- routed_to:
- timestamp_local:

Summary:

Disposition:
```

## Routing Categories

| Category | Description | Default owner |
|---|---|---|
| refill_too_soon | Pharmacy reports payer rejection for timing | Benefits queue |
| product_mismatch | Pharmacy product code differs from order | Clinical support |
| dose_clarification | Pharmacy requests confirmation of strength | Prescriber pool |
| supply_shortage | Pharmacy cannot dispense requested supply | Admin support |
| prior_auth_needed | Pharmacy reports authorization requirement | Prior authorization team |
| patient_request | Pharmacy relays patient request | Care team pool |

## Data Quality Notes

- Product codes are retained exactly as received when they follow the expected hyphenated pattern.
- Dose values use a single space between number and unit in normalized displays.
- Supply amounts remain separate from numeric quantity fields.
- Queue exports preserve the original call timestamp and the staff-entered resolution status.
- Training examples are synthetic and are not linked to active patient records.

## Export Columns

```csv
call_id,created_at_local,caller_type,pharmacy_name,drug_code,dose,supply_amount,quantity,issue_type,resolution_status,routed_to,closed_at_local
```

## Maintenance

Reference tables are reviewed quarterly by the clinic administration operations analyst. Updates are limited to formatting examples, routing labels, and validation notes. Medication-specific clinical guidance is maintained outside this repository in approved clinical policy systems.
