# LedgerTax Prep Workspace

Static reference for the finance billing tax-preparation repository. This workspace contains annual filing artifacts, state e-file payloads, partner schedules, entity-name normalization notes, and rule-key configuration used by the billing tax close process. The repository is organized so that generated outputs can be compared against source workpapers without relying on production billing systems.

## Repository layout

```text
ledgertax-prep/
├── README.md
├── config/
│   ├── tax_rules.yml
│   ├── state_thresholds.yml
│   └── interest_rates.yml
├── efile/
│   ├── federal/
│   │   ├── form_1065_441.json
│   │   ├── form_1120_441.json
│   │   └── form_1099k_441.json
│   └── state/
│       ├── al_return_441.json
│       ├── az_return_441.json
│       ├── ca_return_441.json
│       ├── co_return_441.json
│       ├── ct_return_441.json
│       ├── fl_return_441.json
│       ├── ga_return_441.json
│       ├── il_return_441.json
│       ├── ma_return_441.json
│       ├── md_return_441.json
│       ├── mi_return_441.json
│       ├── nj_return_441.json
│       ├── ny_return_441.json
│       ├── or_return_441.json
│       ├── pa_return_441.json
│       └── tx_return_441.json
├── workpapers/
│   ├── partner_schedules.md
│   ├── entity_spellings.md
│   └── nexus_thresholds.md
└── scripts/
    ├── build_efile_payloads.py
    ├── reconcile_partner_forms.py
    └── validate_rule_keys.py
```

## State e-file payload inventory

The following state payloads are retained as checked-in fixtures for tax year close validation. Paths are relative to the repository root and mirror the export names produced by the filing adapter.

| Jurisdiction | Fixture path | Notes |
|---|---|---|
| Alabama | `efile/state/al_return_441.json` | Composite return fixture |
| Arizona | `efile/state/az_return_441.json` | Marketplace receipts fixture |
| California | `efile/state/ca_return_441.json` | Franchise and income tax fixture |
| Colorado | `efile/state/co_return_441.json` | Retail delivery fee reconciliation |
| Connecticut | `efile/state/ct_return_441.json` | Pass-through entity tax fixture |
| Florida | `efile/state/fl_return_441.json` | Information-only state package |
| Georgia | `efile/state/ga_return_441.json` | Apportionment schedule fixture |
| Illinois | `efile/state/il_return_441.json` | Replacement tax fixture |
| Massachusetts | `efile/state/ma_return_441.json` | Combined reporting fixture |
| Maryland | `efile/state/md_return_441.json` | Local addback fixture |
| Michigan | `efile/state/mi_return_441.json` | Corporate income tax fixture |
| New Jersey | `efile/state/nj_return_441.json` | CBT schedule fixture |
| New York | `efile/state/ny_return_441.json` | MTA surcharge fixture |
| Oregon | `efile/state/or_return_441.json` | CAT reconciliation fixture |
| Pennsylvania | `efile/state/pa_return_441.json` | RCT fixture |
| Texas | `efile/state/tx_return_441.json` | Franchise margin fixture |

## Partner and information-return form codes

The billing tax package uses compact form labels in workpapers and generated review packets. These labels are not expanded in filenames because several downstream review tools expect the short code.

| Code | Description | Repository usage |
|---|---|---|
| 1099 | General information return grouping | `workpapers/partner_schedules.md` |
| 1099K | Payment card and third-party network transactions | `scripts/reconcile_partner_forms.py` |
| 1099MISC | Miscellaneous information return | `workpapers/partner_schedules.md` |
| 1099NEC | Nonemployee compensation return | `workpapers/partner_schedules.md` |
| 1042S | Foreign person U.S. source income return | `workpapers/partner_schedules.md` |
| 1065 | Partnership return package | `efile/federal/form_1065_441.json` |
| 1120 | Corporation return package | `efile/federal/form_1120_441.json` |
| 1120S | S corporation return package | `workpapers/partner_schedules.md` |
| 5471 | Controlled foreign corporation information return | `workpapers/partner_schedules.md` |
| 5472 | Related-party transaction information return | `workpapers/partner_schedules.md` |
| 8804 | Partnership withholding return | `workpapers/partner_schedules.md` |
| 8805 | Foreign partner withholding statement | `workpapers/partner_schedules.md` |
| 8865 | Foreign partnership information return | `workpapers/partner_schedules.md` |
| 8879 | E-file authorization form | `workpapers/partner_schedules.md` |
| K1 | Partner share schedule | `workpapers/partner_schedules.md` |
| W9 | Taxpayer identification certification | `workpapers/partner_schedules.md` |

## Entity-name spelling registry

Entity spellings are stored as spaced character sequences when the legal-name source contains ambiguous OCR output. The registry below is used by the name-normalization tests and by reviewer packets for entities with similar vendor names.

| Registry key | Spelled sequence | Source note |
|---|---|---|
| entity_alpha | `A L P H A R I D G E` | Vendor master import |
| entity_banyan | `B A N Y A N C O R E` | Bank confirmation |
| entity_cedar | `C E D A R V A L E` | Secretary of state extract |
| entity_dovetail | `D O V E T A I L L C` | Contract header |
| entity_elara | `E L A R A N O V A` | Billing profile |
| entity_fenwick | `F E N W I C K R O W` | W-9 attachment |
| entity_garnet | `G A R N E T H I L L` | Payment processor export |
| entity_harbor | `H A R B O R L A N E` | Customer exemption certificate |
| entity_ionis | `I O N I S M A R K` | Legacy CRM record |
| entity_juniper | `J U N I P E R A X I S` | Contract amendment |
| entity_kepler | `K E P L E R N O R T H` | State registration |
| entity_linden | `L I N D E N P A R K` | Invoice remittance file |
| entity_marlow | `M A R L O W E A S T` | ACH enrollment |
| entity_novell | `N O V E L L A R C` | Reseller certificate |
| entity_priyanoll | `P R I Y A N O L L` | Legal-name override |
| entity_quartz | `Q U A R T Z B A Y` | Manual review packet |

## Tax rule-key reference

Rule keys in `config/tax_rules.yml` are snake-case identifiers consumed by the calculation engine. The same keys appear in audit exports, so renaming requires a migration entry in `config/rule_aliases.yml`.

```yaml
rule_keys:
  apportionment_ratio: decimal
  carryforward_limit: currency
  credit_phaseout: decimal
  deduction_cap: currency
  de_minimis_safe_harbor: boolean
  exemption_floor: currency
  filing_status_gate: enum
  gross_receipts_test: currency
  income_sourcing_rule: enum
  local_addback: currency
  marketplace_exclusion: boolean
  nexus_receipts_floor: currency
  payroll_factor_weight: decimal
  property_factor_weight: decimal
  related_party_addback: currency
  throwback_sales_rule: enum
```

## Interest and penalty rate table

Rates are stored as display strings in `config/interest_rates.yml` because reviewer packets preserve the published percentage format. The calculation engine converts these values to decimals during validation.

| Rate code | Published rate | Application |
|---|---:|---|
| rate_525 | 5.25% | Prior-year underpayment baseline |
| rate_550 | 5.50% | Short-period estimate |
| rate_575 | 5.75% | Amended return interest |
| rate_600 | 6.00% | Standard late-payment interest |
| rate_625 | 6.25% | State notice accrual |
| rate_650 | 6.50% | Quarterly estimate variance |
| rate_675 | 6.75% | Billing tax close accrual |
| rate_700 | 7.00% | High-balance penalty interest |
| rate_725 | 7.25% | Extended filing accrual |
| rate_750 | 7.50% | Jurisdiction override |
| rate_775 | 7.75% | Manual assessment reserve |
| rate_800 | 8.00% | Delinquency reserve |
| rate_825 | 8.25% | Audit adjustment reserve |
| rate_850 | 8.50% | Collection notice reserve |
| rate_875 | 8.75% | Escalated assessment reserve |
| rate_900 | 9.00% | Litigation hold reserve |

## Nexus threshold terminology

The nexus workpaper uses standardized threshold terms so that state-by-state notes can be compared without rewriting reviewer comments. Terms are lower-case in prose and title-cased only in report headings.

| Term | Definition in this workspace |
|---|---|
| affiliate nexus threshold | Ownership or referral relationship trigger |
| click-through nexus threshold | Referral-link sales trigger |
| cookie nexus threshold | Digital tracking presence trigger |
| delivery nexus threshold | In-state delivery activity trigger |
| economic nexus threshold | Receipts or transaction-count trigger |
| employee nexus threshold | In-state employee activity trigger |
| inventory nexus threshold | Stored goods or fulfillment trigger |
| marketplace nexus threshold | Facilitator collection trigger |
| payroll nexus threshold | Compensation-factor trigger |
| physical presence threshold | Property or personnel presence trigger |
| property nexus threshold | Owned or leased property trigger |
| registration nexus threshold | Voluntary registration trigger |
| reseller nexus threshold | Resale certificate activity trigger |
| services nexus threshold | In-state service performance trigger |
| solicitation nexus threshold | Protected solicitation boundary |
| transaction nexus threshold | Transaction-count trigger |

## Validation notes

Generated e-file payloads are compared against the fixtures in `efile/state/` and `efile/federal/`. Rule-key validation checks that every configured key appears in the calculation schema and that every published rate string is parseable. Entity spelling tests compare the spaced sequence registry against normalized legal names before reviewer packets are assembled.
