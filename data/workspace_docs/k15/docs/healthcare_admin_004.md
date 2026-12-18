# Pharmacy Administration Reference Binder

This workspace contains static reference material used by the outpatient pharmacy administration team for call documentation, formulary lookup, inventory reconciliation, and prescription intake quality review. The content is maintained as a local binder export from the pharmacy operations repository and is not a live prescribing system. Values in this document are examples of catalog formatting, package-size notation, and dose-entry normalization used by administrative staff when transcribing pharmacy calls into the queue.

## Repository Layout

```text
pharmacy-admin/
├── README.md
├── catalog/
│   ├── ndc-crosswalk.md
│   ├── package-sizes.md
│   ├── dose-normalization.md
│   └── formulary-notes.md
├── intake/
│   ├── call-routing.md
│   ├── refill-queue-fields.md
│   └── prior-auth-summary.md
├── reports/
│   ├── daily-dispense-audit.md
│   ├── inventory-variance.md
│   └── rejected-claims.md
└── templates/
    ├── pharmacy-call-note.md
    ├── prescriber-callback.md
    └── patient-message.md
```

## Administrative Intake Fields

The pharmacy call note template uses structured fields so that staff can capture the same information regardless of whether the call concerns a refill, a new prescription, a clarification, or a stock inquiry.

| Field | Description | Example format |
|---|---|---|
| caller_type | Patient, caregiver, prescriber office, insurer, or internal clinic | prescriber office |
| patient_identifier | Local medical record number or verified demographic reference | MRN plus date of birth |
| medication_name | Drug name as stated or selected from formulary search | generic or brand |
| product_code | NDC or internal catalog code when available | NDC-####-####-## |
| requested_quantity | Quantity or package amount stated during the call | numeric plus unit |
| dose_text | Dose strength or dose instruction fragment | numeric plus unit |
| route | Oral, topical, ophthalmic, injectable, inhaled, or other | oral |
| urgency | Routine, same-day, clinical review, or emergency escalation | routine |
| callback_required | Whether a return call is expected | yes/no |

## Package Size Reference

Package-size entries are normalized exactly as shown in the inventory and dispensing screens. The same unit may appear with different numeric values depending on manufacturer packaging, compounding container, or clinic stock configuration.

| Package amount | Common administrative context | Notes |
|---:|---|---|
| 2 mL | injectable sample vial | small-volume clinic stock |
| 5 mL | ophthalmic bottle | common eye-drop package |
| 10 mL | oral solution bottle | pediatric liquid reference |
| 15 mL | topical or ophthalmic container | half-ounce equivalent category |
| 20 mL | compounded suspension container | limited-use preparation |
| 25 mL | specialty oral liquid | uncommon package size |
| 30 mL | oral liquid or topical bottle | standard small bottle entry |
| 45 mL | compounded liquid bottle | intermediate fill size |
| 50 mL | bulk oral solution | inventory count unit |
| 60 mL | oral suspension bottle | common refill quantity |
| 75 mL | pediatric suspension bottle | manufacturer-specific package |
| 90 mL | oral liquid bottle | monthly therapy estimate |
| 100 mL | stock bottle | metric package reference |
| 120 mL | oral suspension bottle | common four-ounce category |
| 150 mL | larger oral liquid bottle | extended supply reference |
| 240 mL | bulk suspension bottle | high-volume package |

Package amounts are not interpreted as directions for use. They are stored separately from dose strength and sig instructions in the administrative queue.

## NDC Crosswalk Extract

The following product-code crosswalk is used for administrative lookup and claim-note consistency. Codes are retained in the same hyphenated format used by the dispensing platform export.

| Product code | Catalog description | Status |
|---|---|---|
| NDC-0002-1433-01 | formulary oral tablet reference | active |
| NDC-0002-2145-01 | formulary capsule reference | active |
| NDC-0002-3188-01 | oral solution reference | active |
| NDC-0002-4210-01 | topical cream reference | active |
| NDC-0002-5367-01 | ophthalmic solution reference | active |
| NDC-0002-6422-01 | inhalation product reference | active |
| NDC-0002-7350-01 | injectable vial reference | restricted |
| NDC-0002-8215-01 | oral tablet reference | active |
| NDC-0002-9044-01 | suspension reference | active |
| NDC-0003-1180-01 | extended-release tablet reference | active |
| NDC-0003-2265-01 | delayed-release capsule reference | active |
| NDC-0003-3377-01 | topical ointment reference | active |
| NDC-0003-4489-01 | nasal spray reference | active |
| NDC-0003-5591-01 | transdermal patch reference | active |
| NDC-0003-6602-01 | oral concentrate reference | inactive |
| NDC-0003-7714-01 | unit-dose package reference | active |

Administrative staff use the product-code field only when the code is visible in the pharmacy system, payer rejection, e-prescribing message, or inventory report. If a caller provides only a medication name, the code field remains blank until verified against the dispensing record.

## Dose Strength Normalization

Dose entries are stored as text because pharmacy calls often include partial information. The normalization table below supports consistent transcription of common strengths while preserving the original clinical meaning for pharmacist review.

| Dose strength | Display category | Intake note |
|---:|---|---|
| 0.25 mg | very low strength | often appears in titration schedules |
| 0.5 mg | low strength | common fractional tablet strength |
| 1 mg | low strength | whole-number milligram entry |
| 2 mg | low strength | common tablet strength |
| 2.5 mg | fractional strength | common cardiovascular dose |
| 5 mg | standard strength | frequent oral tablet strength |
| 7.5 mg | intermediate strength | may require careful selection |
| 10 mg | standard strength | common oral tablet strength |
| 12.5 mg | fractional strength | common half-strength entry |
| 15 mg | standard strength | common oral tablet strength |
| 20 mg | standard strength | common oral tablet strength |
| 25 mg | standard strength | common capsule or tablet strength |
| 37.5 mg | fractional strength | extended-release or combination context |
| 50 mg | standard strength | common tablet strength |
| 75 mg | standard strength | common capsule or tablet strength |
| 100 mg | high strength | common maintenance strength |

Dose strength is distinct from quantity dispensed, days supply, package amount, and refill count. When a call includes both a package amount and a dose strength, each value is entered in its own field.

## Call Queue Categories

| Queue | Use case | Owner |
|---|---|---|
| refill-standard | routine refill request with no clinical issue | pharmacy intake |
| refill-urgent | same-day refill request | lead technician |
| prescriber-clarification | missing or conflicting prescription detail | pharmacist |
| insurance-rejection | payer rejection or prior authorization question | billing specialist |
| inventory-check | stock availability or backorder question | inventory coordinator |
| transfer-request | inbound or outbound pharmacy transfer | pharmacy intake |
| adverse-event-routing | safety concern requiring clinical escalation | pharmacist |
| demographic-update | address, phone, or insurance update | registration liaison |

## Data Entry Conventions

- Product codes are entered exactly as displayed in the source system, including hyphens.
- Package amounts use a number followed by a space and unit abbreviation.
- Dose strengths use a number followed by a space and unit abbreviation.
- Administrative notes do not replace pharmacist verification.
- Caller statements are summarized in neutral language without adding clinical interpretation.
- If multiple strengths are mentioned, each strength is captured in the note body and the active prescription record is used for final verification.
- If multiple package amounts are mentioned, the requested quantity field reflects the value tied to the current fill request.

## Example Call Note Template

```text
CALL TYPE:
CALLER TYPE:
PATIENT VERIFIED:
MEDICATION NAME:
PRODUCT CODE:
REQUESTED QUANTITY:
DOSE TEXT:
ROUTE:
PHARMACY LOCATION:
INSURANCE ISSUE:
CALLBACK REQUIRED:
SUMMARY:
NEXT QUEUE:
```

## Quality Review Checklist

The quality review process compares the call note against the dispensing platform, e-prescribing message, and inventory screen. Reviewers confirm that the product code, package amount, and dose strength are not transposed. Common errors include placing a package amount in the dose field, omitting a decimal in a fractional strength, or selecting a neighboring NDC from the crosswalk.

## Retention and Audit Notes

Administrative call notes are retained according to the clinic record-retention schedule. This binder is a reference artifact only and does not contain patient-specific protected health information. Updates to package-size tables, product-code crosswalks, and dose-normalization examples are reviewed by pharmacy operations before publication to the shared workspace.
