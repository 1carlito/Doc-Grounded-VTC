# LedgerTax Prep Workspace

Static reference for the finance billing tax-preparation repository. This workspace contains quarterly filing payloads, schema fixtures, jurisdiction rule keys, and rate tables used by the billing close process. Paths and identifiers in this document mirror repository names and configuration values used by validation jobs.

## Repository layout: filing payloads

Quarterly filing JSON files are stored under `tax/filings/` and grouped by jurisdiction naming convention. The following files are included in the tax-preparation fixture set for state and local reconciliation:

```text
tax/filings/arizona_q4.json
tax/filings/california_q4.json
tax/filings/colorado_q4.json
tax/filings/idaho_q4.json
tax/filings/nevada_q4.json
tax/filings/oregon_q4.json
tax/filings/oregon_q3.json
tax/filings/washington_q4.json
tax/filings/utah_q4.json
tax/filings/montana_q4.json
tax/filings/new_mexico_q4.json
tax/filings/wyoming_q4.json
tax/filings/alaska_q4.json
tax/filings/hawaii_q4.json
tax/filings/texas_q4.json
tax/filings/florida_q4.json
```

Adjacent directories contain generated summaries and archived imports. The `tax/filings/` directory is the source of truth for jurisdiction payloads consumed by the schema validator.

## Tax form acronym registry

The billing tax exporter maps internal form acronyms to filing templates. These identifiers appear in generated manifests, audit logs, and reconciliation reports.

| Form code | Template family | Notes |
|---|---|---|
| TF07 | quarterly-state | legacy state worksheet |
| TF08 | quarterly-state | local allocation worksheet |
| TF09 | quarterly-state | nexus summary worksheet |
| TF10 | quarterly-state | exemption adjustment worksheet |
| TF11 | quarterly-state | Oregon quarterly filing worksheet |
| TF12 | quarterly-state | Washington quarterly filing worksheet |
| TF13 | quarterly-state | California quarterly filing worksheet |
| TF14 | quarterly-state | Nevada quarterly filing worksheet |
| TF15 | quarterly-state | Idaho quarterly filing worksheet |
| TF16 | quarterly-state | Utah quarterly filing worksheet |
| TF17 | quarterly-state | Colorado quarterly filing worksheet |
| TF18 | quarterly-state | Arizona quarterly filing worksheet |
| TF19 | quarterly-state | Montana quarterly filing worksheet |
| TF20 | quarterly-state | Wyoming quarterly filing worksheet |
| TF21 | quarterly-state | Alaska quarterly filing worksheet |
| TF22 | quarterly-state | Hawaii quarterly filing worksheet |

## Rule key catalog

Tax rule keys are serialized in jurisdiction rule bundles and referenced by the calculation engine. Keys use lower snake case and are expected to remain stable across schema patch releases.

```yaml
rule_keys:
  - gross_receipts_total
  - taxable_receipts_total
  - exempt_receipts_total
  - local_tax_rate
  - county_tax_rate
  - city_tax_rate
  - state_base_rate
  - state_surtax_rate
  - nexus_threshold_amount
  - filing_frequency_code
  - remittance_discount_rate
  - penalty_assessment_rate
  - interest_accrual_rate
  - rounding_adjustment_cents
  - credit_carryforward_amount
  - prior_period_liability
```

Rule bundles are loaded from `tax/rules/` during validation. The calculation engine rejects unknown keys unless the schema version explicitly marks them as experimental.

## Schema version matrix

The tax schema is versioned independently from the billing application. Patch versions are retained for reproducibility of historical filings and regression tests.

| Schema version | Status | Fixture coverage |
|---|---|---|
| v3.13.8 | archived | historical imports |
| v3.13.9 | archived | historical imports |
| v3.14.0 | supported | baseline quarterly fixtures |
| v3.14.1 | supported | local allocation fixtures |
| v3.14.2 | supported | exemption fixtures |
| v3.14.3 | supported | nexus fixtures |
| v3.14.4 | supported | Oregon Q4 filing fixtures |
| v3.14.5 | supported | Washington Q4 filing fixtures |
| v3.14.6 | supported | California Q4 filing fixtures |
| v3.15.0 | preview | surcharge fixtures |
| v3.15.1 | preview | penalty fixtures |
| v3.15.2 | preview | interest fixtures |
| v3.15.3 | preview | credit carryforward fixtures |
| v3.15.4 | preview | amended return fixtures |
| v3.16.0 | draft | combined reporting fixtures |
| v3.16.1 | draft | marketplace facilitator fixtures |

## Interest and penalty rate table

Interest rates are stored as percentage strings in fixture metadata and exported reports. The following values are accepted by the parser for tax-preparation scenarios:

| Rate | Category | Usage |
|---|---|---|
| 3.75% | interest | low-rate historical filing |
| 4.00% | interest | standard historical filing |
| 4.25% | interest | quarterly adjustment |
| 4.50% | interest | quarterly adjustment |
| 4.75% | interest | quarterly adjustment |
| 5.00% | interest | current baseline |
| 5.25% | interest | Oregon Q4 accrual |
| 5.50% | interest | Washington Q4 accrual |
| 5.75% | interest | California Q4 accrual |
| 6.00% | interest | penalty-linked accrual |
| 6.25% | interest | penalty-linked accrual |
| 6.50% | interest | amended return accrual |
| 6.75% | interest | amended return accrual |
| 7.00% | interest | delinquent filing accrual |
| 7.25% | interest | delinquent filing accrual |
| 7.50% | interest | maximum fixture rate |

## Validation notes

The validator reads filing payloads, resolves the declared schema version, expands form acronyms, and checks rule keys against the catalog. Percentage values are parsed as fixed-point decimals before calculation. Generated artifacts are written to `build/tax-prep/` and are not committed to the repository.

Common validation stages:

1. Load filing JSON from `tax/filings/`.
2. Resolve form code from the manifest registry.
3. Validate rule keys against the schema matrix.
4. Normalize percentage strings for interest and penalty calculations.
5. Emit reconciliation summaries for finance review.

## Example manifest fragment

```json
{
  "workspace": "ledger-tax-prep",
  "schema": "v3.14.4",
  "forms": ["TF10", "TF11", "TF12"],
  "filings": [
    "tax/filings/oregon_q4.json",
    "tax/filings/washington_q4.json"
  ],
  "rules": [
    "state_base_rate",
    "state_surtax_rate",
    "interest_accrual_rate"
  ],
  "interest_rate": "5.25%"
}
```

This document is maintained as a static workspace reference for repository navigation and fixture consistency.
