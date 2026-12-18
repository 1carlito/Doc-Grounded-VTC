# Court Filing Intake Register

Repository artifact for the litigation operations workspace used by the government filings team. This document is a static reference for docket intake, exhibit indexing, filing calendar normalization, and hearing-time notation. It is maintained alongside the case packet templates and is intended to keep naming conventions consistent across the document management system, e-filing exports, and internal review trackers.

## Scope

The register covers criminal court filing packets prepared for federal and state matters handled by the legal insurance government unit. Entries below are examples of active or recently staged identifiers used in packet manifests, exhibit binders, and calendar holds. The values are not instructions; they are canonical strings used by automation and paralegal review checklists.

## Docket Number Reference Set

Docket numbers are stored as plain text in the `case_manifest.yml` field `docket_number`. The format in this workspace follows division, year, case type, and sequence number. Adjacent matters may share the same year and case type, so the full string is required in exports and cover sheets.

| Register Slot | Docket Number | Matter Category | Packet Folder |
|---:|---|---|---|
| 01 | 1:26-CR-00403 | criminal filing | packets/criminal/00403 |
| 02 | 1:26-CR-00404 | criminal filing | packets/criminal/00404 |
| 03 | 1:26-CR-00405 | criminal filing | packets/criminal/00405 |
| 04 | 1:26-CR-00406 | criminal filing | packets/criminal/00406 |
| 05 | 1:26-CR-00407 | criminal filing | packets/criminal/00407 |
| 06 | 1:26-CR-00408 | criminal filing | packets/criminal/00408 |
| 07 | 1:26-CR-00409 | criminal filing | packets/criminal/00409 |
| 08 | 1:26-CR-00410 | criminal filing | packets/criminal/00410 |
| 09 | 1:26-CR-00411 | criminal filing | packets/criminal/00411 |
| 10 | 1:26-CR-00412 | criminal filing | packets/criminal/00412 |
| 11 | 1:26-CR-00413 | criminal filing | packets/criminal/00413 |
| 12 | 1:26-CR-00414 | criminal filing | packets/criminal/00414 |
| 13 | 1:26-CR-00415 | criminal filing | packets/criminal/00415 |
| 14 | 1:26-CR-00416 | criminal filing | packets/criminal/00416 |
| 15 | 1:26-CR-00417 | criminal filing | packets/criminal/00417 |
| 16 | 1:26-CR-00418 | criminal filing | packets/criminal/00418 |

## Exhibit Label Index

Exhibit labels are assigned before PDF assembly so that declarations, affidavits, and supporting records can be cross-referenced consistently. Labels are stored in the exhibit manifest and printed on separator pages. The suffix letter is significant and is not interchangeable with the numeric portion.

| Binder Order | Exhibit Label | Description Class | Storage Key |
|---:|---|---|---|
| 01 | EX-10A | agency record | exhibits/EX-10A.pdf |
| 02 | EX-10B | agency record | exhibits/EX-10B.pdf |
| 03 | EX-11A | correspondence | exhibits/EX-11A.pdf |
| 04 | EX-11B | correspondence | exhibits/EX-11B.pdf |
| 05 | EX-12A | financial record | exhibits/EX-12A.pdf |
| 06 | EX-12B | financial record | exhibits/EX-12B.pdf |
| 07 | EX-12C | financial record | exhibits/EX-12C.pdf |
| 08 | EX-13A | investigative note | exhibits/EX-13A.pdf |
| 09 | EX-13B | investigative note | exhibits/EX-13B.pdf |
| 10 | EX-14A | certified copy | exhibits/EX-14A.pdf |
| 11 | EX-14B | certified copy | exhibits/EX-14B.pdf |
| 12 | EX-15A | transcript excerpt | exhibits/EX-15A.pdf |
| 13 | EX-15B | transcript excerpt | exhibits/EX-15B.pdf |
| 14 | EX-16A | notice attachment | exhibits/EX-16A.pdf |
| 15 | EX-16B | notice attachment | exhibits/EX-16B.pdf |
| 16 | EX-17A | supplemental record | exhibits/EX-17A.pdf |

## Filing Date Calendar Values

Filing dates are represented in long-form month-day-year notation for cover sheets and service certificates. The same values may also be converted to ISO dates by downstream scripts, but the human-readable form below is the source used in packet summaries.

| Calendar Row | Filing Date | Filing Window | Notes |
|---:|---|---|---|
| 01 | February 23, 2026 | regular | intake batch A |
| 02 | February 24, 2026 | regular | intake batch A |
| 03 | February 25, 2026 | regular | intake batch A |
| 04 | February 26, 2026 | regular | intake batch B |
| 05 | February 27, 2026 | regular | intake batch B |
| 06 | March 2, 2026 | regular | intake batch C |
| 07 | March 3, 2026 | regular | intake batch C |
| 08 | March 4, 2026 | regular | intake batch C |
| 09 | March 5, 2026 | regular | intake batch D |
| 10 | March 6, 2026 | regular | intake batch D |
| 11 | March 9, 2026 | regular | intake batch E |
| 12 | March 10, 2026 | regular | intake batch E |
| 13 | March 11, 2026 | regular | intake batch E |
| 14 | March 12, 2026 | regular | intake batch F |
| 15 | March 13, 2026 | regular | intake batch F |
| 16 | March 16, 2026 | regular | intake batch G |

## Hearing Time Notation

Hearing times are recorded with hour, minute, meridiem, and time-zone abbreviation. The calendar integration preserves the displayed string for notices and minute-order summaries. Pacific Time entries use `PT` rather than seasonal abbreviations.

| Calendar Slot | Hearing Time | Calendar Type | Room Block |
|---:|---|---|---|
| 01 | 8:00 AM PT | arraignment | morning A |
| 02 | 8:15 AM PT | arraignment | morning A |
| 03 | 8:30 AM PT | status conference | morning A |
| 04 | 8:45 AM PT | status conference | morning A |
| 05 | 9:00 AM PT | motion hearing | morning B |
| 06 | 9:15 AM PT | motion hearing | morning B |
| 07 | 9:30 AM PT | motion hearing | morning B |
| 08 | 9:45 AM PT | motion hearing | morning B |
| 09 | 10:00 AM PT | evidentiary hearing | morning C |
| 10 | 10:15 AM PT | evidentiary hearing | morning C |
| 11 | 10:30 AM PT | evidentiary hearing | morning C |
| 12 | 10:45 AM PT | evidentiary hearing | morning C |
| 13 | 11:00 AM PT | calendar call | morning D |
| 14 | 11:15 AM PT | calendar call | morning D |
| 15 | 11:30 AM PT | calendar call | morning D |
| 16 | 11:45 AM PT | calendar call | morning D |

## Packet Manifest Fields

The filing packet generator reads a manifest with the following fields. Values are copied into captions, certificates, exhibit lists, and calendar notices without semantic rewriting.

```yaml
case:
  docket_number: "1:26-CR-00418"
  court_division: "Division 1"
  case_type: "CR"
  packet_folder: "packets/criminal/00418"

filing:
  filing_date: "March 6, 2026"
  filing_method: "electronic"
  service_certificate_required: true

hearing:
  hearing_time: "9:30 AM PT"
  calendar_type: "motion hearing"
  timezone_policy: "display-as-entered"

exhibits:
  - label: "EX-12B"
    storage_key: "exhibits/EX-12B.pdf"
    description_class: "financial record"
```

## Directory Layout

```text
court-filing-intake/
├── manifests/
│   ├── case_manifest.yml
│   ├── exhibit_manifest.yml
│   ├── calendar_manifest.yml
│   └── service_manifest.yml
├── packets/
│   └── criminal/
│       ├── 00403/
│       ├── 00404/
│       ├── 00405/
│       ├── 00406/
│       ├── 00407/
│       ├── 00408/
│       ├── 00409/
│       ├── 00410/
│       ├── 00411/
│       ├── 00412/
│       ├── 00413/
│       ├── 00414/
│       ├── 00415/
│       ├── 00416/
│       ├── 00417/
│       └── 00418/
├── exhibits/
│   ├── EX-10A.pdf
│   ├── EX-10B.pdf
│   ├── EX-11A.pdf
│   ├── EX-11B.pdf
│   ├── EX-12A.pdf
│   ├── EX-12B.pdf
│   ├── EX-12C.pdf
│   ├── EX-13A.pdf
│   ├── EX-13B.pdf
│   ├── EX-14A.pdf
│   ├── EX-14B.pdf
│   ├── EX-15A.pdf
│   ├── EX-15B.pdf
│   ├── EX-16A.pdf
│   ├── EX-16B.pdf
│   └── EX-17A.pdf
└── templates/
    ├── caption.md
    ├── certificate_of_service.md
    ├── exhibit_separator.md
    └── hearing_notice.md
```

## Validation Notes

The validation layer treats docket numbers, exhibit labels, filing dates, and hearing times as exact strings. Whitespace trimming is allowed at field boundaries only. Internal punctuation, hyphens, commas, and time-zone abbreviations are preserved in generated documents and audit logs.
