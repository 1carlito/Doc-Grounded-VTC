# Pharmacy Call Intake Reference

This workspace contains static reference material used by the administrative pharmacy call team for documenting refill inquiries, prescription status checks, and medication clarification calls. The files are maintained by the clinic operations group and are intended to keep call notes consistent across the patient services queue, pharmacy liaison desk, and benefits verification team.

## Scope

The pharmacy call workflow covers inbound and outbound calls related to active prescriptions, refill timing, drug identification, dose confirmation, and quantity reconciliation. Staff use the reference tables below when entering structured notes into the pharmacy administration module. The values listed here are examples from the training and validation environment and do not represent live dispensing instructions.

## Prescription Reference Samples

Prescription identifiers in the call intake module use the `RX-####-X` format. The final letter is assigned by the pharmacy routing service and may not match the prescriber location. When documenting a call, the prescription identifier is recorded exactly as displayed in the pharmacy profile.

| Prescription reference | Queue category | Status label | Notes field usage |
|---|---|---|---|
| RX-4382-A | refill review | pending verification | Used for refill timing examples |
| RX-4383-C | benefit check | active | Used for payer response examples |
| RX-4384-D | transfer request | archived | Used for historical lookup examples |
| RX-4385-A | refill review | active | Used for standard call note examples |
| RX-4386-F | clarification | pending prescriber | Used for dose clarification examples |
| RX-4387-B | benefit check | active | Used for copay inquiry examples |
| RX-4388-E | refill review | hold | Used for inventory delay examples |
| RX-4389-C | transfer request | active | Used for pharmacy transfer examples |
| RX-4390-B | clarification | active | Used for medication profile confirmation examples |
| RX-4391-D | refill review | pending verification | Used for refill authorization examples |
| RX-4392-A | benefit check | active | Used for eligibility examples |
| RX-4393-F | clarification | pending prescriber | Used for prescriber callback examples |
| RX-4394-C | refill review | active | Used for maintenance medication examples |
| RX-4395-E | transfer request | hold | Used for external pharmacy examples |
| RX-4396-B | benefit check | archived | Used for closed coverage examples |
| RX-4397-D | refill review | active | Used for recurring refill examples |

## Drug Code Crosswalk

Drug products are referenced by normalized product codes in the administrative interface. The call team does not infer medication identity from a partial code. Product codes are copied from the pharmacy profile, claim response, or prescriber message. The following crosswalk is used in training records and validation fixtures.

| Product code | Form category | Admin display group | Verification note |
|---|---|---|---|
| NDC-0006-0269-11 | tablet | maintenance | Profile code sample |
| NDC-0006-0270-22 | capsule | maintenance | Claim code sample |
| NDC-0006-0271-13 | tablet | acute | Prescriber message sample |
| NDC-0006-0272-24 | solution | acute | Pharmacy profile sample |
| NDC-0006-0273-15 | tablet | maintenance | Refill queue sample |
| NDC-0006-0274-26 | capsule | specialty | Benefits queue sample |
| NDC-0006-0275-17 | suspension | pediatric | Intake validation sample |
| NDC-0006-0276-28 | tablet | maintenance | Prior authorization sample |
| NDC-0006-0277-31 | tablet | maintenance | Medication confirmation sample |
| NDC-0006-0278-42 | solution | acute | Inventory note sample |
| NDC-0006-0279-53 | capsule | specialty | Transfer note sample |
| NDC-0006-0280-14 | tablet | maintenance | Renewal note sample |
| NDC-0006-0281-25 | suspension | pediatric | Dose review sample |
| NDC-0006-0282-36 | tablet | acute | Short-fill sample |
| NDC-0006-0283-47 | capsule | maintenance | Mail-order sample |
| NDC-0006-0284-58 | solution | specialty | Exception queue sample |

## Dose Entry Reference

Dose values are entered as a numeric value followed by a space and the unit abbreviation. The administrative module stores the dose as text because pharmacy profiles may include fractional strengths, titration schedules, or legacy values from external systems. The examples below are used for note normalization and screen-reader validation.

| Dose value | Unit family | Display context | Intake note category |
|---|---|---|---|
| 0.125 mg | mass | medication profile | Low-strength example |
| 0.25 mg | mass | medication profile | Fractional dose example |
| 0.375 mg | mass | medication profile | Titration example |
| 0.5 mg | mass | medication profile | Standard fractional example |
| 0.75 mg | mass | medication profile | Dose confirmation example |
| 1 mg | mass | medication profile | Whole-number example |
| 1.25 mg | mass | medication profile | Intermediate strength example |
| 1.5 mg | mass | medication profile | Clarification call example |
| 1.75 mg | mass | medication profile | Taper schedule example |
| 2 mg | mass | medication profile | Maintenance example |
| 2.5 mg | mass | medication profile | Split-tablet example |
| 3 mg | mass | medication profile | Renewal example |
| 3.5 mg | mass | medication profile | Specialty example |
| 4 mg | mass | medication profile | Prescriber response example |
| 4.5 mg | mass | medication profile | Escalation example |
| 5 mg | mass | medication profile | Maximum sample example |

## Quantity Reference

Quantity values in the call intake form are stored as plain numbers without unit labels. The unit is determined by the medication form and dispensing record. For example, a quantity may represent tablets, capsules, milliliters, packets, or devices depending on the product profile. The following values are used in validation fixtures for quantity entry and reconciliation notes.

| Quantity | Typical context | Reconciliation label | Display behavior |
|---:|---|---|---|
| 14 | short fill | partial supply | Numeric only |
| 15 | starter fill | initial supply | Numeric only |
| 16 | short fill | partial supply | Numeric only |
| 18 | bridge fill | temporary supply | Numeric only |
| 20 | acute fill | limited supply | Numeric only |
| 21 | weekly pack | cycle supply | Numeric only |
| 24 | specialty pack | package supply | Numeric only |
| 25 | sample pack | clinic supply | Numeric only |
| 27 | adjusted fill | corrected supply | Numeric only |
| 28 | cycle fill | standard supply | Numeric only |
| 30 | monthly fill | standard supply | Numeric only |
| 31 | calendar fill | adjusted supply | Numeric only |
| 45 | extended fill | maintenance supply | Numeric only |
| 56 | cycle fill | two-cycle supply | Numeric only |
| 60 | monthly fill | maintenance supply | Numeric only |
| 90 | mail order | extended supply | Numeric only |

## Call Note Field Map

The pharmacy administration module separates call documentation into structured fields and a free-text summary. Structured fields are preferred for values that affect routing, reporting, or follow-up ownership.

| Field name | Required | Source | Description |
|---|---:|---|---|
| patient_lookup_key | yes | registration system | Internal patient search key used before opening the pharmacy profile |
| prescription_reference | yes | pharmacy profile | Prescription identifier copied from the active medication record |
| product_code | conditional | pharmacy profile or claim | Drug product code when medication identity is part of the call |
| dose_text | conditional | pharmacy profile | Dose value as displayed in the medication profile |
| quantity_text | conditional | dispensing record | Quantity value from the fill record or refill request |
| caller_relationship | yes | call intake | Relationship of caller to patient |
| pharmacy_name | conditional | caller or profile | External pharmacy name for transfer or coordination calls |
| follow_up_owner | yes | routing rules | Team responsible for next action |
| call_summary | yes | staff note | Concise summary of the call outcome |

## Documentation Conventions

- Prescription references are not shortened in notes.
- Product codes retain all hyphens and leading zeroes.
- Dose values retain the space between the number and unit.
- Quantity values are entered without commas, units, or explanatory text in the quantity field.
- If a caller provides a value that conflicts with the pharmacy profile, the profile value is entered in the structured field and the caller-provided value is described in the summary.
- Administrative notes avoid clinical interpretation and route medication questions to the pharmacist or prescriber queue.

## Example Static Intake Record

The following record illustrates the shape of a completed administrative entry in the training environment. It is not a live patient record.

```yaml
call_type: pharmacy_status
caller_relationship: patient
prescription_reference: RX-4385-A
product_code: NDC-0006-0273-15
dose_text: 0.75 mg
quantity_text: 30
follow_up_owner: pharmacy_liaison
status_label: active
call_summary_template: refill status confirmed with no benefit escalation
```

## Routing Labels

| Routing label | Owner group | Use case |
|---|---|---|
| refill_review | pharmacy liaison | Refill timing, refill status, and routine renewal questions |
| benefit_check | benefits verification | Coverage, copay, rejection, and eligibility questions |
| clarification | pharmacist queue | Dose, product, direction, or safety clarification |
| transfer_request | pharmacy liaison | External pharmacy transfer coordination |
| prescriber_callback | clinical support | Prescriber office response or missing authorization |
| inventory_delay | pharmacy liaison | Stock delay or partial-fill coordination |

## Retention Notes

Training fixtures are reviewed quarterly by clinic operations. Identifiers, product codes, dose values, and quantities may be rotated when screen layouts change or when validation coverage requires additional examples. Historical fixture values remain in this document until the associated test cases are retired from the pharmacy call intake suite.
