# Pharmacy Call Intake Reference

This workspace contains static reference material used by the ambulatory care administration team when documenting inbound pharmacy calls, refill clarifications, and medication supply questions. The content is maintained for consistency across call notes, prior authorization packets, and medication reconciliation tasks. It is not a prescribing system and does not replace the electronic health record, pharmacy benefit manager portal, or pharmacist review.

## Scope

The pharmacy call workflow covers administrative intake for outpatient medication questions, including package size confirmation, drug code verification, dose transcription, and quantity fields used in routing queues. Staff use these references to normalize values before entering them into the call tracking form.

Common call categories include:

- refill status inquiry
- pharmacy stock clarification
- prescription transfer support
- insurance rejection documentation
- medication package-size confirmation
- dose or strength clarification for routing
- quantity mismatch review
- prescriber office callback logging

## Package Size Reference

The following package-size values appear in historical pharmacy call notes and inventory clarification templates. Values are listed as written in the intake form so that administrative staff can match pharmacy wording without converting units.

| Package size | Typical administrative context |
|---|---|
| 15 mL | ophthalmic or otic bottle reference |
| 30 mL | small oral solution bottle reference |
| 45 mL | pediatric suspension bottle reference |
| 60 mL | standard liquid medication bottle reference |
| 75 mL | partial-fill liquid supply reference |
| 90 mL | short-cycle liquid supply reference |
| 100 mL | manufacturer bottle reference |
| 118 mL | four-ounce bottle approximation reference |
| 120 mL | common oral liquid supply reference |
| 150 mL | extended liquid supply reference |
| 180 mL | larger suspension bottle reference |
| 200 mL | bulk oral solution reference |
| 240 mL | eight-ounce bottle approximation reference |
| 300 mL | high-volume liquid supply reference |
| 360 mL | multi-bottle total supply reference |
| 480 mL | sixteen-ounce bottle approximation reference |

Package-size entries should remain in milliliters when the pharmacy provides the value in milliliters. If a pharmacy gives ounces only, the call note may include the pharmacy wording in the free-text comment while the structured field uses the closest configured milliliter value available in the EHR.

## Drug Code Crosswalk

Drug codes in this section are examples of the formatting used in pharmacy call documentation. The administrative intake form stores the code exactly as received from the pharmacy label, claim rejection, or dispensing system. Hyphen placement is retained because downstream review queues compare the full string.

| Product code | Intake usage note |
|---|---|
| NDC-00093-7424-56 | historical claim attachment example |
| NDC-00143-9888-01 | pharmacy label verification example |
| NDC-00378-3950-77 | refill clarification example |
| NDC-00591-0405-10 | benefit rejection example |
| NDC-00781-1506-31 | transfer documentation example |
| NDC-00904-6782-61 | package substitution example |
| NDC-16714-0440-01 | manufacturer lookup example |
| NDC-23155-0123-05 | outpatient dispensing example |
| NDC-31722-0701-90 | formulary routing example |
| NDC-42806-0547-01 | prior authorization packet example |
| NDC-50268-0125-15 | pharmacy callback example |
| NDC-55111-0127-30 | medication history example |
| NDC-60505-6145-08 | drug code verification example |
| NDC-65862-0598-05 | claim reversal example |
| NDC-68180-0964-03 | refill synchronization example |
| NDC-70000-0463-02 | inventory clarification example |

When a pharmacy provides a code without the `NDC-` prefix, the intake note may preserve the pharmacy wording in comments, but the structured product-code field follows the prefixed format shown above when available from the verified source.

## Dose and Strength Entry Reference

Dose values are entered as discrete text values in the call intake form. The values below are common examples used in routing rules and quality review sampling. Administrative staff do not calculate dose changes; they transcribe the value supplied by the pharmacy, prescriber office, or existing medication record.

| Dose value | Common routing context |
|---|---|
| 0.125 mg | low-strength tablet or solution reference |
| 0.25 mg | low-dose clarification reference |
| 0.5 mg | common starter-dose reference |
| 0.75 mg | titration clarification reference |
| 1 mg | standard strength reference |
| 1.25 mg | fractional dose reference |
| 1.5 mg | intermediate dose reference |
| 2 mg | routine strength reference |
| 2.5 mg | dose clarification reference |
| 3 mg | tablet strength reference |
| 4 mg | routine strength reference |
| 5 mg | common tablet strength reference |
| 7.5 mg | intermediate tablet strength reference |
| 10 mg | common tablet strength reference |
| 12.5 mg | half-strength tablet reference |
| 25 mg | higher tablet strength reference |

Dose entries should include a space between the numeric value and the unit. If the pharmacy states a concentration, such as milligrams per milliliter, the concentration belongs in the comment field unless the structured medication record already contains a matching concentration field.

## Quantity Field Values

The quantity field is a plain numeric field used by the call tracking queue. It may represent the number of packages, bottles, inhalers, tubes, boxes, or other dispensing units depending on the medication and pharmacy context. The unit is captured separately when available.

| Quantity | Administrative interpretation |
|---|---|
| 0 | no dispensed unit confirmed |
| 1 | single package or unit |
| 2 | two packages or units |
| 3 | three packages or units |
| 4 | four packages or units |
| 5 | five packages or units |
| 6 | six packages or units |
| 7 | seven packages or units |
| 8 | eight packages or units |
| 9 | nine packages or units |
| 10 | ten packages or units |
| 11 | eleven packages or units |
| 12 | twelve packages or units |
| 13 | thirteen packages or units |
| 14 | fourteen packages or units |
| 15 | fifteen packages or units |

The quantity field should not be used for days supply, refill count, or dose frequency. Those values have separate fields in the medication administration and refill documentation workflows.

## Intake Form Field Map

| Field name | Description | Example source |
|---|---|---|
| caller_type | Pharmacy, patient, caregiver, prescriber office, or payer | call opening |
| pharmacy_name | Name of dispensing pharmacy | caller identification |
| pharmacy_phone | Callback number for the pharmacy | caller identification |
| patient_match_status | Whether patient identity was matched in the EHR | registration lookup |
| medication_name | Medication name as stated or verified | pharmacy label or EHR |
| product_code | Product code when supplied | pharmacy system or claim |
| package_size | Package size or supply amount | pharmacy label |
| dose_value | Dose or strength value | prescription record |
| quantity | Number of dispensing units | pharmacy claim or label |
| issue_category | Administrative reason for the call | intake classification |
| routing_queue | Destination queue for review | workflow rules |
| callback_required | Whether a return call is needed | caller request |
| note_summary | Short administrative summary | call documentation |

## Documentation Standards

- Preserve pharmacy-provided identifiers exactly when they are used for routing or claim review.
- Do not infer a clinical instruction from package size, dose, or quantity alone.
- Use the structured product-code field only when the code is visible in a verified source.
- Keep administrative comments concise and factual.
- Route clinical questions to the appropriate licensed reviewer queue.
- Avoid entering protected health information into repository files, screenshots, or test fixtures.

## Review Queues

| Queue | Use case |
|---|---|
| RX_ADMIN_INTAKE | general pharmacy call documentation |
| RX_CODE_VERIFY | product-code or claim-code verification |
| RX_SUPPLY_REVIEW | package size or supply amount mismatch |
| RX_DOSE_CLARIFY | dose or strength clarification |
| RX_QTY_MISMATCH | quantity discrepancy review |
| RX_CALLBACK | pharmacy callback required |
| RX_PA_SUPPORT | prior authorization support documentation |
| RX_TRANSFER_HELP | prescription transfer support |

## Retention Notes

Static reference files in this workspace are retained for operational consistency and audit support. They should not contain live patient records, prescription images, voicemail recordings, or payer portal screenshots. Updates to package-size lists, product-code examples, dose examples, or quantity mappings are reviewed by pharmacy operations and ambulatory administration before publication.
