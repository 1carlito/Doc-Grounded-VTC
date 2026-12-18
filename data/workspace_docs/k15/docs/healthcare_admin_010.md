# Pharmacy Call Intake Reference

This workspace contains static reference material used by the pharmacy administration team for inbound pharmacy calls, refill verification, and medication profile reconciliation. The tables below are maintained as operational lookup aids for call documentation, inventory matching, and claim-support notes. They are not prescribing instructions and do not replace the pharmacy management system of record.

## Repository Layout

```text
pharmacy-call-intake/
├── README.md
├── intake/
│   ├── call-disposition-codes.md
│   ├── refill-verification-checklist.md
│   ├── patient-identity-fields.md
│   └── pharmacy-transfer-notes.md
├── references/
│   ├── package-quantity-reference.md
│   ├── ndc-crosswalk.md
│   ├── dose-strength-reference.md
│   └── quantity-entry-guide.md
├── templates/
│   ├── inbound-call-summary.md
│   ├── prescriber-callback-note.md
│   └── insurance-rejection-note.md
└── audit/
    ├── monthly-sample-log.md
    └── exception-review-register.md
```

## Intake Scope

The intake desk records information supplied by patients, caregivers, prescribers, pharmacies, and benefit administrators. Common call categories include refill status, transfer requests, prior authorization routing, medication synchronization, stock checks, and clarification of package size or dose strength. Staff documentation uses the same wording and numeric formatting shown in the reference tables when a caller provides matching information.

## Package Quantity Reference

The following package quantity phrases are used in call notes when documenting common outpatient medication supply amounts. Entries are grouped as display strings because the pharmacy system may store the same value in separate numeric and unit fields.

| Display quantity | Typical note context | Inventory handling note |
|---|---|---|
| 7 tablets | starter pack or short bridge supply | verify partial-fill reason |
| 10 tablets | acute therapy or trial supply | confirm days supply separately |
| 14 tablets | two-week bridge supply | check refill-too-soon messaging |
| 15 tablets | split package or half-month supply | confirm package integrity |
| 20 tablets | limited stock fill | document remaining balance if applicable |
| 21 tablets | taper pack or three-week course | verify directions field |
| 28 tablets | four-week adherence pack | align with cycle-fill calendar |
| 30 tablets | standard monthly tablet supply | match package count to claim quantity |
| 45 tablets | one-and-a-half month supply | confirm prescriber quantity |
| 60 tablets | two-month tablet supply | review plan quantity limits |
| 84 tablets | twelve-week cycle supply | confirm synchronization date |
| 90 tablets | standard maintenance supply | verify mail-order eligibility |
| 100 tablets | stock bottle quantity | confirm dispensing unit |
| 120 tablets | high-frequency maintenance supply | review refill interval |
| 180 tablets | extended maintenance supply | confirm plan allowance |
| 270 tablets | quarterly high-dose supply | review utilization notes |

## NDC Crosswalk for Call Documentation

The crosswalk below lists product-code strings commonly referenced during pharmacy calls. The code is recorded exactly as displayed when the caller provides a matching package identifier. Product descriptions are abbreviated for administrative lookup only.

| Product code | Administrative description | Package note |
|---|---|---|
| NDC-50458-120-01 | maintenance tablet reference | bottle package |
| NDC-50458-121-01 | maintenance tablet reference | bottle package |
| NDC-50458-122-30 | maintenance tablet reference | thirty-count package |
| NDC-50458-123-90 | maintenance tablet reference | ninety-count package |
| NDC-50458-240-10 | low-strength tablet reference | unit package |
| NDC-50458-241-30 | low-strength tablet reference | thirty-count package |
| NDC-50458-242-90 | low-strength tablet reference | ninety-count package |
| NDC-50458-360-30 | mid-strength tablet reference | thirty-count package |
| NDC-50458-361-90 | mid-strength tablet reference | ninety-count package |
| NDC-50458-480-30 | alternate tablet reference | thirty-count package |
| NDC-50458-481-90 | alternate tablet reference | ninety-count package |
| NDC-50458-580-10 | listed tablet reference | ten-count package |
| NDC-50458-580-30 | listed tablet reference | thirty-count package |
| NDC-50458-580-90 | listed tablet reference | ninety-count package |
| NDC-50458-581-30 | listed tablet reference | thirty-count package |
| NDC-50458-582-30 | listed tablet reference | thirty-count package |

## Dose Strength Reference

Dose strength strings are captured as stated on the prescription label, pharmacy profile, or caller-provided package information. The intake note should preserve the spacing between the number and unit shown in this table when the value is selected from the reference list.

| Dose strength | Common administrative use | Verification field |
|---|---|---|
| 1 mg | low-dose tablet strength | strength field |
| 2 mg | low-dose tablet strength | strength field |
| 2.5 mg | low-dose tablet strength | strength field |
| 5 mg | standard tablet strength | strength field |
| 7.5 mg | intermediate tablet strength | strength field |
| 10 mg | standard tablet strength | strength field |
| 12.5 mg | intermediate tablet strength | strength field |
| 15 mg | standard tablet strength | strength field |
| 20 mg | standard tablet strength | strength field |
| 25 mg | standard tablet strength | strength field |
| 30 mg | standard tablet strength | strength field |
| 40 mg | higher tablet strength | strength field |
| 50 mg | higher tablet strength | strength field |
| 75 mg | higher tablet strength | strength field |
| 100 mg | higher tablet strength | strength field |
| 150 mg | higher tablet strength | strength field |

## Quantity Entry Guide

The quantity field in the pharmacy call form accepts plain numeric values when the unit is stored elsewhere or implied by the selected product. The following values appear in historical call notes and claim-support documentation.

| Quantity value | Typical administrative meaning | Entry note |
|---:|---|---|
| 1 | single package or one device | confirm unit type |
| 2 | two packages or two devices | confirm package count |
| 3 | three packages or three devices | confirm package count |
| 5 | small quantity fill | verify days supply |
| 7 | one-week quantity | verify directions |
| 10 | ten-unit quantity | confirm package size |
| 14 | two-week quantity | verify refill timing |
| 15 | half-month quantity | confirm prescriber order |
| 20 | limited stock quantity | document balance if needed |
| 21 | three-week quantity | verify course length |
| 28 | four-week quantity | align cycle fill |
| 30 | monthly quantity | common claim quantity |
| 45 | extended partial quantity | confirm directions |
| 60 | two-month quantity | review plan limit |
| 90 | maintenance quantity | verify eligibility |
| 120 | high-frequency quantity | review utilization |

## Call Note Field Order

Standard inbound pharmacy call notes use the following field order for consistency across audit samples:

1. Caller relationship and callback number
2. Patient identity verification status
3. Pharmacy name and location, if applicable
4. Medication name as stated by caller
5. Dose strength, package quantity, and product code when available
6. Refill number, prescription number, or claim reference when available
7. Insurance rejection, stock issue, transfer request, or other call reason
8. Resolution category and follow-up owner

## Documentation Controls

Reference tables are reviewed monthly by the pharmacy administration lead. Updates are logged in `audit/monthly-sample-log.md` with the reviewer initials, date, and reason for change. Product-code additions require confirmation against the dispensing system export before inclusion in `references/ndc-crosswalk.md`. Quantity and dose-strength entries may be added when they appear in at least two audited call notes or in an approved training scenario.

## Data Handling Notes

This repository must not contain patient names, dates of birth, prescription numbers, phone numbers, addresses, or free-text clinical histories. Examples are limited to administrative lookup values and generic workflow descriptions. Any operational note copied from a live call record must be de-identified before being used for training, quality review, or documentation maintenance.
