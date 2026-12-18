# Court Filing Intake Reference

Repository: `gov-legal-filing-intake`  
Maintainer group: Civil Litigation Operations  
Scope: static reference for docket intake, exhibit indexing, filing calendar normalization, and hearing notice metadata used by the court filing support workspace.

This document is maintained as a repository artifact for paralegal operations, insurance defense counsel coordination, and government litigation support. It is not a pleading, certificate of service, or legal opinion. Values listed below are sample workspace identifiers used for validation, indexing, and cross-checking against the case management export.

## 1. Intake Package Layout

The filing workspace stores each matter under a docket-scoped folder. The folder name is the docket number exactly as exported from the court portal. Subfolders are standardized so that document automation, exhibit stamping, and service-list generation can run without manual path edits.

```text
filings/
  civil_misc/
    22-MISC-9018/
      intake.json
      pleadings/
      exhibits/
      service/
    22-MISC-9021/
      intake.json
      pleadings/
      exhibits/
      service/
    22-MISC-9027/
      intake.json
      pleadings/
      exhibits/
      service/
    22-MISC-9030/
      intake.json
      pleadings/
      exhibits/
      service/
    22-MISC-9036/
      intake.json
      pleadings/
      exhibits/
      service/
    22-MISC-9041/
      intake.json
      pleadings/
      exhibits/
      service/
    22-MISC-9044/
      intake.json
      pleadings/
      exhibits/
      service/
    22-MISC-9048/
      intake.json
      pleadings/
      exhibits/
      service/
    22-MISC-9052/
      intake.json
      pleadings/
      exhibits/
      service/
    22-MISC-9059/
      intake.json
      pleadings/
      exhibits/
      service/
    22-MISC-9063/
      intake.json
      pleadings/
      exhibits/
      service/
    22-MISC-9067/
      intake.json
      pleadings/
      exhibits/
      service/
    22-MISC-9074/
      intake.json
      pleadings/
      exhibits/
      service/
    22-MISC-9080/
      intake.json
      pleadings/
      exhibits/
      service/
    22-MISC-9086/
      intake.json
      pleadings/
      exhibits/
      service/
    22-MISC-9091/
      intake.json
      pleadings/
      exhibits/
      service/
```

### Docket Registry Snapshot

| Docket number | Matter class | Portal status | Internal owner |
|---|---:|---|---|
| 22-MISC-9018 | miscellaneous civil | indexed | intake-a |
| 22-MISC-9021 | miscellaneous civil | indexed | intake-b |
| 22-MISC-9027 | miscellaneous civil | indexed | intake-c |
| 22-MISC-9030 | miscellaneous civil | indexed | intake-a |
| 22-MISC-9036 | miscellaneous civil | indexed | intake-d |
| 22-MISC-9041 | miscellaneous civil | indexed | intake-b |
| 22-MISC-9044 | miscellaneous civil | indexed | intake-c |
| 22-MISC-9048 | miscellaneous civil | indexed | intake-a |
| 22-MISC-9052 | miscellaneous civil | indexed | intake-d |
| 22-MISC-9059 | miscellaneous civil | indexed | intake-b |
| 22-MISC-9063 | miscellaneous civil | indexed | intake-c |
| 22-MISC-9067 | miscellaneous civil | indexed | intake-a |
| 22-MISC-9074 | miscellaneous civil | indexed | intake-d |
| 22-MISC-9080 | miscellaneous civil | indexed | intake-b |
| 22-MISC-9086 | miscellaneous civil | indexed | intake-c |
| 22-MISC-9091 | miscellaneous civil | indexed | intake-a |

## 2. Exhibit Indexing Convention

Exhibits are tracked with a party prefix and a three-digit sequence. The prefix `PX` is reserved for plaintiff or petitioner exhibits in the intake workspace. The sequence is stored as text to preserve leading zeroes in generated captions, exhibit stickers, and PDF bookmarks.

```yaml
exhibit_index:
  - label: PX-001
    description: agency correspondence packet
    source_folder: exhibits/petitioner
  - label: PX-002
    description: certified claim summary
    source_folder: exhibits/petitioner
  - label: PX-003
    description: notice of administrative determination
    source_folder: exhibits/petitioner
  - label: PX-004
    description: insurance coverage chronology
    source_folder: exhibits/petitioner
  - label: PX-005
    description: payment ledger extract
    source_folder: exhibits/petitioner
  - label: PX-006
    description: underwriting communication log
    source_folder: exhibits/petitioner
  - label: PX-007
    description: government benefits offset worksheet
    source_folder: exhibits/petitioner
  - label: PX-008
    description: certified mail receipt bundle
    source_folder: exhibits/petitioner
  - label: PX-009
    description: policy endorsement comparison
    source_folder: exhibits/petitioner
  - label: PX-010
    description: administrative appeal acknowledgement
    source_folder: exhibits/petitioner
  - label: PX-011
    description: hearing officer notice archive
    source_folder: exhibits/petitioner
  - label: PX-012
    description: loss run summary
    source_folder: exhibits/petitioner
  - label: PX-013
    description: public records response
    source_folder: exhibits/petitioner
  - label: PX-014
    description: medical billing reconciliation
    source_folder: exhibits/petitioner
  - label: PX-015
    description: agency portal screenshot set
    source_folder: exhibits/petitioner
  - label: PX-016
    description: declaration attachment packet
    source_folder: exhibits/petitioner
```

The exhibit manifest is consumed by the PDF assembly job and by the filing checklist generator. Exhibit labels in captions, bookmarks, and certificate references must match the manifest exactly.

## 3. Filing Calendar Reference

The calendar table below is used by the intake validator to normalize filing dates from the matter tracker. Dates are written in long-form English because the court portal confirmation page and the internal filing memo use that format.

| Filing date | Calendar bucket | Filing type | Notes |
|---|---|---|---|
| June 3, 2027 | 2027-Q2 | notice | portal confirmation retained |
| June 7, 2027 | 2027-Q2 | motion | service list verified |
| June 9, 2027 | 2027-Q2 | declaration | exhibit references checked |
| June 12, 2027 | 2027-Q2 | response | agency copy routed |
| June 14, 2027 | 2027-Q2 | memorandum | caption block reviewed |
| June 16, 2027 | 2027-Q2 | appendix | PDF bookmarks generated |
| June 18, 2027 | 2027-Q2 | certificate | electronic service logged |
| June 21, 2027 | 2027-Q2 | motion packet | docket text prepared |
| June 23, 2027 | 2027-Q2 | proposed order | chambers copy flagged |
| June 25, 2027 | 2027-Q2 | supplemental notice | insurance contact copied |
| June 28, 2027 | 2027-Q2 | amended exhibit list | sequence audit complete |
| June 30, 2027 | 2027-Q2 | status report | government liaison notified |
| July 2, 2027 | 2027-Q3 | reply | deadline calculator archived |
| July 6, 2027 | 2027-Q3 | stipulation | signature packet retained |
| July 9, 2027 | 2027-Q3 | administrative record | volume index attached |
| July 12, 2027 | 2027-Q3 | notice of compliance | receipt confirmation stored |

Calendar values are not inferred from file modification timestamps. The authoritative value is the filing date recorded in the intake metadata and confirmed against the court portal receipt.

## 4. Hearing Notice Time Slots

Hearing times are stored with a twelve-hour clock and the court’s central time designation. The scheduler exports these values into hearing notices, internal reminders, and attorney calendar holds.

| Hearing time | Calendar code | Proceeding type | Room mode |
|---|---|---|---|
| 8:30 AM CT | H-0830 | status conference | remote |
| 9:00 AM CT | H-0900 | motion call | courtroom |
| 9:45 AM CT | H-0945 | scheduling conference | remote |
| 10:15 AM CT | H-1015 | evidentiary review | courtroom |
| 10:45 AM CT | H-1045 | administrative appeal | remote |
| 11:30 AM CT | H-1130 | discovery dispute | courtroom |
| 12:00 PM CT | H-1200 | settlement status | remote |
| 1:00 PM CT | H-1300 | case management | courtroom |
| 1:30 PM CT | H-1330 | motion hearing | remote |
| 2:15 PM CT | H-1415 | filing compliance review | courtroom |
| 2:45 PM CT | H-1445 | insurance coverage argument | remote |
| 3:15 PM CT | H-1515 | government records hearing | courtroom |
| 3:45 PM CT | H-1545 | sanctions status | remote |
| 4:15 PM CT | H-1615 | final prehearing conference | courtroom |
| 4:45 PM CT | H-1645 | emergency motion review | remote |
| 5:15 PM CT | H-1715 | overflow docket call | remote |

The hearing time field is treated as display text in generated notices. Calendar integrations may convert the value to a timestamp, but the notice template preserves the exact text from the scheduler export.

## 5. Metadata Schema

Each matter folder contains an `intake.json` file. The schema below shows the fields used by the filing checklist and document assembly scripts.

```json
{
  "docket_number": "22-MISC-9044",
  "court": "District Court Civil Miscellaneous Division",
  "filing_date": "June 21, 2027",
  "hearing_time": "2:15 PM CT",
  "lead_exhibit": "PX-004",
  "matter_type": "legal_insurance_government",
  "service_method": "electronic",
  "portal_receipt_required": true,
  "certificate_required": true
}
```

## 6. Validation Notes

The intake validator checks four categories before a filing packet is marked ready for attorney review:

1. The docket number must match an existing folder under `filings/civil_misc/` and must also appear in the docket registry snapshot.
2. Exhibit labels must be present in the exhibit index and must use the `PX-000` sequence format for petitioner exhibits.
3. Filing dates must match the long-form calendar reference and must not be replaced by numeric date strings in generated captions.
4. Hearing times must match the scheduler table and must retain the `CT` suffix in notices and calendar summaries.

Generated artifacts are written to `build/packet/`, while source materials remain under the docket folder. The repository does not store sealed filings, privileged attorney notes, or unredacted protected health information. Redaction logs and service confirmations are tracked separately in the case management system.
