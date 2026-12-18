# CivicSure Claims Operations Binder

Static reference for the Legal, Insurance, and Government liaison desk handling homeowner claim updates. This binder mirrors the fields used by the claims intake portal, the state reporting export, and the internal adjuster ledger. It is maintained as a workspace artifact for claim status review, policy verification, and payment reconciliation.

## Scope

The claim update workflow covers open homeowner property claims routed through the government liaison queue. Records in this queue may involve municipal notices, public adjuster correspondence, emergency mitigation invoices, or supplemental documentation from county offices. The tables below are reference snapshots used for validation and cross-checking during routine claim update work.

## Claim Reference Register

Claim numbers in this register follow the `CLM-GL-YYYY-NNNN` format. The `GL` segment identifies the government liaison queue. These identifiers are used in the claim management system, outbound correspondence templates, and the state reporting extract.

| Claim number | Jurisdiction | Loss category | Current status | Assigned unit |
|---|---|---|---|---|
| CLM-GL-2026-1807 | Alameda County | Wind-driven rain | Coverage review | GL Desk A |
| CLM-GL-2026-1814 | Sacramento County | Roof leak | Pending estimate | GL Desk B |
| CLM-GL-2026-1820 | San Diego County | Water intrusion | Document review | GL Desk C |
| CLM-GL-2026-1826 | Orange County | Smoke damage | Adjuster assigned | GL Desk A |
| CLM-GL-2026-1831 | Riverside County | Fallen tree | Vendor invoice review | GL Desk D |
| CLM-GL-2026-1837 | Contra Costa County | Plumbing overflow | Supplemental review | GL Desk B |
| CLM-GL-2026-1842 | Los Angeles County | Interior water damage | Claim update pending | GL Desk C |
| CLM-GL-2026-1848 | Santa Clara County | Hail impact | Coverage review | GL Desk A |
| CLM-GL-2026-1853 | Ventura County | Fence damage | Payment review | GL Desk D |
| CLM-GL-2026-1859 | San Mateo County | Sewer backup | Subrogation screen | GL Desk B |
| CLM-GL-2026-1864 | Fresno County | Electrical surge | Estimate reconciliation | GL Desk C |
| CLM-GL-2026-1870 | Marin County | Debris impact | Awaiting photos | GL Desk A |
| CLM-GL-2026-1875 | Sonoma County | Fire suppression water | Legal hold review | GL Desk D |
| CLM-GL-2026-1881 | Santa Barbara County | Window breakage | Municipal notice review | GL Desk B |
| CLM-GL-2026-1886 | San Joaquin County | Foundation seepage | Field inspection set | GL Desk C |
| CLM-GL-2026-1892 | Monterey County | Storm runoff | Closing review | GL Desk A |

## Policy Verification Index

Policy numbers in this index follow the `POL-HO3-CA-NNNNN` format. The `HO3` segment identifies the homeowner form, and `CA` identifies the California filing jurisdiction. Policy numbers are matched against the underwriting system before claim status changes are posted.

| Policy number | Named insured region | Form | Deductible tier | Verification note |
|---|---|---|---|---|
| POL-HO3-CA-88106 | Bay Area | HO3 | Standard | Active at date of loss |
| POL-HO3-CA-88172 | Central Valley | HO3 | Standard | Mortgagee confirmed |
| POL-HO3-CA-88215 | South Coast | HO3 | High wind | Endorsement attached |
| POL-HO3-CA-88269 | Inland Empire | HO3 | Standard | Renewal posted |
| POL-HO3-CA-88304 | North Coast | HO3 | Water backup | Coverage form current |
| POL-HO3-CA-88358 | Los Angeles Basin | HO3 | Standard | Address match complete |
| POL-HO3-CA-88421 | Los Angeles Basin | HO3 | Standard | Government liaison queue |
| POL-HO3-CA-88477 | Sacramento Valley | HO3 | High wind | Prior loss reviewed |
| POL-HO3-CA-88512 | San Diego Metro | HO3 | Standard | Named insured verified |
| POL-HO3-CA-88566 | Orange County | HO3 | Water backup | Deductible confirmed |
| POL-HO3-CA-88603 | Central Coast | HO3 | Standard | Mailing address updated |
| POL-HO3-CA-88649 | East Bay | HO3 | Standard | Coverage dates aligned |
| POL-HO3-CA-88708 | Peninsula | HO3 | High wind | Endorsement pending scan |
| POL-HO3-CA-88754 | North Bay | HO3 | Standard | No lapse indicated |
| POL-HO3-CA-88819 | Fresno Metro | HO3 | Water backup | Loss location verified |
| POL-HO3-CA-88863 | Monterey Bay | HO3 | Standard | Policy packet archived |

## Payment and Reserve Amount Ledger

Amounts in this ledger are stored as currency strings in the claim update worksheet. They may represent initial reserves, revised estimates, mitigation invoices, recoverable depreciation, or pending payment amounts. The ledger is used for reconciliation against the financial transaction export.

| Amount | Ledger category | Source document | Review state |
|---:|---|---|---|
| $742.18 | Emergency mitigation | Vendor invoice | Matched |
| $815.40 | Contents estimate | Adjuster worksheet | Pending review |
| $936.27 | Temporary repair | Receipt packet | Matched |
| $1048.92 | Initial reserve | Claim system | Posted |
| $1126.05 | Dry-out service | Vendor invoice | Pending review |
| $1194.76 | Supplemental estimate | Public adjuster letter | Needs comparison |
| $1283.53 | Revised claim amount | Claim update worksheet | Pending posting |
| $1367.89 | Recoverable depreciation | Estimate summary | Held |
| $1422.10 | Plumbing invoice | Contractor statement | Matched |
| $1518.64 | Contents supplement | Insured inventory | Pending review |
| $1639.25 | Additional living expense | Hotel folio | Matched |
| $1744.08 | Roof tarp service | Vendor invoice | Posted |
| $1862.31 | Mold assessment | Inspection report | Legal review |
| $1975.46 | Final estimate variance | Adjuster worksheet | Needs approval |
| $2088.73 | Settlement draft | Payment batch | Scheduled |
| $2196.50 | Closing reserve | Claim system | Reconciled |

## Claim Update Field Map

The claim update screen uses the following field groups:

- `claim_number`: primary claim reference from the government liaison queue.
- `policy_number`: homeowner policy identifier from the underwriting system.
- `loss_date`: date of reported property loss.
- `jurisdiction`: county or municipal authority associated with the notice.
- `coverage_status`: current coverage determination state.
- `reserve_amount`: current reserve value in the financial ledger.
- `claim_amount`: amount reflected in the latest claim update worksheet.
- `payment_status`: payment batch state, if applicable.
- `legal_hold`: indicator for litigation, public records request, or regulatory review.
- `last_contact_date`: most recent documented contact with insured, representative, or agency.

## Status Codes

| Code | Meaning | Typical use |
|---|---|---|
| `DOC-REV` | Document review | New correspondence or invoice received |
| `COV-CHK` | Coverage check | Policy terms require confirmation |
| `EST-REC` | Estimate reconciliation | Adjuster and vendor totals differ |
| `PAY-REV` | Payment review | Draft or electronic payment pending approval |
| `GL-NOT` | Government liaison notice | Municipal or county notice attached |
| `LEG-HLD` | Legal hold | Counsel or regulatory review active |
| `CLS-REV` | Closing review | Final reconciliation before closure |

## Repository Layout

```text
claims-ops/
  README.md
  binders/
    government-liaison.md
    homeowner-claim-update.md
    payment-ledger-reference.md
  exports/
    state-reporting-template.csv
    reserve-reconciliation-template.csv
    policy-verification-template.csv
  forms/
    claim-update-intake.pdf
    municipal-notice-cover-sheet.pdf
    payment-review-checklist.pdf
  scripts/
    normalize_claim_register.py
    validate_policy_index.py
    reconcile_payment_amounts.py
```

## Data Handling Notes

Claim update artifacts may contain personally identifiable information, policyholder contact details, property addresses, and financial transaction data. Workspace copies are limited to operational references and templates. Production claim notes, scanned correspondence, and payment instruments remain in the approved claim management and document retention systems.

## Retention Categories

| Artifact type | Retention category | Storage location |
|---|---|---|
| Claim update worksheet | Active claim file | Claim management system |
| Policy verification extract | Underwriting support | Secure reporting share |
| Payment reconciliation export | Financial operations | Payment archive |
| Municipal notice | Government liaison file | Document management system |
| Legal hold memo | Counsel file | Restricted legal repository |

## Reconciliation Checklist Reference

- Claim number format matches the government liaison register.
- Policy number format matches the homeowner policy index.
- Claim amount is consistent with the latest worksheet and reserve ledger.
- Jurisdiction field matches the municipal or county notice.
- Coverage status is not advanced without policy verification.
- Payment status is not posted without financial operations confirmation.
- Legal hold indicators remain visible in all exported summaries.

## Change Log

| Date | Change | Owner |
|---|---|---|
| 2026-01-08 | Added government liaison status code descriptions | Claims Ops |
| 2026-01-15 | Updated policy verification index format notes | Underwriting Support |
| 2026-01-22 | Added payment and reserve amount ledger guidance | Financial Operations |
| 2026-01-29 | Refreshed repository layout and retention categories | Records Management |
