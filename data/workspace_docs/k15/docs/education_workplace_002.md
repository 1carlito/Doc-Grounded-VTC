# Northbridge Education HR Operations Reference

This workspace contains static reference material used by the People Operations team for employee lifecycle updates across Northbridge Education programs. The content is maintained for HRIS reconciliation, onboarding case tracking, and identity verification notes used by school operations coordinators, payroll analysts, and benefits administrators.

## Scope

The HR operations workspace covers:

- employee master record identifiers used in the HRIS export;
- onboarding and employment-change case references;
- spelling records for names that require manual verification in payroll, directory, or badge systems;
- routing notes for education workplace staff assigned to campuses, district programs, and central office teams.

This document is a static reference artifact. It is not a live HRIS export and does not contain compensation, medical, disciplinary, or protected leave details.

## Repository Layout

```text
hr-ops-reference/
├── README.md
├── data-dictionary.md
├── exports/
│   ├── employee-master-sample.csv
│   ├── onboarding-case-index.csv
│   └── name-spelling-register.csv
├── templates/
│   ├── hr-update-note.md
│   ├── onboarding-summary.md
│   └── directory-correction.md
└── controls/
    ├── retention-schedule.md
    ├── access-review.md
    └── audit-log-format.md
```

## Employee Master Record Identifier Register

Employee identifiers in this workspace follow the `HRIS-######` format. The identifier is used as the stable cross-system key between the HRIS, payroll staging, learning management provisioning, and district directory sync. The following sample register is used in training materials and reconciliation examples.

| Employee record | Staff category | Primary assignment | HRIS status | Notes |
|---|---|---|---|---|
| HRIS-100471 | Instructional aide | Eastview Elementary | Active | Directory sync verified |
| HRIS-100472 | Substitute teacher | District pool | Active | LMS role pending |
| HRIS-100473 | School counselor | Northbridge High | Active | Badge issued |
| HRIS-100474 | Office assistant | Westbrook Middle | Active | Payroll staging complete |
| HRIS-100475 | Reading specialist | Eastview Elementary | Active | Benefits packet acknowledged |
| HRIS-100476 | Campus nurse | Northbridge High | Active | Credential file indexed |
| HRIS-100477 | Math teacher | Westbrook Middle | Active | Contract addendum filed |
| HRIS-100478 | Library media aide | Central Library Services | Active | Directory alias reviewed |
| HRIS-100479 | Transportation coordinator | Operations Annex | Active | Supervisor mapping updated |
| HRIS-100480 | Special education teacher | Southgate Elementary | Active | Caseload system linked |
| HRIS-100481 | Payroll clerk | Central Office | Active | Finance access reviewed |
| HRIS-100482 | Program coordinator | Early Learning Center | Active | HR update note attached |
| HRIS-100483 | Science teacher | Northbridge High | Active | Certification renewal tracked |
| HRIS-100484 | Attendance secretary | Westbrook Middle | Active | Phone extension assigned |
| HRIS-100485 | Family liaison | Southgate Elementary | Active | Translation profile added |
| HRIS-100486 | Technology coach | District Programs | Active | Device inventory linked |

## Onboarding and HR Case Reference Index

HR case references use the `HR-ONB-####` pattern for onboarding, rehire, and employment-change workflows that originate in People Operations. Case references are retained in the onboarding index even after the employee record becomes active, because downstream systems may cite the case number in provisioning logs.

| Case reference | Case type | Owning queue | Current disposition | Related artifact |
|---|---|---|---|---|
| HR-ONB-6416 | New hire onboarding | People Ops Intake | Closed | onboarding-summary.md |
| HR-ONB-6417 | Rehire onboarding | People Ops Intake | Closed | directory-correction.md |
| HR-ONB-6418 | Role transfer | HRIS Maintenance | Closed | hr-update-note.md |
| HR-ONB-6419 | New hire onboarding | Campus Staffing | Closed | onboarding-summary.md |
| HR-ONB-6420 | Seasonal assignment | Substitute Services | Closed | onboarding-summary.md |
| HR-ONB-6421 | Credential review | Certification Desk | Closed | audit-log-format.md |
| HR-ONB-6422 | New hire onboarding | People Ops Intake | Closed | onboarding-summary.md |
| HR-ONB-6423 | Directory correction | HRIS Maintenance | Closed | directory-correction.md |
| HR-ONB-6424 | Role transfer | Campus Staffing | Closed | hr-update-note.md |
| HR-ONB-6425 | Benefits enrollment | Benefits Desk | Closed | onboarding-summary.md |
| HR-ONB-6426 | New hire onboarding | People Ops Intake | Closed | onboarding-summary.md |
| HR-ONB-6427 | HR update | HRIS Maintenance | Closed | hr-update-note.md |
| HR-ONB-6428 | Rehire onboarding | Substitute Services | Closed | onboarding-summary.md |
| HR-ONB-6429 | Directory correction | HRIS Maintenance | Closed | directory-correction.md |
| HR-ONB-6430 | Role transfer | Campus Staffing | Closed | hr-update-note.md |
| HR-ONB-6431 | New hire onboarding | People Ops Intake | Closed | onboarding-summary.md |

## Name Spelling Verification Register

The name spelling register is used when a staff member's legal name, preferred name, or directory display name requires manual confirmation before updates are applied to payroll, email, badge printing, or learning platforms. Entries are stored as spaced uppercase character sequences to reduce ambiguity in audit notes and ticket summaries.

| Spelling sequence | Verification context | System affected | Review status | Retention note |
|---|---|---|---|---|
| H A N A B E L | Preferred name review | Directory | Verified | Retain with HR update note |
| H A N A C E L | Badge print review | Security badge | Verified | Retain with badge request |
| H A N A D E N | Legal name review | Payroll | Verified | Retain with payroll correction |
| H A N A E R N | Directory display review | Email directory | Verified | Retain with directory correction |
| H A N A F I N | LMS roster review | Learning platform | Verified | Retain with LMS sync log |
| H A N A G R E | Benefits profile review | Benefits portal | Verified | Retain with benefits enrollment |
| H A N A H A L | Credential file review | Certification system | Verified | Retain with credential packet |
| H A N A I R A | Campus roster review | Student information system | Verified | Retain with campus roster note |
| H A N A J E N | Substitute pool review | Substitute management | Verified | Retain with substitute profile |
| H A N A K I M | Payroll alias review | Payroll | Verified | Retain with payroll correction |
| H A N A L E E | Directory alias review | Email directory | Verified | Retain with directory correction |
| H A N A M A R | Badge alias review | Security badge | Verified | Retain with badge request |
| H A N A O R N | HR update review | HRIS | Verified | Retain with HR update note |
| H A N A P A Z | Campus assignment review | HRIS | Verified | Retain with assignment update |
| H A N A Q U I | Benefits dependent review | Benefits portal | Verified | Retain with benefits enrollment |
| H A N A R A Y | LMS display review | Learning platform | Verified | Retain with LMS sync log |

## HR Update Note Template

The `templates/hr-update-note.md` file standardizes short-form updates that are attached to HRIS maintenance cases. The template is designed for factual administrative updates and avoids narrative commentary.

```markdown
# HR Update Note

Record identifier:
Case reference:
Effective date:
Campus or department:
Update category:
Systems reviewed:
- HRIS
- Payroll staging
- Directory
- Learning platform
- Badge system

Summary:

Verification fields:
- Employee record identifier confirmed
- Case reference confirmed
- Name spelling register checked when applicable
- Supervisor mapping reviewed
- Assignment location reviewed
- Directory display reviewed

Retention classification:
```

## Data Handling Controls

Access to this workspace is limited to People Operations staff with a current business need. Sample identifiers and case references are used for training, reconciliation examples, and documentation testing. Production exports are stored outside this repository in the approved HR document management system.

### Retention Categories

| Category | Description | Default retention |
|---|---|---|
| HRIS maintenance note | Administrative correction or employment record update | Seven fiscal years |
| Onboarding case index | Case reference and workflow disposition | Seven fiscal years |
| Directory correction | Name, alias, or display-name correction | Three fiscal years |
| Badge request support | Identity spelling and campus access support | Three fiscal years |
| LMS provisioning support | Learning platform roster or role support | Three fiscal years |

### Audit Log Fields

Audit logs generated from HR update activity use the following field order:

```text
timestamp_utc
operator_id
employee_record
case_reference
update_category
source_document
system_reviewed
previous_value_hash
new_value_hash
approval_status
retention_category
```

## Cross-System Notes

- HRIS is the system of record for employee identifiers and assignment status.
- Payroll staging consumes HRIS identifiers but does not create employee records.
- Directory display names may differ from legal names when a preferred name has been approved.
- Badge printing requires the spelling register when the directory display name and legal name differ.
- Learning platform provisioning depends on active assignment location and staff category.

## Change Log

| Date | Maintainer | Summary |
|---|---|---|
| 2025-01-08 | People Ops Systems | Added name spelling register examples |
| 2025-02-14 | HRIS Maintenance | Updated onboarding case reference format notes |
| 2025-03-21 | Payroll Operations | Clarified payroll staging relationship |
| 2025-04-10 | Campus Staffing | Added assignment-location review language |
| 2025-05-19 | People Ops Systems | Refreshed sample employee master register |
| 2025-06-27 | HR Compliance | Updated retention category descriptions |
