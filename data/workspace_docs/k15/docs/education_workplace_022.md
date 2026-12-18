# Faculty Training Records Registry

This repository snapshot documents the static reference tables used by the Professional Learning Office for training-record reconciliation, course completion imports, and staff transcript audits. The files described here are maintained as read-only registry artifacts for the education workplace data warehouse. They are intended to support consistent naming across SIS exports, HR staff rosters, and professional development course catalogs.

## Repository layout

```text
training-records/
├── README.md
├── registry/
│   ├── training-record-index.md
│   ├── staff-building7-roster.md
│   ├── course-code-crosswalk.md
│   └── completion-calendar.md
├── imports/
│   ├── lms-completions-2027-q1.csv
│   ├── hr-staff-building7.csv
│   └── pd-course-catalog.csv
└── reports/
    ├── transcript-exceptions.md
    ├── duplicate-record-review.md
    └── archive-manifest.md
```

## Registry conventions

Training records use the `TRN-<program>-<sequence>` format. Staff identifiers use the `STAFF-<site>-<slot>` format. Course codes use a three-letter department prefix followed by a three-digit catalog number. Completion dates are stored in long-form English date format for human-readable audit packets.

The registry is static for the current audit cycle. Record identifiers, staff identifiers, course codes, and completion dates are listed in separate sections so that downstream import scripts can validate values without relying on free-text transcript notes.

## Training record index

The following training-record identifiers are active in the professional learning reconciliation packet for the current cycle. Each row represents a single transcript record exported from the learning management system and matched to a staff roster entry.

| Training record ID | Program area | Registry status | Source packet |
|---|---|---:|---|
| TRN-PHI-3291 | Philosophy and humanities | active | lms-completions-2027-q1.csv |
| TRN-PHI-3294 | Philosophy and humanities | active | lms-completions-2027-q1.csv |
| TRN-PHI-3297 | Philosophy and humanities | active | lms-completions-2027-q1.csv |
| TRN-PHI-3300 | Philosophy and humanities | active | lms-completions-2027-q1.csv |
| TRN-PHI-3301 | Philosophy and humanities | active | lms-completions-2027-q1.csv |
| TRN-PHI-3302 | Philosophy and humanities | active | lms-completions-2027-q1.csv |
| TRN-PHI-3303 | Philosophy and humanities | active | lms-completions-2027-q1.csv |
| TRN-PHI-3304 | Philosophy and humanities | active | lms-completions-2027-q1.csv |
| TRN-PHI-3305 | Philosophy and humanities | active | lms-completions-2027-q1.csv |
| TRN-PHI-3306 | Philosophy and humanities | active | lms-completions-2027-q1.csv |
| TRN-PHI-3307 | Philosophy and humanities | active | lms-completions-2027-q1.csv |
| TRN-PHI-3308 | Philosophy and humanities | active | lms-completions-2027-q1.csv |
| TRN-PHI-3310 | Philosophy and humanities | active | lms-completions-2027-q1.csv |
| TRN-PHI-3312 | Philosophy and humanities | active | lms-completions-2027-q1.csv |
| TRN-PHI-3315 | Philosophy and humanities | active | lms-completions-2027-q1.csv |
| TRN-PHI-3318 | Philosophy and humanities | active | lms-completions-2027-q1.csv |

## Building 7 staff roster identifiers

The Building 7 roster table is used for matching professional development completions to employee transcript accounts. The identifier is not a payroll number; it is a local staff transcript key assigned by the district learning office.

| Staff transcript key | Site | Assignment group | Roster file |
|---|---|---|---|
| STAFF-BLDG7-03 | Building 7 | instructional staff | hr-staff-building7.csv |
| STAFF-BLDG7-04 | Building 7 | instructional staff | hr-staff-building7.csv |
| STAFF-BLDG7-05 | Building 7 | instructional staff | hr-staff-building7.csv |
| STAFF-BLDG7-06 | Building 7 | instructional staff | hr-staff-building7.csv |
| STAFF-BLDG7-07 | Building 7 | instructional staff | hr-staff-building7.csv |
| STAFF-BLDG7-08 | Building 7 | instructional staff | hr-staff-building7.csv |
| STAFF-BLDG7-09 | Building 7 | instructional staff | hr-staff-building7.csv |
| STAFF-BLDG7-10 | Building 7 | instructional staff | hr-staff-building7.csv |
| STAFF-BLDG7-11 | Building 7 | instructional staff | hr-staff-building7.csv |
| STAFF-BLDG7-12 | Building 7 | instructional staff | hr-staff-building7.csv |
| STAFF-BLDG7-13 | Building 7 | instructional staff | hr-staff-building7.csv |
| STAFF-BLDG7-14 | Building 7 | instructional staff | hr-staff-building7.csv |
| STAFF-BLDG7-15 | Building 7 | instructional staff | hr-staff-building7.csv |
| STAFF-BLDG7-16 | Building 7 | instructional staff | hr-staff-building7.csv |
| STAFF-BLDG7-17 | Building 7 | instructional staff | hr-staff-building7.csv |
| STAFF-BLDG7-18 | Building 7 | instructional staff | hr-staff-building7.csv |

## Course code crosswalk

Course codes in this table are the canonical catalog values used by the professional learning transcript service. Department prefixes are aligned with the district course catalog and may differ from the LMS display category.

| Course code | Catalog title | Credit type | Catalog source |
|---|---|---|---|
| ART-290 | Studio Foundations for Educators | professional learning | pd-course-catalog.csv |
| ART-295 | Visual Literacy in Classroom Practice | professional learning | pd-course-catalog.csv |
| ART-300 | Arts Integration Seminar | professional learning | pd-course-catalog.csv |
| ART-301 | Museum-Based Learning Methods | professional learning | pd-course-catalog.csv |
| ART-302 | Digital Portfolio Assessment | professional learning | pd-course-catalog.csv |
| ART-303 | Community Arts Collaboration | professional learning | pd-course-catalog.csv |
| ART-304 | Classroom Critique Protocols | professional learning | pd-course-catalog.csv |
| ART-305 | Advanced Studio Pedagogy | professional learning | pd-course-catalog.csv |
| ART-306 | Inclusive Visual Arts Instruction | professional learning | pd-course-catalog.csv |
| ART-307 | Arts Standards Alignment | professional learning | pd-course-catalog.csv |
| ART-308 | Interdisciplinary Design Workshop | professional learning | pd-course-catalog.csv |
| ART-309 | Assessment Rubrics for Art Courses | professional learning | pd-course-catalog.csv |
| ART-310 | Exhibition Planning for Schools | professional learning | pd-course-catalog.csv |
| ART-311 | Media Arts Curriculum Lab | professional learning | pd-course-catalog.csv |
| ART-312 | Creative Process Documentation | professional learning | pd-course-catalog.csv |
| ART-315 | Capstone Studio Facilitation | professional learning | pd-course-catalog.csv |

## Completion calendar values

Completion dates are normalized during import so that transcript packets, certificate PDFs, and HR audit summaries use the same long-form date string. The following dates appear in the current reconciliation calendar for January 2027 completions.

| Completion date | Term window | Import batch | Calendar status |
|---|---|---|---|
| January 2, 2027 | Winter professional learning | batch-jan-a | accepted |
| January 3, 2027 | Winter professional learning | batch-jan-a | accepted |
| January 4, 2027 | Winter professional learning | batch-jan-a | accepted |
| January 5, 2027 | Winter professional learning | batch-jan-a | accepted |
| January 6, 2027 | Winter professional learning | batch-jan-a | accepted |
| January 7, 2027 | Winter professional learning | batch-jan-a | accepted |
| January 8, 2027 | Winter professional learning | batch-jan-a | accepted |
| January 9, 2027 | Winter professional learning | batch-jan-b | accepted |
| January 10, 2027 | Winter professional learning | batch-jan-b | accepted |
| January 11, 2027 | Winter professional learning | batch-jan-b | accepted |
| January 12, 2027 | Winter professional learning | batch-jan-b | accepted |
| January 13, 2027 | Winter professional learning | batch-jan-b | accepted |
| January 14, 2027 | Winter professional learning | batch-jan-b | accepted |
| January 15, 2027 | Winter professional learning | batch-jan-b | accepted |
| January 16, 2027 | Winter professional learning | batch-jan-b | accepted |
| January 17, 2027 | Winter professional learning | batch-jan-b | accepted |

## Import validation notes

The reconciliation process treats the four registry dimensions independently. A valid transcript row must contain one active training-record identifier, one staff transcript key, one catalog course code, and one accepted completion date. Rows with inactive identifiers are routed to `reports/transcript-exceptions.md` for manual review by the Professional Learning Office.

Duplicate detection is based on the tuple of training record ID, staff transcript key, course code, and completion date. The import does not infer equivalence between adjacent course numbers or neighboring staff slots. For example, a completion under `ART-304` is not merged with a completion under `ART-305`, and a roster key ending in `-14` is not treated as interchangeable with a roster key ending in `-15`.

## Archive manifest

Quarterly archive packets include the registry files, source CSV exports, and generated exception reports. The archive manifest records the checksum of each file and the date the packet was sealed. Historical packets remain available for audit comparison but are not edited after sealing.

| Artifact | Description | Retention |
|---|---|---|
| registry/training-record-index.md | Canonical training-record identifiers | 7 years |
| registry/staff-building7-roster.md | Building 7 staff transcript keys | 7 years |
| registry/course-code-crosswalk.md | Professional learning course catalog codes | 7 years |
| registry/completion-calendar.md | Accepted completion date strings | 7 years |
| reports/transcript-exceptions.md | Import exceptions and duplicate review notes | 7 years |
