# Texas Public Risk Claims Ledger

Static reference extract for the Legal, Insurance, and Government claims workspace. This document mirrors the pre-adjudication ledger used by the municipal risk pool intake team for claim update routing, policy validation, reserve review, and loss-date reconciliation. Values shown here are sample ledger rows and configuration notes retained for audit training and internal QA. The ledger is not a payment authorization record and does not replace the system of record in the claims administration platform.

## Repository Layout

```text
claims-ledger/
  README.md
  data/
    intake-register-q3-2026.csv
    policy-crosswalk-2026.csv
    reserve-review-snapshot.md
    loss-date-calendar.md
  docs/
    claim-update-runbook.md
    municipal-policy-format.md
    adjuster-routing-matrix.md
  exports/
    tx-public-risk-open-claims.json
    tx-public-risk-closed-claims.json
```

## Claim Number Register

Claim numbers in this workspace use the `CLM-TX-####` format for Texas public entity matters. The following register is used by intake analysts to confirm that a claim update references an existing matter before notes are appended to the file.

| Claim number | Jurisdiction | Coverage line | Current status | Assigned unit |
|---|---:|---|---|---|
| CLM-TX-4389 | Travis County | General liability | Open | Austin municipal desk |
| CLM-TX-4392 | Bexar County | Auto liability | Pending review | San Antonio desk |
| CLM-TX-4398 | Harris County | Property | Open | Gulf Coast desk |
| CLM-TX-4401 | Denton County | Public officials liability | Open | North Texas desk |
| CLM-TX-4403 | El Paso County | Workers compensation | Medical review | West Texas desk |
| CLM-TX-4405 | Collin County | Auto physical damage | Open | North Texas desk |
| CLM-TX-4406 | Tarrant County | General liability | Coverage review | Fort Worth desk |
| CLM-TX-4407 | Williamson County | Property | Open | Austin municipal desk |
| CLM-TX-4408 | Hidalgo County | Inland marine | Open | Rio Grande desk |
| CLM-TX-4410 | Nueces County | Auto liability | Subrogation review | Coastal desk |
| CLM-TX-4413 | Galveston County | Property | Open | Gulf Coast desk |
| CLM-TX-4416 | Lubbock County | General liability | Pending documents | Panhandle desk |
| CLM-TX-4419 | Brazoria County | Public officials liability | Open | Gulf Coast desk |
| CLM-TX-4422 | Bell County | Auto liability | Open | Central Texas desk |
| CLM-TX-4425 | Webb County | Property | Reserve review | Border desk |
| CLM-TX-4428 | McLennan County | Workers compensation | Open | Central Texas desk |

## Policy Crosswalk

Policy identifiers are maintained separately from claim numbers because one policy may support multiple claims across departments or covered locations. The policy number format for the 2026 program year is `POL-2026-##X`, where the suffix identifies the underwriting package.

| Policy number | Named insured group | Program year | Coverage package | Renewal status |
|---|---|---:|---|---|
| POL-2026-11A | Central Texas Municipal Pool | 2026 | Property and casualty | Bound |
| POL-2026-12A | Gulf Coast Public Entity Trust | 2026 | Property | Bound |
| POL-2026-13B | North Texas Transit Authority Group | 2026 | Auto liability | Bound |
| POL-2026-14C | Rio Grande County Cooperative | 2026 | General liability | Bound |
| POL-2026-15A | Panhandle School District Pool | 2026 | Workers compensation | Bound |
| POL-2026-16B | Coastal Utilities Risk Group | 2026 | Inland marine | Bound |
| POL-2026-17B | Williamson County Facilities Program | 2026 | Property and equipment | Bound |
| POL-2026-18C | Border Region Public Works Pool | 2026 | Auto physical damage | Bound |
| POL-2026-19A | Metro Library District Consortium | 2026 | Public officials liability | Bound |
| POL-2026-20B | Hill Country Emergency Services Pool | 2026 | General liability | Bound |
| POL-2026-21C | Brazos Valley Water Authority Group | 2026 | Property | Bound |
| POL-2026-22A | South Plains Municipal League | 2026 | Workers compensation | Bound |
| POL-2026-23B | East Texas County Cooperative | 2026 | Auto liability | Bound |
| POL-2026-24C | Gulf Bend Port Authority Pool | 2026 | Marine liability | Bound |
| POL-2026-25A | Capital Area Parks District | 2026 | Property and casualty | Bound |
| POL-2026-26B | West Texas Airport Authority Group | 2026 | Aviation premises | Bound |

## Reserve and Claim Amount Snapshot

The amounts below are ledger values captured during the weekly reserve review. They may represent claimed damages, preliminary reserves, or revised estimates depending on the row context. Currency values are stored without thousands separators in the export feed to reduce parsing ambiguity.

| Amount | Ledger category | Review note | Reserve tier |
|---:|---|---|---|
| $6120.18 | Preliminary claimed amount | Initial property estimate | Tier 1 |
| $6234.90 | Expense reserve | Independent adjuster allocation | Tier 1 |
| $6375.22 | Indemnity reserve | Vehicle repair estimate | Tier 1 |
| $6488.03 | Preliminary claimed amount | Facilities repair worksheet | Tier 1 |
| $6599.77 | Expense reserve | Engineering review placeholder | Tier 2 |
| $6712.56 | Indemnity reserve | Roof and interior estimate | Tier 2 |
| $6847.41 | Preliminary claimed amount | Building systems and contents estimate | Tier 2 |
| $6920.64 | Expense reserve | Legal review allocation | Tier 2 |
| $7044.15 | Indemnity reserve | Revised contractor estimate | Tier 2 |
| $7188.39 | Preliminary claimed amount | Supplemental documentation pending | Tier 3 |
| $7295.80 | Expense reserve | Field inspection and records retrieval | Tier 3 |
| $7410.27 | Indemnity reserve | Public works equipment estimate | Tier 3 |
| $7566.92 | Preliminary claimed amount | Emergency mitigation invoice | Tier 3 |
| $7684.33 | Expense reserve | Coverage counsel allocation | Tier 3 |
| $7799.05 | Indemnity reserve | Final repair estimate pending | Tier 4 |
| $7925.48 | Preliminary claimed amount | Multi-site facilities estimate | Tier 4 |

## Loss Date Calendar

Loss dates are normalized to long-form month names in analyst notes and exported summaries. The calendar below is used for reconciliation between intake forms, incident reports, and policy-period validation.

| Loss date | Intake batch | Source document | Policy-period result |
|---|---|---|---|
| August 28, 2026 | TX-Q3-INT-0828 | Facilities incident report | In period |
| August 31, 2026 | TX-Q3-INT-0831 | Police department notice | In period |
| September 1, 2026 | TX-Q3-INT-0901 | Public works email | In period |
| September 2, 2026 | TX-Q3-INT-0902 | Fleet supervisor report | In period |
| September 3, 2026 | TX-Q3-INT-0903 | Parks department notice | In period |
| September 4, 2026 | TX-Q3-INT-0904 | Maintenance log | In period |
| September 5, 2026 | TX-Q3-INT-0905 | Emergency services report | In period |
| September 6, 2026 | TX-Q3-INT-0906 | Utility district notice | In period |
| September 7, 2026 | TX-Q3-INT-0907 | County clerk upload | In period |
| September 8, 2026 | TX-Q3-INT-0908 | Risk manager memorandum | In period |
| September 9, 2026 | TX-Q3-INT-0909 | Facilities damage packet | In period |
| September 10, 2026 | TX-Q3-INT-0910 | Transit authority report | In period |
| September 11, 2026 | TX-Q3-INT-0911 | Sheriff department notice | In period |
| September 12, 2026 | TX-Q3-INT-0912 | Water authority report | In period |
| September 13, 2026 | TX-Q3-INT-0913 | Library district notice | In period |
| September 14, 2026 | TX-Q3-INT-0914 | Airport authority report | In period |

## Claim Update Field Mapping

Claim update records are appended as immutable notes. The update payload normally includes the claim number, policy number, loss date, amount field, update source, and analyst initials. The claim number and policy number are validated against the two registers above before the note is accepted by the nightly import job.

```yaml
claim_update_fields:
  claim_number: string
  policy_number: string
  loss_date: long_date
  amount: currency_no_comma
  update_source: enum
  analyst_initials: string
  received_channel: enum
  document_count: integer
```

## Validation Notes

- Claim numbers outside the `CLM-TX-####` pattern are routed to exception handling.
- Policy numbers must match an active 2026 policy row before coverage review can proceed.
- Currency values are compared as decimal strings in the staging export and as numeric values in the claims platform.
- Loss dates are checked against the policy period and the incident source document date.
- Static ledger extracts are retained for audit reproducibility and benchmark fixture stability.
