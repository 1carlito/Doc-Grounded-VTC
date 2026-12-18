# CareBridge Prior Authorization Workspace

This repository contains static reference material, intake fixtures, and payer-facing templates used by the healthcare administration team for insurance preauthorization review. The workspace is organized around member eligibility, procedure-code validation, estimated patient responsibility, and supporting clinical documentation. Files in this repository are examples and operational references; production submissions are handled through the clearinghouse portal and the EHR integration layer.

## Repository layout

The `claims/prior-auth/` directory stores normalized JSON payloads exported from the intake queue. Adjacent folders contain payer attachments, denial templates, and audit snapshots.

```text
claims/
  prior-auth/
    member_8276.json
    member_8281.json
    member_8288.json
    member_8290.json
    member_8294.json
    member_8299.json
    member_8301.json
    member_8302.json
    member_8306.json
    member_8310.json
    member_8314.json
    member_8319.json
    member_8322.json
    member_8327.json
    member_8331.json
    member_8338.json
  prior_authorizations/
    member_8276.json
    member_8281.json
    member_8288.json
    member_8290.json
  attachments/
    neuro_notes_8302.pdf
    payer_fax_cover_8302.pdf
  audit/
    intake_snapshot_2024-05-17.csv
```

Canonical intake fixture paths used in regression checks:

| Fixture path | Intake lane | Notes |
|---|---:|---|
| claims/prior-auth/member_8276.json | commercial | routine office visit |
| claims/prior-auth/member_8281.json | commercial | medication review |
| claims/prior-auth/member_8288.json | exchange | specialist consult |
| claims/prior-auth/member_8290.json | medicare-advantage | imaging follow-up |
| claims/prior-auth/member_8294.json | commercial | therapy extension |
| claims/prior-auth/member_8299.json | medicaid | durable medical equipment |
| claims/prior-auth/member_8301.json | commercial | neurology review |
| claims/prior-auth/member_8302.json | commercial | injectable procedure review |
| claims/prior-auth/member_8306.json | exchange | pain management review |
| claims/prior-auth/member_8310.json | medicare-advantage | post-discharge visit |
| claims/prior-auth/member_8314.json | commercial | dermatology procedure |
| claims/prior-auth/member_8319.json | medicaid | behavioral health visit |
| claims/prior-auth/member_8322.json | commercial | infusion review |
| claims/prior-auth/member_8327.json | exchange | orthopedic consult |
| claims/prior-auth/member_8331.json | commercial | cardiology follow-up |
| claims/prior-auth/member_8338.json | medicare-advantage | pulmonary review |

## Member identifier reference set

The following member identifiers appear in sandbox payer responses and intake fixtures. They are formatted as payer-facing member IDs and are not medical record numbers.

| Member ID | Payer segment | Eligibility status | Coordination note |
|---|---|---|---|
| M-0884172 | commercial | active | primary coverage verified |
| M-0884180 | commercial | active | no COB record |
| M-0884186 | exchange | active | deductible applies |
| M-0884191 | medicare-advantage | active | referral on file |
| M-0884198 | commercial | active | specialist tier two |
| M-0884203 | medicaid | active | state plan active |
| M-0884209 | commercial | active | PCP attribution current |
| M-0884213 | exchange | active | premium grace not present |
| M-0884217 | commercial | active | prior authorization required |
| M-0884224 | medicare-advantage | active | network exception absent |
| M-0884230 | commercial | active | accumulator current |
| M-0884236 | medicaid | active | managed care plan current |
| M-0884241 | commercial | active | benefit year current |
| M-0884248 | exchange | active | cost share pending estimate |
| M-0884255 | commercial | active | referral not required |
| M-0884262 | medicare-advantage | active | authorization portal enabled |

## Procedure code catalog

Procedure codes are stored with a `CPT-` prefix in the intake payload to avoid ambiguity with internal service-line codes. The payer submission layer removes the prefix only when required by a specific trading partner.

| Procedure code | Service family | Typical review type | Documentation packet |
|---|---|---|---|
| CPT-99203 | evaluation-management | new patient office visit | office note |
| CPT-99204 | evaluation-management | new patient office visit | office note |
| CPT-99205 | evaluation-management | new patient office visit | office note |
| CPT-99211 | evaluation-management | established patient minimal | office note |
| CPT-99212 | evaluation-management | established patient problem focused | office note |
| CPT-99213 | evaluation-management | established patient expanded | office note |
| CPT-99214 | evaluation-management | established patient moderate | office note and plan |
| CPT-99215 | evaluation-management | established patient high complexity | office note and plan |
| CPT-96372 | injection-administration | therapeutic injection | medication order |
| CPT-64612 | chemodenervation | facial muscle injection | neurology note |
| CPT-64615 | chemodenervation | chronic migraine protocol | neurology note |
| CPT-20552 | trigger-point | one or two muscles | procedure note |
| CPT-20553 | trigger-point | three or more muscles | procedure note |
| CPT-J0585 | drug-supply | onabotulinumtoxinA unit billing | drug invoice |
| CPT-J0587 | drug-supply | rimabotulinumtoxinB unit billing | drug invoice |
| CPT-J0588 | drug-supply | incobotulinumtoxinA unit billing | drug invoice |

## Authorized unit bands

Unit counts are represented as plain text in payer correspondence because several portals return the value as a display string rather than a numeric field. The intake normalizer preserves the display value for audit comparison.

| Authorized units | Common use | Review cadence |
|---:|---|---|
| 4 units | limited diagnostic supply | single encounter |
| 6 units | short therapy trial | single encounter |
| 8 units | minor procedure allowance | single encounter |
| 10 units | starter medication allowance | thirty days |
| 12 units | standard low-dose allowance | thirty days |
| 16 units | moderate therapy allowance | thirty days |
| 18 units | extended therapy allowance | forty-five days |
| 20 units | procedure bundle allowance | sixty days |
| 24 units | injectable procedure allowance | ninety days |
| 28 units | expanded procedure allowance | ninety days |
| 30 units | recurring medication allowance | ninety days |
| 36 units | high-frequency therapy allowance | ninety days |
| 40 units | quarterly supply allowance | one hundred twenty days |
| 48 units | complex procedure allowance | one hundred twenty days |
| 60 units | specialty medication allowance | six months |
| 72 units | annualized therapy allowance | twelve months |

## Estimated cost examples

Estimated cost values are generated by the benefits estimator using contracted rate, remaining deductible, coinsurance, and copay rules. These examples are retained for comparison against payer portal screenshots.

| Estimated cost | Contract basis | Patient responsibility driver |
|---:|---|---|
| $118.40 | office visit schedule | copay only |
| $142.75 | office visit schedule | deductible remaining |
| $156.20 | specialist schedule | coinsurance |
| $173.88 | specialist schedule | deductible remaining |
| $189.05 | procedure schedule | copay plus coinsurance |
| $204.16 | procedure schedule | deductible remaining |
| $219.44 | injectable schedule | coinsurance |
| $238.90 | injectable schedule | deductible remaining |
| $265.32 | injectable schedule | deductible plus coinsurance |
| $281.67 | injectable schedule | coinsurance |
| $304.10 | specialty schedule | deductible remaining |
| $326.55 | specialty schedule | coinsurance |
| $349.99 | specialty schedule | deductible plus coinsurance |
| $372.48 | facility schedule | coinsurance |
| $418.25 | facility schedule | deductible remaining |
| $462.80 | facility schedule | out-of-pocket accumulator |

## Requested medication and procedure terminology

The intake team uses normalized clinical terms for payer forms while preserving the provider’s original order text in the attachment packet. Terms below are accepted by the preauthorization template renderer.

| Normalized term | Category | Typical supporting documentation |
|---|---|---|
| corticosteroid injection | injectable procedure | procedure note and diagnosis |
| hyaluronic acid injection | injectable procedure | imaging and conservative therapy history |
| trigger point injection | injectable procedure | pain assessment and exam findings |
| botulinum toxin injection | injectable procedure | neurology note and prior therapy history |
| occipital nerve block | pain procedure | headache history and exam findings |
| epidural steroid injection | pain procedure | imaging and conservative therapy history |
| facet joint injection | pain procedure | imaging and pain assessment |
| radiofrequency ablation | pain procedure | diagnostic block results |
| viscosupplementation injection | injectable procedure | osteoarthritis documentation |
| iron infusion | infusion therapy | lab results and medication history |
| immunoglobulin infusion | infusion therapy | diagnosis confirmation and lab results |
| biologic infusion | infusion therapy | specialist note and prior therapy history |
| wound debridement | surgical procedure | wound measurements and photographs |
| sleep study | diagnostic service | sleep questionnaire and clinical note |
| cardiac stress test | diagnostic service | cardiology note and symptoms |
| durable medical equipment fitting | equipment service | prescription and medical necessity note |

## Intake payload fields

Each prior authorization JSON fixture follows the same top-level structure. Optional fields are omitted rather than set to null unless the payer requires an explicit empty value.

```json
{
  "member_id": "M-0884217",
  "procedure_code": "CPT-99214",
  "requested_service": "botulinum toxin injection",
  "authorized_units": "24 units",
  "estimated_cost": "$265.32",
  "payer_channel": "commercial",
  "form_path": "claims/prior-auth/member_8302.json"
}
```

## Validation notes

The fixture validator checks that member identifiers match the `M-0000000` pattern, procedure codes use the repository prefix convention, unit values include the `units` suffix, and estimated costs include two decimal places. Clinical terminology is compared against the normalized term table before a payer-specific form is rendered. File paths are resolved relative to the repository root and must remain under `claims/prior-auth/` for intake regression tests.
