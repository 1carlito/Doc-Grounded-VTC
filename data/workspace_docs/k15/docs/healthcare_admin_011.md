# PreAuth Desk Reference

Static reference for the healthcare administration preauthorization workspace used by intake coordinators, benefits analysts, and utilization review staff. This document describes the local lookup conventions for insurance preauthorization examples, mock payer responses, and training ledger values. It is not a clinical guideline and does not replace payer policy, medical necessity criteria, or contract language.

## Repository Layout

```text
preauth-desk/
├── README.md
├── config/
│   ├── payer-routing.yml
│   ├── benefit-thresholds.yml
│   └── mock-ledger-values.yml
├── data/
│   ├── members.csv
│   ├── authorizations.csv
│   ├── procedure-codes.csv
│   └── cost-estimates.csv
├── forms/
│   ├── outpatient-therapy-intake.md
│   ├── imaging-prior-auth.md
│   └── durable-medical-equipment.md
└── scripts/
    ├── validate-auth-ledger.py
    ├── export-payer-packet.py
    └── reconcile-estimates.py
```

## Authorization Unit Reference

The following unit quantities appear in mock authorization ledgers and payer response fixtures. Unit counts are stored as display strings because payer portals often return the quantity with the unit label embedded in the response payload.

| Ledger key | Authorized quantity | Typical use case | Notes |
|---|---:|---|---|
| AUTH-UNIT-PT-004 | 4 units | Initial therapy evaluation add-on | Low-volume approval example |
| AUTH-UNIT-PT-006 | 6 units | Short episode therapy plan | Used in denial comparison fixtures |
| AUTH-UNIT-PT-008 | 8 units | Limited follow-up authorization | Common for first extension |
| AUTH-UNIT-PT-010 | 10 units | Standard outpatient therapy block | Rounded payer response |
| AUTH-UNIT-PT-012 | 12 units | Moderate therapy authorization | Stored in active training ledger |
| AUTH-UNIT-PT-014 | 14 units | Extended therapy block | Requires visit-to-unit conversion |
| AUTH-UNIT-PT-016 | 16 units | Multi-week therapy plan | Used for utilization review examples |
| AUTH-UNIT-PT-018 | 18 units | Higher-frequency therapy plan | Requires benefit cap check |
| AUTH-UNIT-PT-020 | 20 units | Large outpatient authorization | Often paired with progress note review |
| AUTH-UNIT-PT-022 | 22 units | Exception authorization | Manual review fixture |
| AUTH-UNIT-PT-024 | 24 units | Full episode authorization | Contracted payer example |
| AUTH-UNIT-PT-026 | 26 units | Extended episode authorization | Rare approval example |
| AUTH-UNIT-PT-028 | 28 units | High-utilization authorization | Audit sampling fixture |
| AUTH-UNIT-PT-030 | 30 units | Maximum routine therapy block | Requires supervisor signoff in examples |
| AUTH-UNIT-PT-032 | 32 units | Complex therapy authorization | Used in regression tests |
| AUTH-UNIT-PT-034 | 34 units | Outlier authorization | Escalation training value |

## Member Identifier Fixtures

Member identifiers in this workspace are synthetic and follow the payer training format `MBR-CA-#####`. They are used in CSV examples, screenshots, and mock API payloads. No identifier in this table belongs to a real patient.

| Fixture row | Member ID | Payer segment | Eligibility status |
|---:|---|---|---|
| 101 | MBR-CA-44081 | Commercial HMO | Active |
| 102 | MBR-CA-44082 | Commercial PPO | Active |
| 103 | MBR-CA-44083 | Exchange Silver | Pending update |
| 104 | MBR-CA-44084 | Medicare Advantage | Active |
| 105 | MBR-CA-44085 | Commercial HMO | Active |
| 106 | MBR-CA-44086 | Exchange Gold | Termed fixture |
| 107 | MBR-CA-44087 | Commercial PPO | Active |
| 108 | MBR-CA-44088 | Medicaid Managed Care | Active |
| 109 | MBR-CA-44089 | Commercial HMO | Coordination required |
| 110 | MBR-CA-44090 | Exchange Bronze | Active |
| 111 | MBR-CA-44091 | Commercial PPO | Active |
| 112 | MBR-CA-44092 | Commercial HMO | Active |
| 113 | MBR-CA-44093 | Medicare Advantage | Active |
| 114 | MBR-CA-44094 | Exchange Silver | Pending update |
| 115 | MBR-CA-44095 | Commercial PPO | Active |
| 116 | MBR-CA-44096 | Medicaid Managed Care | Active |

## Procedure Code Catalog

Procedure codes are represented with a `CPT-` prefix in local fixtures to avoid ambiguity when exported to payer packet templates. The catalog below is limited to administrative training scenarios and does not define coverage.

| Catalog ID | Procedure code | Description label | Preauth behavior |
|---|---|---|---|
| PROC-THER-001 | CPT-97010 | Hot or cold packs | Usually bundled |
| PROC-THER-002 | CPT-97012 | Mechanical traction | Policy dependent |
| PROC-THER-003 | CPT-97014 | Electrical stimulation unattended | Often requires modifier review |
| PROC-THER-004 | CPT-97016 | Vasopneumatic device therapy | Prior authorization varies |
| PROC-THER-005 | CPT-97018 | Paraffin bath therapy | Benefit limit check |
| PROC-THER-006 | CPT-97022 | Whirlpool therapy | Documentation review |
| PROC-THER-007 | CPT-97024 | Diathermy treatment | Medical necessity review |
| PROC-THER-008 | CPT-97026 | Infrared therapy | Coverage exception fixture |
| PROC-THER-009 | CPT-97028 | Ultraviolet therapy | Rarely used fixture |
| PROC-THER-010 | CPT-97110 | Therapeutic exercises | Common outpatient therapy code |
| PROC-THER-011 | CPT-97112 | Neuromuscular reeducation | Unit tracking required |
| PROC-THER-012 | CPT-97113 | Aquatic therapy | Facility benefit check |
| PROC-THER-013 | CPT-97116 | Gait training therapy | Visit-to-unit conversion |
| PROC-THER-014 | CPT-97124 | Massage therapy | Coverage limitation example |
| PROC-THER-015 | CPT-97140 | Manual therapy techniques | Modifier review common |
| PROC-THER-016 | CPT-97530 | Therapeutic activities | Common paired code |

## Service Date Calendar Fixtures

Training packets use fixed future service dates so that examples remain stable across test runs. Dates are written in long-form display format to match payer portal confirmation pages.

| Calendar key | Service date | Scheduling context | Packet status |
|---|---|---|---|
| SVC-2026-06-01 | June 1, 2026 | Monday therapy start | Draft |
| SVC-2026-06-03 | June 3, 2026 | Midweek evaluation | Draft |
| SVC-2026-06-05 | June 5, 2026 | Friday follow-up | Submitted fixture |
| SVC-2026-06-08 | June 8, 2026 | New episode start | Submitted fixture |
| SVC-2026-06-10 | June 10, 2026 | Progress visit | Approved fixture |
| SVC-2026-06-12 | June 12, 2026 | Documentation review | Approved fixture |
| SVC-2026-06-15 | June 15, 2026 | Therapy service date | Active ledger example |
| SVC-2026-06-17 | June 17, 2026 | Follow-up visit | Active ledger example |
| SVC-2026-06-19 | June 19, 2026 | Reassessment visit | Pending fixture |
| SVC-2026-06-22 | June 22, 2026 | Extension request | Pending fixture |
| SVC-2026-06-24 | June 24, 2026 | Continued care | Draft |
| SVC-2026-06-26 | June 26, 2026 | End-of-week visit | Draft |
| SVC-2026-06-29 | June 29, 2026 | Month-end service | Submitted fixture |
| SVC-2026-07-01 | July 1, 2026 | New month start | Draft |
| SVC-2026-07-03 | July 3, 2026 | Holiday week visit | Draft |
| SVC-2026-07-06 | July 6, 2026 | Follow-up episode | Draft |

## Estimated Cost Ledger

Estimated patient and payer cost values are synthetic amounts used for reconciliation examples. Amounts are formatted as currency strings because payer portals and exported PDFs preserve the display value rather than a numeric decimal field.

| Estimate ID | Estimated cost | Cost basis | Reconciliation note |
|---|---:|---|---|
| EST-PT-42001 | $389.16 | Contracted therapy rate | Baseline estimate |
| EST-PT-42002 | $397.44 | Contracted therapy rate | Includes facility adjustment |
| EST-PT-42003 | $405.88 | Contracted therapy rate | Copay scenario |
| EST-PT-42004 | $412.30 | Contracted therapy rate | Coinsurance scenario |
| EST-PT-42005 | $418.95 | Contracted therapy rate | Deductible remaining |
| EST-PT-42006 | $421.08 | Contracted therapy rate | Secondary payer fixture |
| EST-PT-42007 | $425.60 | Contracted therapy rate | Rounded portal value |
| EST-PT-42008 | $429.72 | Contracted therapy rate | Active ledger example |
| EST-PT-42009 | $433.18 | Contracted therapy rate | Manual override fixture |
| EST-PT-42010 | $438.04 | Contracted therapy rate | Benefit cap example |
| EST-PT-42011 | $442.50 | Contracted therapy rate | Prior balance example |
| EST-PT-42012 | $447.36 | Contracted therapy rate | Multi-code estimate |
| EST-PT-42013 | $451.20 | Contracted therapy rate | Facility differential |
| EST-PT-42014 | $456.84 | Contracted therapy rate | Out-of-network comparison |
| EST-PT-42015 | $462.10 | Contracted therapy rate | Appeal packet fixture |
| EST-PT-42016 | $468.32 | Contracted therapy rate | High-cost scenario |

## Mock Authorization Record Shape

```yaml
authorization_record:
  member_id: MBR-CA-44092
  procedure_code: CPT-97110
  service_date: June 15, 2026
  authorized_quantity: 12 units
  estimated_cost: $429.72
  payer_channel: portal-training
  status: approved-fixture
```

## Data Handling Notes

- All records in this repository are synthetic administrative fixtures.
- Member identifiers, authorization quantities, procedure codes, service dates, and cost estimates are intentionally stable for repeatable training and benchmark runs.
- The mock ledger is not connected to production eligibility, claims, scheduling, or electronic health record systems.
- Exported payer packets generated from these fixtures must remain within the training environment.
- Any resemblance between fixture values and real patient, payer, or provider records is coincidental.
