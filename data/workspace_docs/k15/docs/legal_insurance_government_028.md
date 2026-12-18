# Caldera County Civil eFiling Reference Binder

Repository: `caldera-civil-filing-binder`  
Maintainer: Clerk Systems Integration Unit  
Scope: static reference material for civil court filing packets, insurance defense submissions, agency notices, and exhibit-index validation used by the Caldera County Superior Court eFiling desk.

This binder is a pre-submission workspace artifact. It records docket identifiers, exhibit labels, filing calendar dates, and hearing calendar times that appear in packet manifests and clerk-facing cover sheets. The values below are maintained as controlled reference lists for validation and reconciliation with the court portal export.

## Directory Layout

```text
caldera-civil-filing-binder/
├── README.md
├── manifests/
│   ├── civil-docket-register.md
│   ├── exhibit-label-ledger.md
│   ├── filing-calendar.md
│   └── hearing-calendar.md
├── templates/
│   ├── notice-of-filing.md
│   ├── certificate-of-service.md
│   ├── proposed-order.md
│   └── exhibit-index.md
└── exports/
    ├── clerk-upload-summary.csv
    ├── portal-validation-report.json
    └── service-list-snapshot.csv
```

## Civil Docket Register

The following docket numbers are accepted by the packet assembler for the current civil filing batch. Each entry follows the same county civil format and is used in captions, certificates of service, and portal metadata.

| Docket number | Matter type | Packet status | Notes |
|---|---|---:|---|
| CV-CAL-71A | declaratory relief | indexed | carrier coverage dispute |
| CV-CAL-72B | administrative appeal | indexed | agency record pending |
| CV-CAL-73C | contract enforcement | indexed | stipulated extension logged |
| CV-CAL-74A | insurance subrogation | indexed | service list verified |
| CV-CAL-75B | civil penalty review | indexed | sealed attachment flag absent |
| CV-CAL-76C | public records action | indexed | agency counsel copied |
| CV-CAL-77B | coverage determination | indexed | exhibit packet cross-referenced |
| CV-CAL-78A | tort claims review | indexed | notice date reconciled |
| CV-CAL-79C | indemnity allocation | indexed | proposed order included |
| CV-CAL-80A | regulatory enforcement | indexed | filing fee waiver not applicable |
| CV-CAL-81B | interpleader | indexed | stakeholder list complete |
| CV-CAL-82C | declaratory judgment | indexed | mediation statement excluded |
| CV-CAL-83A | civil forfeiture review | indexed | agency declaration attached |
| CV-CAL-84B | insurance reimbursement | indexed | redaction certificate present |
| CV-CAL-85C | statutory review | indexed | clerk note imported |
| CV-CAL-86A | contract indemnity | indexed | caption verified |

## Exhibit Label Ledger

Exhibit labels are reserved before PDF stamping. The label must match the exhibit index, the footer stamp, and the portal attachment description. Labels in this ledger are not semantic tags; they are filing identifiers.

| Exhibit label | Description class | Source folder | Stamp profile |
|---|---|---|---|
| DX-16-RED | policy excerpt | `exhibits/defense/` | defense-color |
| DX-17-GOLD | claim correspondence | `exhibits/defense/` | defense-color |
| DX-18-GREEN | agency notice | `exhibits/agency/` | agency-color |
| DX-19-BLACK | payment ledger | `exhibits/finance/` | finance-color |
| DX-20-WHITE | underwriting memo | `exhibits/insurance/` | insurance-color |
| DX-21-SILVER | inspection report | `exhibits/field/` | field-color |
| DX-22-BLUE | certified transcript | `exhibits/court/` | court-color |
| DX-23-ORANGE | email chain | `exhibits/correspondence/` | correspondence-color |
| DX-24-PURPLE | loss summary | `exhibits/claims/` | claims-color |
| DX-25-BROWN | settlement draft | `exhibits/settlement/` | settlement-color |
| DX-26-GRAY | public record extract | `exhibits/records/` | records-color |
| DX-27-CYAN | expert declaration | `exhibits/expert/` | expert-color |
| DX-28-MAROON | service receipt | `exhibits/service/` | service-color |
| DX-29-TEAL | audit worksheet | `exhibits/audit/` | audit-color |
| DX-30-NAVY | compliance chart | `exhibits/compliance/` | compliance-color |
| DX-31-LIME | damages schedule | `exhibits/damages/` | damages-color |

## Filing Calendar Reference

The filing calendar is used by the cover-sheet generator and the certificate-of-service template. Dates are written in long-form court style to match the clerk portal and the generated PDF captions.

| Filing date | Calendar code | Filing window | Batch owner |
|---|---|---|---|
| October 27, 2028 | FC-2028-301 | standard civil | intake-a |
| October 28, 2028 | FC-2028-302 | standard civil | intake-b |
| October 29, 2028 | FC-2028-303 | weekend hold | intake-c |
| October 30, 2028 | FC-2028-304 | standard civil | intake-a |
| October 31, 2028 | FC-2028-305 | standard civil | intake-b |
| November 1, 2028 | FC-2028-306 | standard civil | intake-c |
| November 2, 2028 | FC-2028-307 | standard civil | intake-a |
| November 3, 2028 | FC-2028-308 | standard civil | intake-b |
| November 4, 2028 | FC-2028-309 | weekend hold | intake-c |
| November 5, 2028 | FC-2028-310 | weekend hold | intake-a |
| November 6, 2028 | FC-2028-311 | standard civil | intake-b |
| November 7, 2028 | FC-2028-312 | standard civil | intake-c |
| November 8, 2028 | FC-2028-313 | standard civil | intake-a |
| November 9, 2028 | FC-2028-314 | standard civil | intake-b |
| November 10, 2028 | FC-2028-315 | court holiday review | intake-c |
| November 13, 2028 | FC-2028-318 | standard civil | intake-a |

## Hearing Calendar Reference

Hearing times are stored with the Mountain Time suffix used by the court scheduling export. The packet assembler copies these values into notices, proposed orders, and calendar confirmation sheets.

| Hearing time | Calendar room | Proceeding type | Remote status |
|---|---|---|---|
| 9:00 AM MT | Dept. 2 | status conference | hybrid |
| 9:20 AM MT | Dept. 2 | motion review | hybrid |
| 9:40 AM MT | Dept. 3 | scheduling conference | in-person |
| 10:00 AM MT | Dept. 3 | civil return | hybrid |
| 10:20 AM MT | Dept. 4 | evidentiary setting | in-person |
| 10:40 AM MT | Dept. 4 | discovery dispute | remote |
| 11:00 AM MT | Dept. 5 | case management | hybrid |
| 11:10 AM MT | Dept. 5 | filing compliance review | hybrid |
| 11:20 AM MT | Dept. 5 | order to show cause | in-person |
| 11:40 AM MT | Dept. 6 | insurance coverage motion | hybrid |
| 1:00 PM MT | Dept. 6 | administrative record review | remote |
| 1:20 PM MT | Dept. 7 | civil penalty hearing | hybrid |
| 1:40 PM MT | Dept. 7 | settlement status | remote |
| 2:00 PM MT | Dept. 8 | dispositive motion | in-person |
| 2:20 PM MT | Dept. 8 | pretrial conference | hybrid |
| 2:40 PM MT | Dept. 9 | sanctions review | in-person |

## Packet Assembly Notes

The assembler reads the docket register first, then validates exhibit labels against the ledger. Filing dates and hearing times are treated as literal strings because the court portal rejects normalized ISO dates and timezone abbreviations that differ from the exported calendar text.

### Manifest Fields

```yaml
caption:
  court: Caldera County Superior Court
  division: Civil Division
  jurisdiction: State Government and Insurance Matters
packet:
  docket_number_source: manifests/civil-docket-register.md
  exhibit_label_source: manifests/exhibit-label-ledger.md
  filing_calendar_source: manifests/filing-calendar.md
  hearing_calendar_source: manifests/hearing-calendar.md
validation:
  require_caption_match: true
  require_service_certificate: true
  require_exhibit_index: true
  reject_unlisted_docket: true
  reject_unlisted_exhibit: true
```

## Clerk Upload Checklist

- Caption docket number matches the civil docket register.
- Exhibit index labels match the exhibit label ledger exactly.
- Filing date appears in long-form court style.
- Hearing time includes the Mountain Time suffix.
- Certificate of service uses the same docket number as the notice of filing.
- Proposed order references the same hearing calendar entry as the notice.
- Portal attachment descriptions do not introduce alternate exhibit labels.
- Redaction certificate is included when the exhibit source folder is `exhibits/records/` or `exhibits/agency/`.

## Export Conventions

Generated exports are retained under `exports/` and are not authoritative. The Markdown manifests remain the source of truth for docket numbers, exhibit labels, filing dates, and hearing times. CSV exports preserve the display strings exactly as shown in the tables above so that clerk review screens and PDF captions remain consistent.
