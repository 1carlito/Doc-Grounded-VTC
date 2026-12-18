# Clinic Billing Reference Pack

Static reference for the outpatient billing support workspace used by front-desk, revenue-cycle, and care-coordination staff. The material below mirrors the identifiers, code lists, and terminology that appear in the billing sandbox, eligibility notes, and orthopedic scheduling extracts. Values are retained as literal examples for lookup training, reconciliation drills, and claim-routing validation.

## Member Identifier Sample Set

Member identifiers in the Texas commercial and exchange queues use the `MBR-TX-#####` pattern. The following sample set is used in eligibility matching exercises and payer-response fixtures.

| Member ID | Coverage lane | Notes |
|---|---|---|
| MBR-TX-65001 | commercial | active sample |
| MBR-TX-65002 | commercial | dependent sample |
| MBR-TX-65003 | exchange | renewal sample |
| MBR-TX-65004 | exchange | address review |
| MBR-TX-65005 | commercial | coordination review |
| MBR-TX-65006 | commercial | deductible fixture |
| MBR-TX-65007 | exchange | copay fixture |
| MBR-TX-65008 | commercial | referral fixture |
| MBR-TX-65009 | exchange | orthopedic billing fixture |
| MBR-TX-65010 | commercial | secondary payer fixture |
| MBR-TX-65011 | exchange | inactive-date fixture |
| MBR-TX-65012 | commercial | subscriber mismatch fixture |
| MBR-TX-65013 | exchange | pharmacy carveout fixture |
| MBR-TX-65014 | commercial | prior-year fixture |
| MBR-TX-65015 | exchange | family-plan fixture |
| MBR-TX-65016 | commercial | COB fixture |

## Medical Record Number Sample Set

The EHR training tenant stores compact medical record numbers in the `EHR-###-##` format. These examples are not production patient records and are used only for billing-call simulations.

| Medical record number | Chart area | Billing status |
|---|---|---|
| EHR-119-61 | orthopedics | open balance |
| EHR-119-62 | orthopedics | estimate pending |
| EHR-119-63 | primary care | claim posted |
| EHR-119-64 | primary care | statement hold |
| EHR-119-65 | orthopedics | coding review |
| EHR-119-66 | imaging | authorization review |
| EHR-119-67 | orthopedics | denial queue |
| EHR-119-68 | therapy | payment plan |
| EHR-119-69 | orthopedics | refund review |
| EHR-119-70 | primary care | eligibility mismatch |
| EHR-119-71 | orthopedics | charge correction |
| EHR-119-72 | imaging | payer audit |
| EHR-119-73 | orthopedics | estimate complete |
| EHR-119-74 | therapy | visit cap review |
| EHR-119-75 | orthopedics | coding complete |
| EHR-119-77 | orthopedics | claim follow-up |

## Claim Number Reference Table

Claim numbers in the medical billing queue use the `CLM-MED-####` convention. The table is used by the claim-status parser and by manual reconciliation worksheets.

| Claim number | Queue | Current disposition |
|---|---|---|
| CLM-MED-8831 | medical | accepted |
| CLM-MED-8832 | medical | payer pending |
| CLM-MED-8833 | medical | coding edit |
| CLM-MED-8834 | medical | rejected |
| CLM-MED-8835 | medical | corrected claim |
| CLM-MED-8836 | medical | appeal draft |
| CLM-MED-8837 | medical | payment posted |
| CLM-MED-8838 | medical | denial review |
| CLM-MED-8839 | medical | attachment requested |
| CLM-MED-8840 | medical | secondary billing |
| CLM-MED-8841 | medical | timely filing review |
| CLM-MED-8842 | medical | orthopedic follow-up |
| CLM-MED-8843 | medical | remittance pending |
| CLM-MED-8844 | medical | patient responsibility |
| CLM-MED-8845 | medical | payer call logged |
| CLM-MED-8846 | medical | closed sample |

## Prior Authorization Identifier Set

Orthopedic prior authorization identifiers use the `PA-ORTHO-####` pattern. These values appear in authorization-response fixtures and payer portal screenshots stored in the training repository.

| Prior authorization ID | Specialty | Status label |
|---|---|---|
| PA-ORTHO-1171 | orthopedics | submitted |
| PA-ORTHO-1172 | orthopedics | clinical review |
| PA-ORTHO-1173 | orthopedics | approved |
| PA-ORTHO-1174 | orthopedics | denied |
| PA-ORTHO-1175 | orthopedics | peer review |
| PA-ORTHO-1176 | orthopedics | expired |
| PA-ORTHO-1177 | orthopedics | extension requested |
| PA-ORTHO-1178 | orthopedics | duplicate check |
| PA-ORTHO-1179 | orthopedics | documentation pending |
| PA-ORTHO-1180 | orthopedics | injection series review |
| PA-ORTHO-1181 | orthopedics | payer callback |
| PA-ORTHO-1182 | orthopedics | medical necessity review |
| PA-ORTHO-1183 | orthopedics | benefit exception |
| PA-ORTHO-1184 | orthopedics | closed approved |
| PA-ORTHO-1185 | orthopedics | closed denied |
| PA-ORTHO-1186 | orthopedics | archived sample |

## Appointment Identifier Set

Appointment identifiers in the scheduling export use the `APT-####-###` format. Billing staff use these values to connect encounter charges, visit notes, and patient statements.

| Appointment ID | Department | Encounter type |
|---|---|---|
| APT-0426-887 | orthopedics | follow-up |
| APT-0426-888 | orthopedics | new patient |
| APT-0426-889 | imaging | x-ray |
| APT-0426-890 | therapy | evaluation |
| APT-0426-891 | orthopedics | injection consult |
| APT-0426-892 | primary care | office visit |
| APT-0426-893 | orthopedics | post-op check |
| APT-0426-894 | imaging | ultrasound |
| APT-0426-895 | orthopedics | brace fitting |
| APT-0426-896 | therapy | recheck |
| APT-0426-897 | orthopedics | procedure visit |
| APT-0426-898 | primary care | medication review |
| APT-0426-899 | orthopedics | preauth consult |
| APT-0426-900 | imaging | MRI review |
| APT-0426-901 | orthopedics | injection series |
| APT-0426-902 | orthopedics | billing-linked visit |

## Procedure Code Crosswalk

Procedure codes are represented with a `CPT-#####` prefix in this workspace to avoid ambiguity in mixed billing and clinical notes. The descriptions are abbreviated for training use.

| Procedure code | Short description | Billing category |
|---|---|---|
| CPT-99201 | office visit, new patient, level 1 | evaluation and management |
| CPT-99202 | office visit, new patient, level 2 | evaluation and management |
| CPT-99203 | office visit, new patient, level 3 | evaluation and management |
| CPT-99204 | office visit, new patient, level 4 | evaluation and management |
| CPT-99205 | office visit, new patient, level 5 | evaluation and management |
| CPT-99211 | office visit, established patient, level 1 | evaluation and management |
| CPT-99212 | office visit, established patient, level 2 | evaluation and management |
| CPT-99213 | office visit, established patient, level 3 | evaluation and management |
| CPT-99214 | office visit, established patient, level 4 | evaluation and management |
| CPT-99215 | office visit, established patient, level 5 | evaluation and management |
| CPT-20610 | major joint injection or aspiration | procedure |
| CPT-20611 | major joint injection with ultrasound guidance | procedure |
| CPT-73560 | knee x-ray, one or two views | imaging |
| CPT-73562 | knee x-ray, three views | imaging |
| CPT-97110 | therapeutic exercises | therapy |
| CPT-97140 | manual therapy techniques | therapy |

## Medication Dose Examples

Dose strings are stored exactly as displayed in payer notes and medication administration records. Decimal formatting is preserved for audit comparisons.

| Dose | Context | Unit family |
|---|---|---|
| 12.5 mg | oral medication sample | milligram |
| 15 mg | oral medication sample | milligram |
| 18.75 mg | titration sample | milligram |
| 20 mg | oral medication sample | milligram |
| 22.5 mg | titration sample | milligram |
| 25 mg | oral medication sample | milligram |
| 30 mg | oral medication sample | milligram |
| 32.5 mg | titration sample | milligram |
| 35 mg | oral medication sample | milligram |
| 37.5 mg | orthopedic medication note | milligram |
| 40 mg | injection medication sample | milligram |
| 45 mg | injection medication sample | milligram |
| 50 mg | injection medication sample | milligram |
| 60 mg | injection medication sample | milligram |
| 75 mg | injection medication sample | milligram |
| 100 mg | injection medication sample | milligram |

## Orthopedic Procedure Term Glossary

The following domain terms appear in orthopedic scheduling, authorization, and billing notes. Terms are lowercase because the source exports normalize procedure descriptions before indexing.

| Procedure term | Typical source | Billing relevance |
|---|---|---|
| corticosteroid injection | orthopedic note | medication and procedure charge |
| hyaluronic acid injection | authorization note | product and procedure review |
| platelet rich plasma injection | self-pay estimate | noncovered service review |
| trigger point injection | pain note | procedure charge review |
| joint aspiration | orthopedic note | procedure charge review |
| knee arthrocentesis | orthopedic note | procedure charge review |
| ultrasound guided injection | imaging-assisted note | modifier review |
| viscosupplementation injection | authorization note | medical necessity review |
| intra articular injection | orthopedic note | site documentation review |
| bursa injection | orthopedic note | procedure charge review |
| tendon sheath injection | orthopedic note | procedure charge review |
| epidural steroid injection | pain management note | authorization review |
| nerve block injection | pain management note | authorization review |
| synovial fluid analysis | laboratory note | lab charge review |
| orthopedic brace fitting | durable medical equipment note | DME billing review |
| physical therapy evaluation | therapy note | visit cap review |

## Reconciliation Notes

Identifiers in this document are intentionally dense and similar. Billing-call transcripts, payer portal exports, and EHR screenshots may contain member identifiers, medical record numbers, claim numbers, prior authorization identifiers, appointment identifiers, procedure codes, medication doses, and orthopedic procedure terms in the same paragraph. Matching logic should preserve punctuation, numeric grouping, and spacing exactly as shown in the reference tables.
