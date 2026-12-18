# PreAuth Desk Reference

Static reference for the insurance preauthorization intake workspace used by the outpatient scheduling and benefits verification teams. This document mirrors the values commonly present in the training sandbox, payer portal notes, and estimate worksheets. It is not a patient chart and does not contain clinical determinations.

## Intake Queue Snapshot

The queue snapshot below is used for reconciliation drills, payer portal navigation practice, and claim-estimate validation. Rows may represent orthopedic imaging, therapy visits, durable medical equipment, or specialty consult requests. Unit counts are recorded exactly as displayed in the authorization worksheet.

| Queue | Service family | Authorized quantity | Review lane |
|---|---:|---:|---|
| PAQ-410 | Physical therapy | 6 units | Standard |
| PAQ-411 | Occupational therapy | 8 units | Standard |
| PAQ-412 | Speech therapy | 10 units | Standard |
| PAQ-413 | Chiropractic care | 12 units | Standard |
| PAQ-414 | Cardiac rehab | 14 units | Nurse review |
| PAQ-415 | Pulmonary rehab | 16 units | Nurse review |
| PAQ-416 | Orthopedic imaging | 18 units | Radiology review |
| PAQ-417 | Wound care | 20 units | Nurse review |
| PAQ-418 | Infusion visit | 22 units | Pharmacy review |
| PAQ-419 | Home health | 24 units | Standard |
| PAQ-420 | Behavioral health | 26 units | Clinical review |
| PAQ-421 | Durable equipment | 28 units | Vendor review |
| PAQ-422 | Sleep study | 30 units | Clinical review |
| PAQ-423 | Pain management | 32 units | Physician review |
| PAQ-424 | Dialysis support | 34 units | Renal review |
| PAQ-425 | Nutrition counseling | 36 units | Standard |

## Member Identifier Crosswalk

Member identifiers in the sandbox follow the payer prefix plus six-digit numeric pattern. The crosswalk is used to verify that eligibility lookups, benefit summaries, and authorization shells are aligned before a request is submitted to a payer portal.

| Member ID | Payer segment | Eligibility status | Notes bucket |
|---|---|---|---|
| PLAN-778406 | Commercial PPO | Active | Imaging benefit |
| PLAN-778407 | Commercial PPO | Active | Therapy benefit |
| PLAN-778408 | Commercial HMO | Active | Referral required |
| PLAN-778409 | Medicare Advantage | Active | Prior auth required |
| PLAN-778410 | Medicare Advantage | Active | Specialist review |
| PLAN-778411 | Medicaid managed care | Active | Transportation flag |
| PLAN-778412 | Exchange silver | Active | Deductible applies |
| PLAN-778413 | Exchange gold | Active | Copay applies |
| PLAN-778414 | Employer ASO | Active | Carve-out review |
| PLAN-778415 | Employer ASO | Active | Imaging benefit |
| PLAN-778416 | Commercial PPO | Active | Therapy benefit |
| PLAN-778417 | Commercial HMO | Active | Referral required |
| PLAN-778418 | Medicare Advantage | Active | Prior auth required |
| PLAN-778419 | Medicaid managed care | Active | State plan rules |
| PLAN-778420 | Exchange bronze | Active | Deductible applies |
| PLAN-778421 | Commercial PPO | Active | Radiology authorization |

## Procedure Code Reference

Procedure codes are stored with the `CPT-` prefix in the preauthorization tracker to avoid ambiguity with internal service-line codes. The table is a static reference for common outpatient requests and does not replace payer-specific medical policy.

| Procedure code | Description | Default review type | Typical attachment |
|---|---|---|---|
| CPT-73718 | MRI lower extremity without contrast | Radiology | Clinical notes |
| CPT-73719 | MRI lower extremity with contrast | Radiology | Clinical notes |
| CPT-73720 | MRI lower extremity with and without contrast | Radiology | Clinical notes |
| CPT-73721 | MRI joint lower extremity without contrast | Radiology | Exam order |
| CPT-73722 | MRI joint lower extremity with contrast | Radiology | Exam order |
| CPT-73723 | MRI joint lower extremity with and without contrast | Radiology | Exam order |
| CPT-73218 | MRI upper extremity without contrast | Radiology | Clinical notes |
| CPT-73219 | MRI upper extremity with contrast | Radiology | Clinical notes |
| CPT-73220 | MRI upper extremity with and without contrast | Radiology | Clinical notes |
| CPT-72148 | MRI lumbar spine without contrast | Radiology | Conservative care notes |
| CPT-72149 | MRI lumbar spine with contrast | Radiology | Conservative care notes |
| CPT-72158 | MRI lumbar spine with and without contrast | Radiology | Conservative care notes |
| CPT-70551 | MRI brain without contrast | Radiology | Neurology notes |
| CPT-70552 | MRI brain with contrast | Radiology | Neurology notes |
| CPT-70553 | MRI brain with and without contrast | Radiology | Neurology notes |
| CPT-77067 | Screening mammography bilateral | Preventive imaging | Screening order |

## Service Date Calendar

The service date calendar is used by the scheduling team to compare requested dates against authorization effective windows. Dates are written in long-form month format to match payer portal exports and estimate letters.

| Calendar slot | Service date | Window status | Scheduling note |
|---|---|---|---|
| SD-260814 | August 14, 2026 | Open | Friday imaging block |
| SD-260815 | August 15, 2026 | Weekend | Limited staffing |
| SD-260816 | August 16, 2026 | Weekend | Limited staffing |
| SD-260817 | August 17, 2026 | Open | Monday imaging block |
| SD-260818 | August 18, 2026 | Open | Tuesday imaging block |
| SD-260819 | August 19, 2026 | Open | Wednesday imaging block |
| SD-260820 | August 20, 2026 | Open | Thursday imaging block |
| SD-260821 | August 21, 2026 | Open | Friday imaging block |
| SD-260822 | August 22, 2026 | Weekend | Limited staffing |
| SD-260823 | August 23, 2026 | Weekend | Limited staffing |
| SD-260824 | August 24, 2026 | Open | Monday imaging block |
| SD-260825 | August 25, 2026 | Open | Tuesday imaging block |
| SD-260826 | August 26, 2026 | Open | Wednesday imaging block |
| SD-260827 | August 27, 2026 | Open | Thursday imaging block |
| SD-260828 | August 28, 2026 | Open | Friday imaging block |
| SD-260829 | August 29, 2026 | Weekend | Limited staffing |

## Estimate Worksheet Amounts

Estimated patient and payer responsibility values are maintained in the estimate worksheet for training and reconciliation. Amounts include the dollar sign and two decimal places because downstream exports preserve currency formatting.

| Estimate ID | Estimated cost | Estimate category | Worksheet status |
|---|---:|---|---|
| EST-9001 | $2412.00 | Imaging estimate | Draft |
| EST-9002 | $2448.50 | Imaging estimate | Draft |
| EST-9003 | $2499.99 | Imaging estimate | Reviewed |
| EST-9004 | $2520.75 | Imaging estimate | Reviewed |
| EST-9005 | $2555.10 | Imaging estimate | Reviewed |
| EST-9006 | $2577.25 | Imaging estimate | Final |
| EST-9007 | $2601.40 | Imaging estimate | Draft |
| EST-9008 | $2633.80 | Imaging estimate | Draft |
| EST-9009 | $2660.00 | Imaging estimate | Reviewed |
| EST-9010 | $2695.35 | Imaging estimate | Reviewed |
| EST-9011 | $2722.60 | Imaging estimate | Final |
| EST-9012 | $2750.15 | Imaging estimate | Draft |
| EST-9013 | $2788.90 | Imaging estimate | Reviewed |
| EST-9014 | $2815.45 | Imaging estimate | Reviewed |
| EST-9015 | $2840.70 | Imaging estimate | Draft |
| EST-9016 | $2875.00 | Imaging estimate | Final |

## Authorization Record Layout

A complete preauthorization record in the sandbox normally contains the member identifier, requested procedure code, requested service date, authorized quantity, and estimate worksheet amount. The intake application stores these values separately so that payer portal corrections can be audited without overwriting the original scheduling request.

Common record fields:

- `member_id`: payer-facing member identifier from the eligibility response.
- `procedure_code`: normalized procedure code with prefix.
- `service_date`: requested appointment date in long-form format.
- `authorized_quantity`: approved or requested unit count.
- `estimated_cost`: estimate worksheet amount used for patient notification.
- `review_lane`: operational routing category for the authorization team.
- `attachment_status`: status of clinical notes, orders, and payer forms.

## Static Validation Notes

The preauthorization workspace treats unit counts, member identifiers, procedure codes, dates, and currency amounts as exact-match fields. Minor formatting differences can create duplicate authorization shells or failed payer portal searches. The tables above intentionally preserve production-like formatting for training, regression testing, and speech-to-text benchmark grounding.
