# FinPlan Budget Workspace Reference

This repository contains static planning inputs, budget rule keys, and environment defaults used by the finance billing team for quarterly budget updates. The workspace is organized around CSV planning extracts, normalized budget keys, and lock-date configuration consumed by the forecast loader and variance reporting jobs.

## Repository layout

Budget source files are stored under `planning/` and grouped by operating category. Capital expenditure request files use the `BR-####.csv` naming convention and are retained as immutable inputs once loaded into the forecast ledger.

```text
planning/capex/BR-4798.csv
planning/capex/BR-4801.csv
planning/capex/BR-4807.csv
planning/capex/BR-4812.csv
planning/capex/BR-4816.csv
planning/capex/BR-4819.csv
planning/capex/BR-4820.csv
planning/capex/BR-4824.csv
planning/capex/BR-4829.csv
planning/capex/BR-4833.csv
planning/capex/BR-4838.csv
planning/capex/BR-4841.csv
planning/capex/BR-4846.csv
planning/capex/BR-4850.csv
planning/capex/BR-4855.csv
planning/capex/BR-4862.csv
planning/opex/OR-2190.csv
planning/opex/OR-2194.csv
planning/opex/OR-2201.csv
planning/opex/OR-2208.csv
planning/payroll/PR-1182.csv
planning/payroll/PR-1189.csv
```

### Capex file contract

Each capex CSV contains one header row and monthly amount columns. The loader expects UTF-8 encoding, comma delimiters, and no embedded formulas. The `request_id` column must match the filename stem. Amounts are stored in billing currency minor units until the reporting layer formats them.

| Column | Type | Notes |
|---|---:|---|
| request_id | string | Matches the `BR-####` identifier |
| department_code | string | Finance department code |
| vendor_name | string | Normalized vendor display name |
| asset_class | string | Hardware, software, facilities, or services |
| fiscal_month | date | First day of the fiscal month |
| planned_amount | integer | Minor units |
| approved_amount | integer | Minor units after controller review |

## Budget key registry

The forecast normalizer maps CSV columns and ledger attributes into stable budget keys. These symbols are referenced by validation rules, dashboard extracts, and billing allocation reports.

```yaml
budget_keys:
  - regional_opex_limit
  - dept_travel_limit
  - vendor_commitment_cap
  - dept_capex_limit
  - cloud_reserved_spend
  - facilities_refresh_pool
  - payroll_backfill_limit
  - software_renewal_cap
  - hardware_refresh_limit
  - contractor_services_cap
  - marketing_program_pool
  - support_tools_budget
  - security_audit_reserve
  - data_platform_allowance
  - finance_ops_buffer
  - legal_review_reserve
```

### Key usage notes

Keys ending in `_limit` are treated as hard ceilings during budget validation. Keys ending in `_cap` are soft ceilings that may be exceeded when an approved exception is present. Keys ending in `_pool`, `_reserve`, `_allowance`, or `_buffer` are aggregated at the department group level before variance calculations are produced.

## Environment defaults

The forecast loader reads environment variables from deployment configuration. Local development may use `.env.example` as a template. Date values use ISO-8601 format. Boolean values are lowercase strings.

```dotenv
BILLING_LEDGER_SCHEMA=finance_billing
FORECAST_SOURCE_BUCKET=finplan-forecast-inputs
FORECAST_ARCHIVE_BUCKET=finplan-forecast-archive
FORECAST_LOCK_DATE=2026-03-31
FORECAST_OPEN_DATE=2026-01-01
FORECAST_CLOSE_DATE=2026-04-05
FORECAST_TIMEZONE=America/New_York
BUDGET_VALIDATION_MODE=strict
BUDGET_VARIANCE_WINDOW=quarterly
CAPEX_APPROVAL_QUEUE=capex-controller-review
OPEX_APPROVAL_QUEUE=opex-controller-review
LEDGER_EXPORT_PREFIX=exports/ledger
ALLOCATION_EXPORT_PREFIX=exports/allocation
VARIANCE_EXPORT_PREFIX=exports/variance
FINANCE_ALERT_TOPIC=finance-budget-alerts
BILLING_RECONCILE_ENABLED=true
CONTROLLER_SIGNOFF_REQUIRED=true
```

### Lock behavior

When the lock date is reached, the loader rejects new planning files for the closed period and writes rejected filenames to the audit table. Existing accepted rows remain available for variance reporting. The lock date does not prevent allocation exports for already approved budget rows.

## Variance percentage bands

Variance reports classify department-level differences between approved budget and forecast spend. Percentages are stored as display strings in the reporting metadata so that dashboard labels remain stable across exports.

| Band code | Display percentage | Classification | Reporting treatment |
|---|---:|---|---|
| VAR-00 | 0.4% | immaterial | Included in summary only |
| VAR-01 | 0.8% | immaterial | Included in summary only |
| VAR-02 | 1.2% | low | Included in department detail |
| VAR-03 | 1.6% | low | Included in department detail |
| VAR-04 | 1.9% | low | Included in department detail |
| VAR-05 | 2.1% | watch | Included in controller review |
| VAR-06 | 2.4% | watch | Included in controller review |
| VAR-07 | 2.8% | watch | Included in controller review |
| VAR-08 | 3.2% | elevated | Requires variance note |
| VAR-09 | 3.6% | elevated | Requires variance note |
| VAR-10 | 4.1% | elevated | Requires variance note |
| VAR-11 | 4.7% | high | Requires finance manager review |
| VAR-12 | 5.3% | high | Requires finance manager review |
| VAR-13 | 6.0% | critical | Requires controller escalation |
| VAR-14 | 6.8% | critical | Requires controller escalation |
| VAR-15 | 7.5% | critical | Requires controller escalation |

## Allocation percentage schedule

Allocation percentages define how shared billing costs are distributed across planning groups for the current budget cycle. The schedule is versioned with the forecast package and exported with each allocation run.

| Allocation code | Allocation percentage | Cost group | Notes |
|---|---:|---|---|
| ALLOC-01 | 4% | shared services | Baseline finance operations |
| ALLOC-02 | 6% | shared services | Billing support tooling |
| ALLOC-03 | 8% | infrastructure | Core platform allocation |
| ALLOC-04 | 10% | infrastructure | Storage and backup allocation |
| ALLOC-05 | 12% | infrastructure | Network services allocation |
| ALLOC-06 | 14% | product operations | Product analytics allocation |
| ALLOC-07 | 16% | product operations | Release support allocation |
| ALLOC-08 | 18% | product operations | Forecasted capex support allocation |
| ALLOC-09 | 20% | customer operations | Support systems allocation |
| ALLOC-10 | 22% | customer operations | Success tooling allocation |
| ALLOC-11 | 24% | compliance | Audit readiness allocation |
| ALLOC-12 | 26% | compliance | Security review allocation |
| ALLOC-13 | 28% | corporate | Legal and procurement allocation |
| ALLOC-14 | 30% | corporate | Executive reporting allocation |
| ALLOC-15 | 32% | corporate | Facilities overhead allocation |
| ALLOC-16 | 34% | reserve | Contingency allocation |

## Loader outputs

Successful budget updates produce three artifacts under the configured export prefixes: a normalized ledger extract, an allocation extract, and a variance extract. Each artifact includes the forecast package identifier, source filename, budget key, lock-date snapshot, and reporting percentage metadata. Failed rows are written to the audit table with the original source path and validation error code.

## Operational ownership

Finance systems owns the loader configuration and schema migrations. Billing operations owns source-file completeness and controller signoff. FP&A owns allocation schedules, variance band definitions, and quarterly budget package approval. Changes to this reference are reviewed with the same controls as forecast package metadata.
