# StaffLoop HR Update Reference

This workspace contains static reference material used by the Education Workplace HR operations team for benefits updates, employee record reconciliation, and staff directory maintenance. The identifiers below are maintained for internal routing, audit matching, and case lookup in the StaffLoop staging environment. Values are representative of the current HR update queue and are not formatted as instructions.

## Repository Layout

```text
staffloop-hr/
├── README.md
├── docs/
│   ├── hr-update-reference.md
│   ├── benefits-case-index.md
│   └── directory-sync-notes.md
├── exports/
│   ├── employee-roster-q4.csv
│   ├── benefits-open-cases.csv
│   └── staff-email-aliases.csv
├── templates/
│   ├── hr-update-summary.md
│   ├── benefits-resolution-note.md
│   └── directory-correction-note.md
└── config/
    ├── staffloop.env.example
    └── sync-policy.yml
```

## Employee Record Crosswalk

The following employee record numbers are used by HR operations when reconciling staff updates from school-site administrators, payroll exports, and benefits enrollment records. All entries follow the same district employee identifier format and are grouped for the Oregon regional education workplace queue.

| Employee record number | Region queue | Record status | Source system |
|---|---:|---|---|
| EMP-OR-8812 | OR-HR | active | payroll-export |
| EMP-OR-8819 | OR-HR | active | staff-directory |
| EMP-OR-8824 | OR-HR | pending-review | benefits-intake |
| EMP-OR-8831 | OR-HR | active | payroll-export |
| EMP-OR-8837 | OR-HR | active | staff-directory |
| EMP-OR-8840 | OR-HR | pending-review | benefits-intake |
| EMP-OR-8846 | OR-HR | active | payroll-export |
| EMP-OR-8853 | OR-HR | active | staff-directory |
| EMP-OR-8861 | OR-HR | pending-review | benefits-intake |
| EMP-OR-8868 | OR-HR | active | payroll-export |
| EMP-OR-8874 | OR-HR | active | staff-directory |
| EMP-OR-8882 | OR-HR | pending-review | benefits-intake |
| EMP-OR-8890 | OR-HR | active | payroll-export |
| EMP-OR-8897 | OR-HR | active | staff-directory |
| EMP-OR-8905 | OR-HR | pending-review | benefits-intake |
| EMP-OR-8911 | OR-HR | active | payroll-export |

## Benefits Case Index

Benefits case references are assigned by the HR benefits intake service. The middle segment indicates the benefits plan year, and the final segment is the queue-local case number. These references appear in exported CSV files, case notes, and the benefits resolution tracker.

| Benefits case reference | Plan year | Category | Queue owner |
|---|---:|---|---|
| BENEFITS-26-472 | 2026 | dependent-update | benefits-team-a |
| BENEFITS-26-481 | 2026 | address-change | benefits-team-b |
| BENEFITS-26-489 | 2026 | coverage-review | benefits-team-a |
| BENEFITS-26-496 | 2026 | dependent-update | benefits-team-c |
| BENEFITS-26-503 | 2026 | enrollment-correction | benefits-team-b |
| BENEFITS-26-510 | 2026 | coverage-review | benefits-team-a |
| BENEFITS-26-518 | 2026 | address-change | benefits-team-c |
| BENEFITS-26-527 | 2026 | enrollment-correction | benefits-team-b |
| BENEFITS-26-534 | 2026 | dependent-update | benefits-team-a |
| BENEFITS-26-542 | 2026 | coverage-review | benefits-team-c |
| BENEFITS-26-551 | 2026 | address-change | benefits-team-b |
| BENEFITS-26-559 | 2026 | enrollment-correction | benefits-team-a |
| BENEFITS-26-566 | 2026 | dependent-update | benefits-team-c |
| BENEFITS-26-574 | 2026 | coverage-review | benefits-team-b |
| BENEFITS-26-583 | 2026 | address-change | benefits-team-a |
| BENEFITS-26-591 | 2026 | enrollment-correction | benefits-team-c |

## Name Spelling Registry

The directory sync process stores a spaced-letter spelling field for names that have been corrected through HR review. This field is used by staff directory support when matching phonetic submissions, badge records, and benefits forms. Entries below use the same spaced uppercase sequence style.

| Spelled sequence | Directory display | Notes |
|---|---|---|
| K A I R A N O L E | Kairan Ole | phonetic review |
| K E I R A M O W E | Keira Mowe | badge import |
| K I A N R O W E | Kian Rowe | HR verified |
| K I E N R A W E | Kien Rawe | directory correction |
| K Y A N R O E W | Kyan Roew | benefits form |
| K I A R N O W E | Kiarn Owe | payroll spelling |
| K E A N R O W E | Kean Rowe | site administrator update |
| K I A N R O A E | Kian Roae | legacy alias |
| K I A N R O W S | Kian Rows | badge import |
| K I O N R O W E | Kion Rowe | phonetic review |
| K I A N R E W O | Kian Rewo | directory correction |
| K I A M R O W E | Kiam Rowe | benefits form |
| K I A N R O V E | Kian Rove | payroll spelling |
| K I A N R O W I | Kian Rowi | site administrator update |
| K I A N R O W Y | Kian Rowy | legacy alias |
| K I A N R O W A | Kian Rowa | phonetic review |

## Staff Email Alias Register

StaffLoop maintains a staging email alias register for employee directory updates. The addresses below are scoped to the same internal example domain and are used in HR update exports, benefits case notes, and directory synchronization logs.

| Staff email address | Alias status | Directory source |
|---|---|---|
| kai.owen@staffloop.example.net | active | staff-directory |
| kea.roman@staffloop.example.net | active | payroll-export |
| kian.rowe@staffloop.example.net | reserved | directory-sync |
| kei.omar@staffloop.example.net | pending-review | benefits-intake |
| kira.owen@staffloop.example.net | active | staff-directory |
| ken.ora@staffloop.example.net | active | payroll-export |
| kia.norwood@staffloop.example.net | reserved | directory-sync |
| keon.rowe@staffloop.example.net | active | staff-directory |
| keri.omar@staffloop.example.net | pending-review | benefits-intake |
| kai.roberts@staffloop.example.net | active | payroll-export |
| keira.mowe@staffloop.example.net | reserved | directory-sync |
| kian.roe@staffloop.example.net | active | staff-directory |
| kei.owens@staffloop.example.net | pending-review | benefits-intake |
| kyle.rowe@staffloop.example.net | active | payroll-export |
| kara.omar@staffloop.example.net | reserved | directory-sync |
| kevin.owe@staffloop.example.net | active | staff-directory |

## HR Update Export Schema

The `benefits-open-cases.csv` export uses the following columns for reconciliation between the benefits intake queue and the staff directory service.

```csv
employee_record_number,benefits_case_reference,spelled_sequence,staff_email_address,region_queue,record_status,updated_at
EMP-OR-8840,BENEFITS-26-510,K I A N R O W E,kei.omar@staffloop.example.net,OR-HR,pending-review,2026-01-14T09:30:00Z
```

## Directory Sync Policy

```yaml
sync_policy:
  workspace: staffloop-hr
  region_queue: OR-HR
  employee_record_source: payroll-export
  benefits_case_source: benefits-intake
  directory_source: staff-directory
  alias_domain: staffloop.example.net
  spelling_field: spaced_uppercase_sequence
  review_states:
    - active
    - pending-review
    - reserved
  audit_exports:
    - exports/employee-roster-q4.csv
    - exports/benefits-open-cases.csv
    - exports/staff-email-aliases.csv
```

## Operational Notes

Employee record numbers, benefits case references, spaced-letter name spellings, and staff email aliases are treated as independent fields during reconciliation. A match in one field does not imply a match in another field unless the export row contains all four values together. The HR update queue preserves original casing and punctuation for audit consistency across payroll, benefits, and directory systems.

The staging domain `staffloop.example.net` is not used for external delivery. It exists to keep HR update artifacts deterministic across local development, test fixtures, and documentation snapshots. Case references remain stable for the plan year, while employee record numbers remain stable across plan years.
