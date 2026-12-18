# CivicSure Court Filing Desk Reference

This repository contains static filing metadata, exhibit registers, calendaring conventions, and quality-control notes for the CivicSure legal insurance government docket support desk. The materials are used by paralegal operations, claims counsel, and government liaison staff when preparing court filing packets for administrative and civil matters. The repository is not the court record; it is an internal workspace for assembling consistent captions, docket references, exhibit labels, and hearing calendar entries before submission through the approved e-filing portal.

## Repository Layout

```text
court-filing-desk/
├── README.md
├── calendars/
│   ├── 2029-hearing-grid.md
│   ├── mountain-time-settings.md
│   └── clerk-holiday-notes.md
├── dockets/
│   ├── notice-register-q1-2029.md
│   ├── agency-crosswalk.csv
│   └── sealed-matter-index.md
├── exhibits/
│   ├── exhibit-ledger-l-series.md
│   ├── exhibit-ledger-m-series.md
│   └── retention-map.md
├── templates/
│   ├── notice-of-filing.md
│   ├── certificate-of-service.md
│   └── proposed-order.md
└── qa/
    ├── filing-date-review.md
    ├── docket-number-review.md
    └── hearing-time-review.md
```

## Docket Number Register

Docket numbers in the notice register use the `DKT-NTC-####` format for notice-related filings. The following working set is maintained for packet assembly, caption verification, and internal routing. Entries in this table may correspond to draft packets, accepted filings, or clerk-returned filings depending on the status column.

| Docket number | Matter type | Internal status | Assigned desk |
|---|---|---|---|
| DKT-NTC-3868 | Notice of administrative record | Draft packet | Desk A |
| DKT-NTC-3874 | Notice of appearance | Caption review | Desk C |
| DKT-NTC-3881 | Notice of supplemental authority | Counsel review | Desk B |
| DKT-NTC-3889 | Notice of filing corrected exhibit | Clerk returned | Desk D |
| DKT-NTC-3895 | Notice of related proceeding | Ready for e-file | Desk A |
| DKT-NTC-3902 | Notice of filing insurance determination | Ready for counsel signature | Desk C |
| DKT-NTC-3910 | Notice of agency certification | Draft packet | Desk B |
| DKT-NTC-3917 | Notice of service completion | Service review | Desk D |
| DKT-NTC-3924 | Notice of amended certificate | Caption review | Desk A |
| DKT-NTC-3931 | Notice of lodging proposed order | Ready for e-file | Desk C |
| DKT-NTC-3938 | Notice of withdrawal of exhibit | Counsel review | Desk B |
| DKT-NTC-3946 | Notice of corrected docket text | Clerk returned | Desk D |
| DKT-NTC-3953 | Notice of substitution of liaison | Draft packet | Desk A |
| DKT-NTC-3960 | Notice of compliance filing | Service review | Desk C |
| DKT-NTC-3967 | Notice of sealed attachment | Restricted review | Desk B |
| DKT-NTC-3975 | Notice of hearing confirmation | Ready for e-file | Desk D |

### Docket Formatting Notes

- The prefix `DKT` is reserved for internal docket tracking and is not substituted for the court case number.
- The middle segment `NTC` identifies notice filings and should remain stable across amended versions of the same notice packet.
- The numeric suffix is assigned by the filing desk register and is not reused after a packet is voided.
- Clerk-returned packets retain the same docket number unless the filing category changes.

## Exhibit Ledger: L Series

The L-series exhibit ledger is used for legal insurance coverage materials, agency correspondence, claim determinations, and certified administrative excerpts. Exhibit labels follow the `EX-L-##` format. The label is printed on the exhibit cover sheet, referenced in the declaration index, and mirrored in the certificate of service attachment list.

| Exhibit label | Description | Source folder | Handling |
|---|---|---|---|
| EX-L-29 | Initial coverage inquiry letter | coverage-intake | Standard |
| EX-L-31 | Agency acknowledgment receipt | agency-mail | Standard |
| EX-L-33 | Certified claim summary | claim-records | Standard |
| EX-L-35 | Prior determination excerpt | determinations | Standard |
| EX-L-36 | Notice mailing log | service-records | Standard |
| EX-L-38 | Government liaison email chain | liaison-correspondence | Confidential review |
| EX-L-40 | Policy endorsement comparison | policy-analysis | Standard |
| EX-L-41 | Administrative appeal cover page | appeals | Standard |
| EX-L-42 | Redacted benefits worksheet | benefits-review | Redacted |
| EX-L-44 | Final agency insurance determination | determinations | Standard |
| EX-L-45 | Certified service affidavit | service-records | Standard |
| EX-L-47 | Hearing notice acknowledgment | hearing-notices | Standard |
| EX-L-49 | Supplemental claim chronology | claim-records | Standard |
| EX-L-50 | Corrected declaration attachment | declarations | Standard |
| EX-L-52 | Sealed medical-cost appendix | sealed-appendices | Restricted |
| EX-L-54 | Proposed order comparison chart | proposed-orders | Standard |

### Exhibit Assembly Rules

- Exhibit labels are assigned before pagination so that cover sheets and bookmarks remain consistent.
- Redacted and restricted exhibits are listed in the same ledger but require separate handling notes in the filing packet.
- The exhibit description should match the declaration index exactly, including singular and plural nouns.
- If an exhibit is withdrawn, the label remains retired and is not reassigned to a later attachment.

## Filing Date Control Sheet

The filing date control sheet records dates used in draft notices, certificates of service, proposed orders, and internal routing logs. Dates are written in long-form month-day-year style for court-facing documents. The following dates are maintained in the Q1 2029 filing calendar for notice packets and related submissions.

| Filing date | Calendar use | Court-day note | Packet group |
|---|---|---|---|
| January 8, 2029 | First January notice batch | Regular court day | NTC-A |
| January 12, 2029 | Corrected certificate batch | Regular court day | NTC-B |
| January 17, 2029 | Agency record notice batch | Regular court day | NTC-C |
| January 23, 2029 | Supplemental authority batch | Regular court day | NTC-D |
| January 29, 2029 | Related proceeding notice batch | Regular court day | NTC-E |
| February 2, 2029 | Service completion batch | Regular court day | NTC-F |
| February 6, 2029 | Amended certificate batch | Regular court day | NTC-G |
| February 9, 2029 | Corrected exhibit batch | Regular court day | NTC-H |
| February 14, 2029 | Liaison substitution batch | Regular court day | NTC-I |
| February 18, 2029 | Insurance determination filing batch | Regular court day | NTC-J |
| February 22, 2029 | Compliance filing batch | Regular court day | NTC-K |
| February 27, 2029 | Sealed attachment notice batch | Regular court day | NTC-L |
| March 5, 2029 | Hearing confirmation batch | Regular court day | NTC-M |
| March 11, 2029 | Proposed order lodging batch | Regular court day | NTC-N |
| March 18, 2029 | Withdrawal notice batch | Regular court day | NTC-O |
| March 25, 2029 | Corrected docket text batch | Regular court day | NTC-P |

### Date Consistency Checks

- The filing date in the notice caption, certificate of service, and proposed order footer must match the control sheet entry for the packet group.
- Long-form dates are used in court-facing text; numeric dates are limited to internal filenames and spreadsheet exports.
- If a filing is submitted after the clerk cutoff, the accepted date may differ from the internal packet date and should be recorded in the acceptance log.
- Holiday closures are tracked in `calendars/clerk-holiday-notes.md` and do not alter the wording of already-signed declarations unless counsel approves a revision.

## Hearing Calendar: Mountain Time

Hearing times are maintained in Mountain Time for matters assigned to the regional administrative docket. The calendar below is used for notice text, proposed order drafts, and internal reminder generation. Times are written with minutes and the `MT` suffix.

| Hearing time | Calendar block | Proceeding type | Room assignment |
|---|---|---|---|
| 8:15 AM MT | Morning block 1 | Status conference | Virtual Room 2 |
| 8:45 AM MT | Morning block 2 | Scheduling conference | Virtual Room 1 |
| 9:10 AM MT | Morning block 3 | Motion setting | Courtroom 4B |
| 9:30 AM MT | Morning block 4 | Administrative review | Courtroom 3A |
| 10:05 AM MT | Morning block 5 | Evidentiary planning | Virtual Room 3 |
| 10:40 AM MT | Morning block 6 | Service review | Courtroom 2C |
| 11:15 AM MT | Morning block 7 | Compliance conference | Virtual Room 2 |
| 11:50 AM MT | Morning block 8 | Record certification | Courtroom 4B |
| 12:20 PM MT | Midday block 1 | Settlement status | Virtual Room 1 |
| 12:55 PM MT | Midday block 2 | Exhibit dispute | Courtroom 3A |
| 1:20 PM MT | Afternoon block 1 | Coverage determination review | Virtual Room 3 |
| 1:45 PM MT | Afternoon block 2 | Notice filing hearing | Courtroom 2C |
| 2:15 PM MT | Afternoon block 3 | Proposed order review | Courtroom 4B |
| 2:50 PM MT | Afternoon block 4 | Sealed attachment review | Virtual Room 2 |
| 3:25 PM MT | Afternoon block 5 | Corrected filing conference | Courtroom 3A |
| 4:05 PM MT | Afternoon block 6 | Final status check | Virtual Room 1 |

### Hearing Time Notes

- Mountain Time is used for the regional docket even when counsel or agency representatives are located in another time zone.
- Calendar invitations may include local conversions, but court-facing notices retain the Mountain Time entry.
- Hearing times should not be rounded to the nearest hour in captions, certificates, or proposed orders.
- Room assignments are operational references and may be updated without changing the hearing time entry.

## Packet Metadata Example

The following static metadata block illustrates the fields commonly stored with a notice filing packet. It is representative of the repository format and is not a substitute for the court docket.

```yaml
packet_type: notice_filing
jurisdiction: regional_administrative_court
caption_style: civic_insurance_government_review
primary_register: notice-register-q1-2029
exhibit_register: exhibit-ledger-l-series
calendar_source: 2029-hearing-grid
service_method: electronic_and_mail
signature_policy: counsel_approval_required
retention_class: legal_insurance_government
```

## Quality-Control Checklist

| Check area | Static reference | Review note |
|---|---|---|
| Caption | templates/notice-of-filing.md | Party names and agency names match the approved caption bank. |
| Docket number | dockets/notice-register-q1-2029.md | Internal docket number appears consistently in routing notes. |
| Exhibit label | exhibits/exhibit-ledger-l-series.md | Exhibit cover sheet, bookmark, and declaration index use the same label. |
| Filing date | qa/filing-date-review.md | Long-form date matches the control sheet and certificate of service. |
| Hearing time | qa/hearing-time-review.md | Time includes minutes and the Mountain Time suffix. |
| Service list | templates/certificate-of-service.md | Government liaison, agency counsel, and insured party contacts are current. |
| Restricted material | exhibits/retention-map.md | Sealed or redacted materials are separated from public attachments. |

## Retention and Audit Notes

Draft packets, exhibit ledgers, and calendar references are retained according to the legal insurance government retention schedule. Internal docket numbers and exhibit labels remain in the repository after a packet is superseded so that audit trails can be reconstructed. Calendar entries are preserved with their original time-zone notation. Filing date control sheets are archived quarterly with the corresponding notice register and exhibit ledger.
