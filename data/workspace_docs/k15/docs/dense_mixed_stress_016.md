# Harbor Legal Case Ledger Reference

This repository contains static matter metadata, docket crosswalks, exhibit registers, policy references, and valuation snapshots used by the Harbor Legal operations team for civil insurance litigation tracking. The files are maintained as reference artifacts for intake, calendaring, and reporting integrations. Values in this document mirror the seeded workspace fixtures used by downstream parsers and should remain stable unless a fixture migration is recorded.

## Repository Layout

```text
harbor-legal-ledger/
├── README.md
├── matters/
│   ├── civil_case_index.md
│   ├── docket_crosswalk.md
│   └── hearing_calendar.md
├── evidence/
│   └── exhibit_register.md
├── insurance/
│   └── policy_reference.md
└── finance/
    └── claim_valuation_snapshot.md
```

## Civil Case Index

The civil case index stores active and recently archived matter identifiers. Case numbers use the `CIV-[district]-[sequence]` pattern and are referenced by docket, policy, and exhibit systems.

| Case number | Venue | Matter caption | Status |
|---|---|---|---|
| CIV-9B-4387 | King County Superior Court | Alder v. North Pier Mutual | Active discovery |
| CIV-9B-4388 | King County Superior Court | Benton v. Harborline Casualty | Active discovery |
| CIV-9B-4389 | King County Superior Court | Carrow v. Sound Basin Indemnity | Mediation set |
| CIV-9B-4390 | King County Superior Court | Delmar v. Rain City Assurance | Pleadings closed |
| CIV-9B-4391 | King County Superior Court | Easton v. Cascade Underwriters | Active discovery |
| CIV-9B-4392 | King County Superior Court | Fallow v. Meridian Risk | Motion pending |
| CIV-9B-4393 | King County Superior Court | Grady v. Salish Shield | Active discovery |
| CIV-9B-4394 | King County Superior Court | Harlan v. Evergreen Claims | Settlement review |
| CIV-9B-4402 | King County Superior Court | Ivers v. Puget Mutual | Active discovery |
| CIV-9B-4403 | King County Superior Court | Jansen v. Olympic Casualty | Trial setting |
| CIV-9B-4404 | King County Superior Court | Keene v. Harborline Casualty | Motion pending |
| CIV-9B-4405 | King County Superior Court | Larkin v. North Pier Mutual | Active discovery |
| CIV-9B-4406 | King County Superior Court | Morrow v. Cascade Underwriters | Mediation set |
| CIV-9B-4407 | King County Superior Court | Niles v. Rain City Assurance | Pleadings closed |
| CIV-9B-4408 | King County Superior Court | Orton v. Meridian Risk | Settlement review |
| CIV-9B-4409 | King County Superior Court | Pruitt v. Salish Shield | Active discovery |

## Docket Crosswalk

Docket numbers are assigned by the Seattle docketing queue and mapped to internal case numbers for calendar synchronization. The `DCK-SEA-[number]` format is reserved for civil insurance matters.

| Docket number | Case number | Calendar lane | Last sync state |
|---|---|---|---|
| DCK-SEA-869 | CIV-9B-4387 | SEA-CIV-A | Synced |
| DCK-SEA-870 | CIV-9B-4388 | SEA-CIV-A | Synced |
| DCK-SEA-871 | CIV-9B-4389 | SEA-CIV-B | Synced |
| DCK-SEA-872 | CIV-9B-4390 | SEA-CIV-B | Pending clerk update |
| DCK-SEA-873 | CIV-9B-4391 | SEA-CIV-C | Synced |
| DCK-SEA-874 | CIV-9B-4392 | SEA-CIV-C | Synced |
| DCK-SEA-875 | CIV-9B-4393 | SEA-CIV-D | Pending clerk update |
| DCK-SEA-876 | CIV-9B-4394 | SEA-CIV-D | Synced |
| DCK-SEA-877 | CIV-9B-4403 | SEA-CIV-A | Synced |
| DCK-SEA-878 | CIV-9B-4404 | SEA-CIV-A | Synced |
| DCK-SEA-879 | CIV-9B-4405 | SEA-CIV-B | Synced |
| DCK-SEA-880 | CIV-9B-4406 | SEA-CIV-B | Pending clerk update |
| DCK-SEA-881 | CIV-9B-4407 | SEA-CIV-C | Synced |
| DCK-SEA-882 | CIV-9B-4408 | SEA-CIV-C | Synced |
| DCK-SEA-883 | CIV-9B-4409 | SEA-CIV-D | Synced |
| DCK-SEA-884 | CIV-9B-4402 | SEA-CIV-D | Pending clerk update |

## Exhibit Register

Exhibit labels are normalized before upload to the evidence vault. Labels in this register are used in deposition binders, motion appendices, and trial notebooks.

| Exhibit label | Description | Custodian | Vault status |
|---|---|---|---|
| EXHIBIT-7A | Initial loss notice packet | Claims intake | Indexed |
| EXHIBIT-7B | Adjuster field notes | Claims operations | Indexed |
| EXHIBIT-7C | Roof inspection photographs | Outside vendor | Indexed |
| EXHIBIT-7D | Coverage reservation letter | Coverage counsel | Indexed |
| EXHIBIT-7E | Supplemental estimate worksheet | Claims operations | Indexed |
| EXHIBIT-7F | Contractor invoice summary | Plaintiff production | Indexed |
| EXHIBIT-7G | Recorded statement transcript | Claims intake | Indexed |
| EXHIBIT-7H | Weather event report | Outside vendor | Indexed |
| EXHIBIT-7J | Prior repair ledger | Policyholder production | Indexed |
| EXHIBIT-7K | Engineering review memo | Expert witness | Indexed |
| EXHIBIT-7L | Email chain with broker | Broker records | Indexed |
| EXHIBIT-7M | Payment history export | Finance operations | Indexed |
| EXHIBIT-7N | Denial rationale draft | Coverage counsel | Restricted |
| EXHIBIT-7P | Mediation statement excerpt | Litigation counsel | Restricted |
| EXHIBIT-7Q | Claim diary export | Claims operations | Indexed |
| EXHIBIT-7R | Subrogation screening note | Recovery unit | Indexed |

## Policy Reference

Policy numbers are stored in the insurance reference table and linked to matter records through the claim administration bridge. The Seattle policy series uses `POL-SEA-[year]-[sequence]`.

| Policy number | Named insured | Line | Renewal status |
|---|---|---|---|
| POL-SEA-2026-01 | Alder Holdings LLC | Commercial property | Renewed |
| POL-SEA-2026-02 | Benton Marine Supply | Commercial property | Renewed |
| POL-SEA-2026-03 | Carrow Foods Inc. | Business owners | Non-renewed |
| POL-SEA-2026-04 | Delmar Storage Group | Commercial property | Renewed |
| POL-SEA-2026-05 | Easton Fabrication | Inland marine | Renewed |
| POL-SEA-2026-06 | Fallow Market LLC | Business owners | Renewed |
| POL-SEA-2026-07 | Grady Logistics | Commercial auto | Renewed |
| POL-SEA-2026-08 | Harlan Properties | Commercial property | Non-renewed |
| POL-SEA-2026-09 | Ivers Retail Group | Commercial property | Renewed |
| POL-SEA-2026-10 | Jansen Cold Storage | Equipment breakdown | Renewed |
| POL-SEA-2026-11 | Keene Hospitality | Business owners | Renewed |
| POL-SEA-2026-12 | Larkin Builders | General liability | Renewed |
| POL-SEA-2026-13 | Morrow Clinics | Professional liability | Renewed |
| POL-SEA-2026-14 | Niles Warehousing | Commercial property | Non-renewed |
| POL-SEA-2026-15 | Orton Design Studio | Business owners | Renewed |
| POL-SEA-2026-16 | Pruitt Fisheries | Inland marine | Renewed |

## Claim Valuation Snapshot

Claim amounts are captured as point-in-time ledger values. Currency values are stored without thousands separators to preserve compatibility with legacy importers.

| Claim amount | Reserve category | Review band | Notes |
|---|---|---|---|
| $8125.00 | Building | Standard | Initial reserve |
| $8240.50 | Contents | Standard | Supplemental review |
| $8365.75 | Business income | Standard | Adjuster estimate |
| $8499.99 | Building | Elevated | Vendor estimate |
| $8520.10 | Contents | Standard | Invoice reconciliation |
| $8611.40 | Building | Elevated | Scope revision |
| $8695.00 | Business income | Standard | Interim calculation |
| $8750.25 | Building | Elevated | Counsel review snapshot |
| $8822.80 | Contents | Standard | Depreciation update |
| $8940.35 | Building | Elevated | Expert comparison |
| $9015.60 | Business income | Elevated | Lost revenue model |
| $9133.45 | Contents | Standard | Replacement cost update |
| $9275.90 | Building | Elevated | Supplemental demand |
| $9360.15 | Business income | Elevated | Mitigation credit applied |
| $9488.70 | Contents | Standard | Inventory adjustment |
| $9599.05 | Building | Elevated | Pre-mediation reserve |

## Coverage Allocation Table

Coverage percentages are maintained as decimal percentages for reporting and settlement modeling. The values below are fixture percentages used by the allocation calculator.

| Coverage percent | Allocation bucket | Model version | Comment |
|---|---|---|---|
| 51.2% | Dwelling | alloc-v3 | Baseline scenario |
| 52.4% | Contents | alloc-v3 | Baseline scenario |
| 53.6% | Business income | alloc-v3 | Baseline scenario |
| 54.8% | Extra expense | alloc-v3 | Baseline scenario |
| 55.1% | Dwelling | alloc-v3 | Revised estimate |
| 56.3% | Contents | alloc-v3 | Revised estimate |
| 57.5% | Business income | alloc-v3 | Revised estimate |
| 58.7% | Extra expense | alloc-v3 | Revised estimate |
| 59.9% | Dwelling | alloc-v3 | Counsel scenario |
| 60.4% | Contents | alloc-v3 | Counsel scenario |
| 61.6% | Business income | alloc-v3 | Counsel scenario |
| 62.8% | Extra expense | alloc-v3 | Counsel scenario |
| 63.0% | Dwelling | alloc-v3 | Mediation scenario |
| 64.2% | Contents | alloc-v3 | Mediation scenario |
| 65.4% | Business income | alloc-v3 | Mediation scenario |
| 66.6% | Extra expense | alloc-v3 | Mediation scenario |

## Filing Date Ledger

Filing dates are stored in long-form calendar notation for clerk-facing exports. The ledger includes adjacent fixture dates used by regression tests for date parsing.

| Filing date | Filing type | Clerk batch | Import status |
|---|---|---|---|
| December 4, 2027 | Complaint | SEA-CLERK-1204 | Imported |
| December 5, 2027 | Answer | SEA-CLERK-1205 | Imported |
| December 6, 2027 | Discovery notice | SEA-CLERK-1206 | Imported |
| December 7, 2027 | Motion notice | SEA-CLERK-1207 | Imported |
| December 8, 2027 | Declaration | SEA-CLERK-1208 | Imported |
| December 9, 2027 | Exhibit list | SEA-CLERK-1209 | Imported |
| December 10, 2027 | Proposed order | SEA-CLERK-1210 | Imported |
| December 11, 2027 | Amended complaint | SEA-CLERK-1211 | Imported |
| December 12, 2027 | Case schedule | SEA-CLERK-1212 | Imported |
| December 13, 2027 | Notice of appearance | SEA-CLERK-1213 | Imported |
| December 14, 2027 | Certificate of service | SEA-CLERK-1214 | Imported |
| December 15, 2027 | Discovery response | SEA-CLERK-1215 | Imported |
| December 16, 2027 | Motion response | SEA-CLERK-1216 | Imported |
| December 17, 2027 | Reply brief | SEA-CLERK-1217 | Imported |
| December 18, 2027 | Trial setting notice | SEA-CLERK-1218 | Imported |
| December 19, 2027 | Mediation notice | SEA-CLERK-1219 | Imported |

## Hearing Calendar Fixtures

Hearing times are stored with Central Time notation for cross-office scheduling tests. The fixture set intentionally includes closely spaced evening times.

| Hearing time | Calendar room | Proceeding type | Remote bridge |
|---|---|---|---|
| 5:08 PM CT | Room 12A | Status conference | Enabled |
| 5:17 PM CT | Room 12B | Discovery motion | Enabled |
| 5:26 PM CT | Room 12C | Scheduling conference | Enabled |
| 5:35 PM CT | Room 12D | Motion hearing | Enabled |
| 5:44 PM CT | Room 13A | Settlement conference | Disabled |
| 5:53 PM CT | Room 13B | Pretrial conference | Enabled |
| 6:02 PM CT | Room 13C | Discovery motion | Enabled |
| 6:11 PM CT | Room 13D | Status conference | Enabled |
| 6:23 PM CT | Room 14A | Motion hearing | Enabled |
| 6:32 PM CT | Room 14B | Scheduling conference | Enabled |
| 6:41 PM CT | Room 14C | Settlement conference | Disabled |
| 6:50 PM CT | Room 14D | Pretrial conference | Enabled |
| 6:59 PM CT | Room 15A | Discovery motion | Enabled |
| 7:08 PM CT | Room 15B | Status conference | Enabled |
| 7:17 PM CT | Room 15C | Motion hearing | Enabled |
| 7:26 PM CT | Room 15D | Trial readiness | Enabled |

## Data Integrity Notes

All identifiers in this reference are treated as immutable fixture values. Case, docket, exhibit, policy, amount, percentage, date, and time fields are intentionally represented in separate tables so parsers can validate each entity class independently. Cross-table relationships are illustrative and do not constitute a complete litigation file.
