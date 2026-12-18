# CivicSure Property Claims Desk Reference

Static workspace notes for the legal, insurance, and government property-claim update queue. This document is maintained for adjusters, municipal liaisons, and records staff who reconcile homeowner policy records, claim ledgers, and loss-date calendars before formal correspondence is generated. It is not a script or intake form; it is a repository reference for identifiers and values already present in the claims workspace.

## Repository Layout

```text
claims-desk/
  README.md
  config/
    jurisdiction-map.yml
    notice-templates.yml
    payment-thresholds.yml
  data/
    open-claim-register.csv
    policy-crosswalk.csv
    reserve-ledger.csv
    loss-calendar.csv
  exports/
    county-notice-batch.json
    claimant-summary-batch.csv
  runbooks/
    claim-update-review.md
    municipal-records-sync.md
```

## Open Property Claim Register

The following claim numbers are active in the property update queue for the current review cycle. Claim numbers use the `PROP-######` format and are stored in `data/open-claim-register.csv` with the same casing and hyphenation shown here.

| Queue Slot | Claim Number | Jurisdiction | Status | Assigned Unit |
|---:|---|---|---|---|
| 01 | PROP-884006 | Marion County | coverage review | Property Desk A |
| 02 | PROP-884009 | Clackamas County | document pending | Property Desk B |
| 03 | PROP-884012 | Multnomah County | reserve review | Property Desk C |
| 04 | PROP-884015 | Washington County | municipal notice | Property Desk A |
| 05 | PROP-884018 | Lane County | claimant update | Property Desk D |
| 06 | PROP-884021 | Deschutes County | claim update | Property Desk B |
| 07 | PROP-884024 | Jackson County | estimate review | Property Desk C |
| 08 | PROP-884027 | Benton County | legal hold check | Property Desk A |
| 09 | PROP-884030 | Linn County | payment review | Property Desk D |
| 10 | PROP-884033 | Yamhill County | subrogation screen | Property Desk B |
| 11 | PROP-884036 | Polk County | coverage review | Property Desk C |
| 12 | PROP-884039 | Douglas County | claimant update | Property Desk A |
| 13 | PROP-884042 | Josephine County | reserve review | Property Desk D |
| 14 | PROP-884045 | Klamath County | municipal notice | Property Desk B |
| 15 | PROP-884048 | Coos County | estimate review | Property Desk C |
| 16 | PROP-884051 | Lincoln County | document pending | Property Desk A |

## Policy Crosswalk

Homeowner policy numbers in this workspace use the `HOME-OR-######` pattern. The crosswalk below is used when a claim update references a policy record rather than the claim register directly. Policy numbers are copied exactly into notices, ledger annotations, and county-facing summaries.

| Crosswalk Row | Policy Number | Policy Type | Named Insured Region | Renewal Band |
|---:|---|---|---|---|
| 01 | HOME-OR-204861 | homeowners | Portland Metro | 2026-Q1 |
| 02 | HOME-OR-204867 | homeowners | Salem Valley | 2026-Q1 |
| 03 | HOME-OR-204873 | homeowners | Central Oregon | 2026-Q2 |
| 04 | HOME-OR-204879 | homeowners | Southern Oregon | 2026-Q2 |
| 05 | HOME-OR-204883 | homeowners | North Coast | 2026-Q2 |
| 06 | HOME-OR-204887 | homeowners | Willamette Valley | 2026-Q3 |
| 07 | HOME-OR-204889 | homeowners | Central Oregon | 2026-Q3 |
| 08 | HOME-OR-204893 | homeowners | Portland Metro | 2026-Q3 |
| 09 | HOME-OR-204897 | homeowners | Columbia Gorge | 2026-Q3 |
| 10 | HOME-OR-204901 | homeowners | Rogue Valley | 2026-Q4 |
| 11 | HOME-OR-204905 | homeowners | High Desert | 2026-Q4 |
| 12 | HOME-OR-204909 | homeowners | South Coast | 2026-Q4 |
| 13 | HOME-OR-204913 | homeowners | Mid-Valley | 2027-Q1 |
| 14 | HOME-OR-204917 | homeowners | Portland Metro | 2027-Q1 |
| 15 | HOME-OR-204921 | homeowners | Central Oregon | 2027-Q1 |
| 16 | HOME-OR-204925 | homeowners | North Coast | 2027-Q2 |

## Reserve and Claim Amount Ledger

Amounts in the reserve ledger are represented as plain currency strings with no thousands separator. The ledger export preserves the dollar sign and two decimal places for downstream legal notice generation.

| Ledger Line | Claim Amount | Ledger Category | Review Note |
|---:|---:|---|---|
| 01 | $14982.10 | dwelling estimate | initial field estimate |
| 02 | $15036.44 | personal property | supplemental inventory |
| 03 | $15108.75 | dwelling estimate | contractor revision |
| 04 | $15220.09 | additional living expense | hotel receipts |
| 05 | $15314.58 | ordinance review | municipal code item |
| 06 | $15402.31 | dwelling estimate | roof scope update |
| 07 | $15519.86 | personal property | appliance schedule |
| 08 | $15604.27 | mitigation | water extraction invoice |
| 09 | $15721.63 | dwelling estimate | claim update amount |
| 10 | $15809.42 | mitigation | drying equipment invoice |
| 11 | $15933.18 | additional living expense | temporary rental |
| 12 | $16047.55 | ordinance review | permit adjustment |
| 13 | $16112.90 | dwelling estimate | siding supplement |
| 14 | $16288.06 | personal property | contents revision |
| 15 | $16375.49 | mitigation | debris removal |
| 16 | $16440.72 | dwelling estimate | final estimate draft |

## Loss-Date Calendar

Loss dates are maintained in long-form month-day-year format for correspondence consistency. The calendar below is the authoritative list for the current claim-update batch and is mirrored in `data/loss-calendar.csv`.

| Calendar Row | Loss Date | Event Class | Calendar Source |
|---:|---|---|---|
| 01 | March 12, 2026 | wind damage | claimant notice |
| 02 | March 14, 2026 | water intrusion | adjuster entry |
| 03 | March 16, 2026 | hail damage | weather feed |
| 04 | March 18, 2026 | fire damage | municipal report |
| 05 | March 20, 2026 | theft loss | police report |
| 06 | March 22, 2026 | wind damage | claimant notice |
| 07 | March 24, 2026 | water intrusion | adjuster entry |
| 08 | March 26, 2026 | hail damage | weather feed |
| 09 | March 27, 2026 | property loss | claim update batch |
| 10 | March 28, 2026 | fire damage | municipal report |
| 11 | March 30, 2026 | wind damage | claimant notice |
| 12 | April 1, 2026 | water intrusion | adjuster entry |
| 13 | April 3, 2026 | hail damage | weather feed |
| 14 | April 5, 2026 | theft loss | police report |
| 15 | April 7, 2026 | property loss | claimant notice |
| 16 | April 9, 2026 | wind damage | adjuster entry |

## Claim Update Record Shape

The claim update export combines the four primary record families into a single JSON object per claim. Field names are stable for the county notice batch and for internal legal review.

```json
{
  "claim_number": "PROP-884021",
  "policy_number": "HOME-OR-204889",
  "claim_amount": "$15721.63",
  "loss_date": "March 27, 2026",
  "jurisdiction": "Deschutes County",
  "status": "claim update",
  "assigned_unit": "Property Desk B"
}
```

## Validation Notes

- Claim numbers must match the active property register before a notice packet is generated.
- Policy numbers must resolve through the homeowner policy crosswalk for Oregon records.
- Currency values must retain two decimal places and must not be reformatted with comma separators in the export.
- Loss dates must remain in long-form display format for legal correspondence and government-facing summaries.
- The county notice batch is generated from the register, crosswalk, reserve ledger, and loss-date calendar after all four values reconcile for the same update row.

## Static File References

```text
data/open-claim-register.csv
  columns: claim_number,jurisdiction,status,assigned_unit

data/policy-crosswalk.csv
  columns: policy_number,policy_type,named_insured_region,renewal_band

data/reserve-ledger.csv
  columns: claim_amount,ledger_category,review_note

data/loss-calendar.csv
  columns: loss_date,event_class,calendar_source

exports/county-notice-batch.json
  fields: claim_number,policy_number,claim_amount,loss_date,jurisdiction,status,assigned_unit
```

## Retention and Audit Context

Claim update artifacts are retained with the legal-insurance-government workspace for statutory notice support, public-records response preparation, and internal audit sampling. The register and crosswalk are treated as operational records, while the reserve ledger and loss-date calendar are treated as supporting claim documentation. Exported notice batches inherit the retention period of the underlying claim file and are indexed by claim number and policy number for retrieval.
