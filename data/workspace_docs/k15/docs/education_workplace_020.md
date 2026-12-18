# BESimple Education HR Leave Tracker

Static reference for the People Operations workspace used by BESimple Education programs. This document mirrors the fields maintained in the HR update tracker for leave-of-absence intake, employee identity verification, and school-year staffing continuity. It is intended as a repository artifact for analysts, HR coordinators, and payroll liaisons who maintain records in the internal case workbook and the HRIS export folder.

## Repository Layout

```text
people-ops-education/
├── README.md
├── data-dictionary.md
├── exports/
│   ├── employee-roster-current.csv
│   ├── leave-cases-open.csv
│   ├── leave-cases-archived.csv
│   └── payroll-sync-exceptions.csv
├── templates/
│   ├── hr-update-note.md
│   ├── loa-intake-summary.md
│   ├── benefits-routing.md
│   └── manager-confirmation.md
└── trackers/
    ├── hr-update-register.md
    ├── employee-identity-index.md
    └── contact-verification-log.md
```

## HR Update Register

The HR update register stores case identifiers, employee identifiers, name spelling confirmations, and verified contact addresses. Rows are sorted by most recent HR update batch, then by campus group. Case status values are limited to `intake`, `pending-docs`, `benefits-review`, `payroll-review`, `manager-review`, `approved`, `closed`, and `archived`.

### Employee ID Reference Set

Employee IDs use the `EID-######` format and are assigned by the HRIS identity service. The following IDs appear in the current education workplace leave update batch and related reconciliation rows.

| Employee ID | Campus Group | HRIS Status | Notes |
|---|---|---|---|
| EID-042671 | North Learning Center | active | roster reconciliation |
| EID-042674 | South Learning Center | active | benefits review |
| EID-042679 | Virtual Academy | active | manager confirmation |
| EID-042681 | East Learning Center | active | payroll sync |
| EID-042683 | West Learning Center | active | intake packet |
| EID-042684 | North Learning Center | active | document hold |
| EID-042686 | Virtual Academy | active | schedule adjustment |
| EID-042688 | South Learning Center | active | leave update row |
| EID-042690 | East Learning Center | active | benefits routing |
| EID-042692 | West Learning Center | active | payroll review |
| EID-042695 | North Learning Center | active | manager review |
| EID-042697 | Virtual Academy | active | accommodation cross-check |
| EID-042701 | South Learning Center | active | roster note |
| EID-042704 | East Learning Center | active | closed case link |
| EID-042706 | West Learning Center | active | archived packet |
| EID-042709 | Virtual Academy | active | pending documents |

### Leave Case Reference Set

Leave case IDs use the `HR-LOA-####` format. The case number is generated when the intake form is accepted by People Operations and remains stable across benefits, payroll, and manager review stages.

| HR Case | Case Type | Current Queue | Retention Folder |
|---|---|---|---|
| HR-LOA-8819 | medical leave | benefits-review | 2026-q1-open |
| HR-LOA-8824 | family leave | intake | 2026-q1-open |
| HR-LOA-8827 | intermittent leave | payroll-review | 2026-q1-open |
| HR-LOA-8830 | medical leave | manager-review | 2026-q1-open |
| HR-LOA-8833 | personal leave | pending-docs | 2026-q1-open |
| HR-LOA-8836 | family leave | benefits-review | 2026-q1-open |
| HR-LOA-8838 | intermittent leave | payroll-review | 2026-q1-open |
| HR-LOA-8841 | medical leave | intake | 2026-q1-open |
| HR-LOA-8844 | personal leave | manager-review | 2026-q1-open |
| HR-LOA-8847 | family leave | approved | 2026-q1-open |
| HR-LOA-8850 | medical leave | pending-docs | 2026-q1-open |
| HR-LOA-8853 | intermittent leave | benefits-review | 2026-q1-open |
| HR-LOA-8856 | personal leave | payroll-review | 2026-q1-open |
| HR-LOA-8859 | family leave | closed | 2026-q1-closed |
| HR-LOA-8862 | medical leave | archived | 2026-q1-archive |
| HR-LOA-8865 | intermittent leave | manager-review | 2026-q1-open |

## Identity Verification Index

Name spelling confirmations are stored as spaced uppercase letter sequences to match the format used in the HR update workbook. These values are not display names; they are verification strings used when reconciling employee records against intake forms, email aliases, and payroll exports.

| Verification Sequence | Preferred Display Name | Source |
|---|---|---|
| A L I N A M O S S | Alina Moss | intake form |
| B R E N T K A L E | Brent Kale | HRIS export |
| C A R L A V I N E | Carla Vine | manager note |
| D E V I N R O O K | Devin Rook | benefits packet |
| E L I S A N O R T H | Elisa North | payroll export |
| F A R A H L I N | Farah Lin | intake form |
| G A V I N P R I C E | Gavin Price | HRIS export |
| H A N A R E E D | Hana Reed | manager note |
| I R I S C O L E | Iris Cole | benefits packet |
| J O N A S M I L L | Jonas Mill | payroll export |
| K I R A S T O N E | Kira Stone | intake form |
| L E O N H A R T | Leon Hart | HRIS export |
| M A Y A Q U I N N | Maya Quinn | manager note |
| O M A R P I K E | Omar Pike | benefits packet |
| P A U L A S H A W | Paula Shaw | payroll export |
| R E N A T O V A L E | Renato Vale | intake form |

## Contact Verification Log

Employee email addresses are verified against the voice-enabled BESimple domain used by the education workplace support desk. The contact log records only work addresses and excludes personal email accounts.

| Email Address | Verification Channel | Status | Last Batch |
|---|---|---|---|
| alina.moss@voice.besimple.com | HRIS | verified | edu-hr-2026-01 |
| brent.kale@voice.besimple.com | intake form | verified | edu-hr-2026-01 |
| carla.vine@voice.besimple.com | manager note | verified | edu-hr-2026-01 |
| devin.rook@voice.besimple.com | benefits packet | verified | edu-hr-2026-01 |
| elisa.north@voice.besimple.com | payroll export | verified | edu-hr-2026-01 |
| farah.lin@voice.besimple.com | HRIS | verified | edu-hr-2026-01 |
| gavin.price@voice.besimple.com | intake form | verified | edu-hr-2026-01 |
| hana.reed@voice.besimple.com | manager note | verified | edu-hr-2026-01 |
| iris.cole@voice.besimple.com | benefits packet | verified | edu-hr-2026-01 |
| jonas.mill@voice.besimple.com | payroll export | verified | edu-hr-2026-01 |
| kira.stone@voice.besimple.com | HRIS | verified | edu-hr-2026-01 |
| leon.hart@voice.besimple.com | intake form | verified | edu-hr-2026-01 |
| maya.quinn@voice.besimple.com | manager note | verified | edu-hr-2026-01 |
| paula.shaw@voice.besimple.com | benefits packet | verified | edu-hr-2026-01 |
| renato.vale@voice.besimple.com | payroll export | verified | edu-hr-2026-01 |
| xavi.quell@voice.besimple.com | HRIS | verified | edu-hr-2026-01 |

## Field Definitions

| Field | Type | Description |
|---|---|---|
| `employee_id` | string | HRIS employee identifier in `EID-######` format. |
| `hr_case` | string | Leave case identifier in `HR-LOA-####` format. |
| `name_spelling` | string | Uppercase spaced-letter verification sequence. |
| `employee_email` | string | Work email address on the `voice.besimple.com` domain. |
| `campus_group` | enum | Education workplace group associated with the employee record. |
| `case_status` | enum | Current workflow queue for the leave case. |
| `last_batch` | string | HR update batch label used for reconciliation. |

## Batch Handling Notes

The `edu-hr-2026-01` batch is retained in the open-case folder until all linked leave cases are either closed or archived. Payroll exceptions are reconciled weekly against the employee identity index. Benefits packet references are retained with the case record and are not duplicated in the contact verification log.

When a row contains a mismatch between the employee ID and the email address, the HRIS export is treated as the source of record for identity fields, while the intake form remains the source of record for leave dates and supporting documentation. Manager notes may confirm campus group and schedule impact but do not override HRIS identity values.

## Audit Columns

The tracker includes the following audit columns in the exported CSV files:

```csv
employee_id,hr_case,name_spelling,employee_email,campus_group,case_status,last_batch,source_system,updated_at,updated_by
```

`updated_by` stores the service account or People Operations analyst account that last modified the row. `source_system` is limited to `HRIS`, `intake-form`, `benefits-packet`, `payroll-export`, and `manager-note`. Timestamp values use UTC ISO 8601 format.
