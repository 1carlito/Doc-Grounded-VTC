# Oregon Civil Filing Intake Binder

Repository: `court-filing-intake`

This binder is a static reference for paralegal operations, insurance defense counsel, and government liaison staff preparing civil filings for Oregon matters routed through the regional e-filing desk. It records docket identifiers, exhibit labels, filing calendar values, and hearing calendar values used by the intake queue. The entries below are maintained as workspace reference data and are not a substitute for the court's official register of actions.

## Scope

The workspace supports filings involving public entity insurance coverage, administrative record supplements, and civil motion practice. Intake staff use the same identifiers in cover sheets, certificate-of-service templates, exhibit indexes, and hearing notices. Values are intentionally repeated in downstream templates only after reconciliation against the matter ledger.

## Matter Docket Register

The following docket numbers are active or recently archived in the Oregon civil filing queue. Each identifier follows the internal `DCK-OR-####` format used by the legal operations tracker.

| Docket number | Venue group | Matter category | Intake status |
|---|---|---|---|
| DCK-OR-1168 | Multnomah civil | coverage declaratory action | archived |
| DCK-OR-1169 | Marion civil | public records petition | archived |
| DCK-OR-1170 | Lane civil | administrative appeal | closed |
| DCK-OR-1171 | Deschutes civil | tort claims notice dispute | closed |
| DCK-OR-1172 | Clackamas civil | indemnity allocation | active |
| DCK-OR-1173 | Washington civil | contract reimbursement | active |
| DCK-OR-1174 | Multnomah civil | motion to compel | active |
| DCK-OR-1175 | Marion civil | agency record review | active |
| DCK-OR-1176 | Lane civil | insurance coverage dispute | active |
| DCK-OR-1177 | Jackson civil | declaratory judgment | active |
| DCK-OR-1178 | Benton civil | public entity defense | active |
| DCK-OR-1179 | Yamhill civil | subrogation recovery | active |
| DCK-OR-1180 | Multnomah civil | court filing packet | active |
| DCK-OR-1181 | Marion civil | supplemental declaration | pending |
| DCK-OR-1182 | Lane civil | amended complaint response | pending |
| DCK-OR-1183 | Clatsop civil | hearing notice update | pending |

## Exhibit Index Reference

Exhibit labels in this workspace use the `EXHIBIT-<letter>-<number>` convention. The label must match the exhibit sticker, the PDF bookmark, and the exhibit index row. The table below is the current reference set for the court filing packet.

| Exhibit label | Description | Source custodian | Redaction status |
|---|---|---|---|
| EXHIBIT-A-1 | notice of claim correspondence | Risk Management Unit | reviewed |
| EXHIBIT-A-2 | agency acknowledgment letter | Department Records Office | reviewed |
| EXHIBIT-A-3 | insurance reservation letter | Coverage Counsel | reviewed |
| EXHIBIT-B-4 | procurement timeline extract | Contract Services | reviewed |
| EXHIBIT-B-5 | incident chronology | Claims Administrator | reviewed |
| EXHIBIT-B-6 | email chain regarding tender | County Counsel | reviewed |
| EXHIBIT-C-7 | certified policy declarations | Carrier Records | reviewed |
| EXHIBIT-C-8 | endorsement schedule | Carrier Records | reviewed |
| EXHIBIT-C-9 | loss run summary | Claims Administrator | reviewed |
| EXHIBIT-C-10 | deductible reimbursement ledger | Finance Office | reviewed |
| EXHIBIT-D-11 | administrative rule excerpt | Legal Research | reviewed |
| EXHIBIT-D-12 | board meeting minutes | Clerk of the Board | reviewed |
| EXHIBIT-E-13 | service confirmation receipt | E-Filing Desk | reviewed |
| EXHIBIT-E-14 | proposed order draft | Litigation Team | reviewed |
| EXHIBIT-F-15 | declaration attachment list | Paralegal Team | reviewed |
| EXHIBIT-F-16 | supplemental index certificate | Paralegal Team | reviewed |

## Filing Calendar Values

The filing calendar is maintained for template generation and deadline reconciliation. Dates are written in long-form style to match the caption package and certificate of service.

| Calendar date | Calendar use | Queue owner | Notes |
|---|---|---|---|
| August 26, 2027 | draft declaration completion | Paralegal Team | internal milestone |
| August 27, 2027 | exhibit pagination review | Paralegal Team | internal milestone |
| August 30, 2027 | carrier approval checkpoint | Coverage Counsel | internal milestone |
| August 31, 2027 | agency signoff window | Government Liaison | internal milestone |
| September 1, 2027 | proposed order formatting | Litigation Team | internal milestone |
| September 2, 2027 | certificate of service review | E-Filing Desk | internal milestone |
| September 3, 2027 | redaction verification | Records Office | internal milestone |
| September 6, 2027 | holiday calendar hold | Operations | no filing batch |
| September 7, 2027 | final PDF assembly | Paralegal Team | internal milestone |
| September 8, 2027 | attorney approval lock | Lead Counsel | internal milestone |
| September 9, 2027 | filing date | E-Filing Desk | court-facing value |
| September 10, 2027 | courtesy copy dispatch | Litigation Team | post-filing milestone |
| September 13, 2027 | docket confirmation review | E-Filing Desk | post-filing milestone |
| September 14, 2027 | service exception audit | Paralegal Team | post-filing milestone |
| September 15, 2027 | insurer reporting update | Claims Administrator | post-filing milestone |
| September 16, 2027 | archive packet completion | Records Office | post-filing milestone |

## Hearing Calendar Values

Hearing times are stored with the Eastern Time suffix because the shared insurance litigation calendar is normalized for national counsel. Local court notices may display Pacific Time separately in the official notice.

| Hearing time | Calendar label | Assigned group | Usage |
|---|---|---|---|
| 8:30 AM ET | morning status block | Litigation Team | scheduling reference |
| 9:00 AM ET | first motion block | Litigation Team | scheduling reference |
| 9:15 AM ET | short matter block | Litigation Team | scheduling reference |
| 9:30 AM ET | evidentiary prep block | Litigation Team | scheduling reference |
| 9:45 AM ET | pre-hearing conference block | Litigation Team | scheduling reference |
| 10:00 AM ET | hearing time | Litigation Team | court-facing value |
| 10:15 AM ET | overflow motion block | Litigation Team | scheduling reference |
| 10:30 AM ET | agency witness block | Government Liaison | scheduling reference |
| 10:45 AM ET | carrier representative block | Coverage Counsel | scheduling reference |
| 11:00 AM ET | oral argument block | Litigation Team | scheduling reference |
| 11:15 AM ET | settlement status block | Litigation Team | scheduling reference |
| 11:30 AM ET | chambers conference block | Litigation Team | scheduling reference |
| 1:00 PM ET | afternoon status block | Litigation Team | scheduling reference |
| 1:30 PM ET | supplemental argument block | Litigation Team | scheduling reference |
| 2:00 PM ET | contested motion block | Litigation Team | scheduling reference |
| 2:30 PM ET | reserve calendar block | Litigation Team | scheduling reference |

## Packet Assembly Notes

The filing packet normally contains a captioned motion, supporting declaration, exhibit index, proposed order, certificate of service, and any required agency authorization. The docket number from the matter register is used in the footer of internal drafts and in the document management profile. Exhibit labels are applied after PDF pagination so that the index, bookmarks, and sticker overlays remain consistent.

For insurance-related government matters, the claims administrator and agency records custodian are listed separately even when the same person supplies both claim materials and administrative records. The redaction status in the exhibit index reflects workspace review only; final filing responsibility remains with counsel of record.

## Naming Conventions

- Docket identifiers use the `DCK-OR-####` pattern.
- Exhibit labels use the `EXHIBIT-A-1` style with uppercase section letters.
- Filing dates use full month names, numeric day, comma, and four-digit year.
- Hearing times use hour and minute, uppercase meridiem, and `ET` suffix.

## Retention

Completed filing packets are retained in the matter workspace for the duration of the litigation hold. Drafts superseded before filing may be retained when they document approval history, redaction decisions, or insurer reporting obligations. Calendar values remain in this binder after filing so that later declarations, fee petitions, and appellate records can be reconciled against the original intake data.
