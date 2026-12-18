# Pharmacy Call Intake Reference

This workspace contains static reference material used by the pharmacy administration team for inbound refill, clarification, and benefit-verification calls. The tables below are maintained as operational lookup aids for call documentation, inventory reconciliation, and prescription message normalization. Values are copied into the pharmacy management system exactly as listed when they match the source record.

## Scope

The reference applies to routine outpatient pharmacy calls involving maintenance medications, refill quantities, package identifiers, and dose-strength confirmation. It is not a prescribing guide and does not replace pharmacist review, formulary policy, or state-specific dispensing rules.

## Supply Amount Normalization

Supply amounts are recorded as written on the prescription image, e-prescribing message, or pharmacy profile. Capsule counts are normalized with a numeric value followed by the unit label. The following capsule-count phrases are accepted in call notes and inventory comments.

| Display value | Unit category | Typical use |
|---|---:|---|
| 14 capsules | capsules | short bridge fill |
| 21 capsules | capsules | titration pack remainder |
| 28 capsules | capsules | four-week starter supply |
| 30 capsules | capsules | standard monthly fill |
| 42 capsules | capsules | six-week transition supply |
| 45 capsules | capsules | partial maintenance fill |
| 56 capsules | capsules | eight-week adherence pack |
| 60 capsules | capsules | two-month maintenance fill |
| 84 capsules | capsules | twelve-week cycle fill |
| 90 capsules | capsules | ninety-day maintenance fill |
| 100 capsules | capsules | stock bottle reconciliation |
| 120 capsules | capsules | extended maintenance fill |
| 180 capsules | capsules | long-cycle mail order fill |
| 270 capsules | capsules | high-volume chronic therapy fill |
| 360 capsules | capsules | annualized synchronization estimate |
| 540 capsules | capsules | bulk institutional reconciliation |

Notes for capsule supply entries:

- Do not convert capsules to tablets or packages in the call log.
- If the caller provides both days supply and capsule count, both may be retained in the free-text note.
- Inventory variance comments use the same display value as the dispensing record.

## Drug Product Code Crosswalk

National Drug Code values are stored with the `NDC-` prefix and hyphenated labeler-product-package segments. The crosswalk below is used for administrative matching during pharmacy calls, prior authorization intake, and claim follow-up. Product descriptions are abbreviated for internal routing only.

| Product code | Internal description | Routing bucket |
|---|---|---|
| NDC-0002-1433-80 | maintenance capsule product | refill desk |
| NDC-0006-0227-31 | chronic therapy tablet product | refill desk |
| NDC-0013-8303-01 | specialty oral product | specialty queue |
| NDC-0023-3921-30 | branded capsule product | benefit review |
| NDC-0031-8725-10 | oral solid product | claim review |
| NDC-0045-1525-60 | maintenance oral product | refill desk |
| NDC-0054-4728-25 | generic capsule product | inventory review |
| NDC-0069-2587-10 | branded tablet product | benefit review |
| NDC-0078-0418-05 | oral capsule product | refill desk |
| NDC-0085-1733-01 | specialty tablet product | specialty queue |
| NDC-0093-7424-56 | generic oral product | claim review |
| NDC-0115-1742-08 | maintenance tablet product | refill desk |
| NDC-0121-0772-16 | oral solid product | inventory review |
| NDC-0135-0604-01 | branded oral product | benefit review |
| NDC-0143-9850-90 | generic capsule product | refill desk |
| NDC-0168-0357-15 | chronic therapy product | claim review |

Administrative handling:

- Product code matching is exact; no segment padding is inferred from partial values.
- If a caller provides a code without the `NDC-` prefix, the intake note may include the raw value and the normalized value when verified.
- Package-level substitutions require pharmacist or inventory lead review before claim resubmission.

## Dose Strength Reference

Dose strengths are captured as numeric strength followed by the unit abbreviation. The values below are common oral solid strengths encountered in refill and clarification calls. They are not therapeutic recommendations.

| Strength | Unit | Documentation context |
|---|---|---|
| 0.5 mg | mg | low-dose titration |
| 1 mg | mg | starter strength |
| 2 mg | mg | low maintenance strength |
| 2.5 mg | mg | split-tier strength |
| 3 mg | mg | intermediate strength |
| 4 mg | mg | alternate maintenance strength |
| 5 mg | mg | standard low strength |
| 7.5 mg | mg | intermediate tablet strength |
| 10 mg | mg | standard maintenance strength |
| 12.5 mg | mg | combination-tier strength |
| 15 mg | mg | higher maintenance strength |
| 20 mg | mg | high maintenance strength |
| 25 mg | mg | common tablet strength |
| 30 mg | mg | extended maintenance strength |
| 40 mg | mg | high-dose strength |
| 50 mg | mg | upper tablet strength |

Dose documentation conventions:

- Preserve decimal points when present on the source record.
- Do not expand `mg` to a full word in structured fields.
- If the caller states a dose that conflicts with the active prescription, the discrepancy is logged for pharmacist review.

## Quantity Field Values

The quantity field is a plain numeric field in the dispensing system. It may represent tablets, capsules, milliliters, packages, or other units depending on the prescription item. The following values are common in call notes and claim records.

| Quantity | Common administrative context | Review note |
|---:|---|---|
| 7 | emergency supply | short-fill review |
| 10 | starter quantity | verify days supply |
| 14 | two-week supply | bridge fill |
| 15 | half-month supply | synchronization |
| 21 | titration quantity | schedule review |
| 28 | four-week pack | adherence packaging |
| 30 | monthly quantity | routine refill |
| 45 | partial quantity | plan limit review |
| 60 | two-month quantity | maintenance refill |
| 84 | twelve-week quantity | synchronization |
| 90 | ninety-day quantity | maintenance refill |
| 100 | stock quantity | inventory reconciliation |
| 120 | extended quantity | plan limit review |
| 180 | long-cycle quantity | mail order |
| 270 | bulk quantity | institutional account |
| 360 | annualized quantity | audit estimate |

Quantity handling rules:

- The quantity field remains numeric even when the call note includes a unit phrase elsewhere.
- Quantity changes caused by insurance limits are documented separately from prescriber-directed changes.
- Partial fills retain the dispensed quantity and the remaining quantity in separate fields when supported by the pharmacy system.

## Call Note Template

The following static template is used for administrative call documentation. Bracketed labels are placeholders in the pharmacy management system and are not copied into external messages.

```text
CALL TYPE: pharmacy refill / clarification / claim follow-up
PATIENT VERIFIED: yes / no
PRESCRIPTION STATUS: active / expired / transferred / discontinued
PRODUCT CODE: [normalized NDC value]
STRENGTH: [dose strength]
QUANTITY: [numeric quantity]
SUPPLY AMOUNT: [count and unit]
DAYS SUPPLY: [numeric days]
INSURANCE RESPONSE: paid / rejected / prior authorization / refill too soon
PHARMACIST REVIEW: required / not required
FOLLOW-UP OWNER: intake / billing / pharmacist / inventory
```

## Repository Layout

```text
pharmacy-call-intake/
├── README.md
├── references/
│   ├── supply-amounts.md
│   ├── ndc-crosswalk.md
│   ├── dose-strengths.md
│   └── quantity-values.md
├── templates/
│   ├── call-note-template.txt
│   ├── claim-follow-up-template.txt
│   └── pharmacist-review-template.txt
└── exports/
    ├── daily-call-summary.csv
    ├── refill-queue-snapshot.csv
    └── inventory-variance-log.csv
```

## Data Stewardship

Reference updates are reviewed by pharmacy operations, billing operations, and the pharmacist-in-charge when the change affects dispensing documentation. Historical call notes are not rewritten when a reference table changes. Audit exports retain the value that was present at the time of documentation.

## Validation Checklist

- Product codes use the full prefixed and hyphenated format.
- Dose strengths retain the numeric value and unit abbreviation.
- Supply amounts include both count and unit when the source record provides both.
- Plain quantity values remain numeric in structured fields.
- Ambiguous caller-provided values are routed to pharmacist review rather than normalized by assumption.
