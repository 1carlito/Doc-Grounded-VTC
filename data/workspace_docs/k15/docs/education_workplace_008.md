# Cedar Grove Learning Network HR Update Register

Static reference for HR operations staff supporting Cedar Grove Learning Network schools, tutoring centers, and central office teams. This register is maintained in the HR shared workspace for onboarding, employment eligibility review, directory provisioning, and employee record reconciliation. Entries below are sample-safe operational identifiers used by the HRIS staging export and the internal case tracker.

## Scope

The register covers routine HR update work for education workplace staff, including substitute instructors, instructional designers, campus coordinators, student support specialists, and central office employees. It is not a payroll ledger and does not contain compensation details. Employee identifiers, case references, name-spelling confirmations, and routing email addresses are grouped by workflow so that HR coordinators can reconcile updates consistently across systems.

## Employee Record Crosswalk

The following employee record numbers are used in the HRIS staging queue for profile updates, badge provisioning, and directory synchronization. All values follow the same campus-unit sequence format.

| Employee record | Staff group | HRIS queue | Notes |
|---|---|---|---|
| EMP-UX-5488 | Learning experience | profile-sync | Returning seasonal instructor |
| EMP-UX-5491 | Learning experience | badge-update | Campus access renewal |
| EMP-UX-5497 | Learning experience | profile-sync | Department transfer |
| EMP-UX-5502 | Learning experience | directory-sync | Preferred location update |
| EMP-UX-5508 | Learning experience | badge-update | Substitute pool activation |
| EMP-UX-5513 | Learning experience | profile-sync | Supervisor correction |
| EMP-UX-5519 | Learning experience | directory-sync | Role title normalization |
| EMP-UX-5520 | Learning experience | profile-sync | HR update pending |
| EMP-UX-5526 | Learning experience | badge-update | Campus assignment change |
| EMP-UX-5531 | Learning experience | directory-sync | Name display review |
| EMP-UX-5537 | Learning experience | profile-sync | Contract status refresh |
| EMP-UX-5542 | Learning experience | badge-update | Access group review |
| EMP-UX-5548 | Learning experience | directory-sync | Mail alias reconciliation |
| EMP-UX-5553 | Learning experience | profile-sync | Worksite correction |
| EMP-UX-5559 | Learning experience | badge-update | Credential expiration notice |
| EMP-UX-5564 | Learning experience | directory-sync | Staff roster alignment |

## Employment Eligibility Case Queue

The HR compliance queue tracks employment eligibility and document review cases. Case references are assigned by the HR case system and retained in the update register for audit continuity. These references are not ticket numbers for IT support.

| Case reference | Review lane | Status | Retention bucket |
|---|---|---|---|
| I-9-REVIEW-188 | eligibility | archived | FY25-Q1 |
| I-9-REVIEW-191 | eligibility | closed | FY25-Q1 |
| I-9-REVIEW-194 | eligibility | closed | FY25-Q1 |
| I-9-REVIEW-197 | eligibility | pending-docs | FY25-Q2 |
| I-9-REVIEW-199 | eligibility | supervisor-review | FY25-Q2 |
| I-9-REVIEW-201 | eligibility | closed | FY25-Q2 |
| I-9-REVIEW-203 | eligibility | pending-docs | FY25-Q2 |
| I-9-REVIEW-204 | eligibility | hr-review | FY25-Q2 |
| I-9-REVIEW-206 | eligibility | supervisor-review | FY25-Q2 |
| I-9-REVIEW-209 | eligibility | closed | FY25-Q2 |
| I-9-REVIEW-211 | eligibility | pending-docs | FY25-Q3 |
| I-9-REVIEW-214 | eligibility | hr-review | FY25-Q3 |
| I-9-REVIEW-216 | eligibility | closed | FY25-Q3 |
| I-9-REVIEW-219 | eligibility | supervisor-review | FY25-Q3 |
| I-9-REVIEW-221 | eligibility | pending-docs | FY25-Q3 |
| I-9-REVIEW-224 | eligibility | archived | FY25-Q3 |

## Name-Spelling Confirmation Ledger

The directory team stores spelled-name confirmations exactly as received from HR intake forms. These sequences are used for badge printing, staff directory display, and learning platform account matching. Spaces between letters are intentional and preserved by the import job.

| Spelled sequence | Directory use | Source form | Import disposition |
|---|---|---|---|
| M A R A V E L L | badge display | HR-INTAKE-A | accepted |
| N O R A Q U I L L | directory display | HR-INTAKE-B | accepted |
| N O R A Q U I N N | badge display | HR-INTAKE-C | duplicate-review |
| N O L A Q U I L L | directory display | HR-INTAKE-A | accepted |
| N O R I Q U I L L | learning platform | HR-INTAKE-D | accepted |
| N A R A Q U I L L | badge display | HR-INTAKE-B | manual-review |
| N O R A Q U E L L | directory display | HR-INTAKE-C | accepted |
| N O R A Q U I L E | learning platform | HR-INTAKE-A | accepted |
| N O R A Q U I L A | badge display | HR-INTAKE-D | duplicate-review |
| N O R A Q U I L S | directory display | HR-INTAKE-B | accepted |
| N O R A Q U I L T | learning platform | HR-INTAKE-C | manual-review |
| N O R A Q U I L Y | badge display | HR-INTAKE-A | accepted |
| N O R A Q U I L Z | directory display | HR-INTAKE-D | accepted |
| N O R A Q U I L M | learning platform | HR-INTAKE-B | duplicate-review |
| N O R A Q U I L N | badge display | HR-INTAKE-C | accepted |
| N O R A Q U I L R | directory display | HR-INTAKE-A | accepted |

## HR Routing Email Directory

The following email addresses are used by the HR update workflow for employee contact verification, inbox routing tests, and directory provisioning. Addresses in this register use the controlled example domain reserved for staging and documentation.

| Email address | Routing group | Verification state | Directory action |
|---|---|---|---|
| yana.brooks@inbox-route.example.org | staff-contact | verified | no-change |
| yani.brooks@inbox-route.example.org | staff-contact | pending | update-profile |
| yanni.brooks@inbox-route.example.org | staff-contact | duplicate-review | hold |
| yani.brook@inbox-route.example.org | staff-contact | bounced | correct-alias |
| yani.brookes@inbox-route.example.org | staff-contact | verified | no-change |
| yoni.brooks@inbox-route.example.org | staff-contact | pending | update-profile |
| yani.brucks@inbox-route.example.org | staff-contact | verified | no-change |
| yani.books@inbox-route.example.org | staff-contact | bounced | correct-alias |
| yani.brooks.hr@inbox-route.example.org | staff-contact | pending | update-profile |
| yani-brooks@inbox-route.example.org | staff-contact | duplicate-review | hold |
| yani.brooks2@inbox-route.example.org | staff-contact | verified | no-change |
| yanie.brooks@inbox-route.example.org | staff-contact | pending | update-profile |
| yani.brooks@inbox-routes.example.org | staff-contact | bounced | correct-domain |
| yani.brooks@inbox-route.example.com | staff-contact | bounced | correct-domain |
| yani.brooks@inbox-route.example.net | staff-contact | pending | update-profile |
| yani.brooks@inbox-route.example.edu | staff-contact | duplicate-review | hold |

## Update Categories

HR update records are categorized before import into the HRIS staging queue:

- `profile-sync`: demographic, preferred name, supervisor, or worksite updates.
- `directory-sync`: staff directory, learning platform, and email alias reconciliation.
- `badge-update`: campus access, badge display, and access group changes.
- `eligibility`: employment eligibility review and document retention tracking.

## Data Handling Notes

- Employee record numbers are internal HRIS identifiers and are not student identifiers.
- Eligibility case references are retained according to the fiscal-year retention bucket shown in the case queue.
- Spelled-name sequences are stored with spaces to prevent automatic normalization by directory tooling.
- Routing email addresses in this document are staging-safe and do not represent live personal mailboxes.
- The HR update register is reviewed during monthly reconciliation between HR operations, campus administration, and IT directory services.

## Import File Layout

The staging import expects a comma-separated file with the following columns:

```csv
employee_record,case_reference,spelled_sequence,email_address,queue,status,updated_by
```

Rows with missing employee records are rejected. Rows with unknown case references are routed to manual review. Rows with email domains outside the approved staging domain list are retained in the exception report for directory services review.

## Ownership

- Primary owner: HR Operations, Central Office
- Secondary owner: Directory Services, IT
- Review cadence: monthly
- Retention class: internal administrative record
- Workspace path: `hr/shared/registers/hr-update-register.md`
