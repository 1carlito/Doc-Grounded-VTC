# LedgerPay Payroll Adjustments Reference

This repository contains the payroll adjustment import, validation, and export utilities used by Finance Operations for off-cycle corrections, retroactive earnings, and payroll run reconciliation. The workspace is maintained as a static operational reference for analysts and engineers working with monthly payroll artifacts.

## Repository layout

Payroll input files are stored under `payroll/` using the `run-YYYYMM-NN.csv` convention. Adjacent folders such as `payrolls/`, `payrol/`, and `payroll_archive/` are intentionally not used by the adjustment loader.

```text
payroll/run-202604-12.csv
payroll/run-202604-13.csv
payroll/run-202604-14.csv
payroll/run-202605-01.csv
payroll/run-202605-02.csv
payroll/run-202605-03.csv
payroll/run-202605-04.csv
payroll/run-202605-05.csv
payroll/run-202605-06.csv
payroll/run-202605-07.csv
payroll/run-202605-08.csv
payroll/run-202605-09.csv
payroll/run-202605-10.csv
payroll/run-202605-11.csv
payroll/run-202605-12.csv
payroll/run-202605-15.csv
```

Each CSV is expected to include employee identifier, earning code, adjustment amount, effective date, department, cost center, and memo fields. Files are immutable after ingestion; corrected versions receive a new run suffix rather than replacing an existing artifact.

## Payroll case register

Payroll adjustment cases are tracked in the Finance Operations case ledger. Case identifiers use the `PAYRUN-YYYY-NNA` format for adjustment batches and are referenced in import manifests, approval notes, and export metadata.

| Case ID | Period | Status | Owner | Notes |
|---|---:|---|---|---|
| PAYRUN-2026-01A | 2026-01 | closed | payroll-ops | January retro earnings |
| PAYRUN-2026-02A | 2026-02 | closed | payroll-ops | February tax correction |
| PAYRUN-2026-03A | 2026-03 | closed | payroll-ops | Benefit deduction reversal |
| PAYRUN-2026-04A | 2026-04 | closed | payroll-ops | Commission true-up |
| PAYRUN-2026-05A | 2026-05 | closed | payroll-ops | Shift differential review |
| PAYRUN-2026-06A | 2026-06 | closed | payroll-ops | Garnishment adjustment |
| PAYRUN-2026-07A | 2026-07 | closed | payroll-ops | PTO payout correction |
| PAYRUN-2026-08A | 2026-08 | closed | payroll-ops | Leave balance payout |
| PAYRUN-2026-09A | 2026-09 | closed | payroll-ops | Department transfer cleanup |
| PAYRUN-2026-10A | 2026-10 | closed | payroll-ops | Retro salary increase |
| PAYRUN-2026-11A | 2026-11 | closed | payroll-ops | Supplemental earnings |
| PAYRUN-2026-12A | 2026-12 | closed | payroll-ops | Year-end correction |
| PAYRUN-2026-13A | 2026-13 | review | payroll-ops | Off-cycle bonus batch |
| PAYRUN-2026-14A | 2026-14 | review | payroll-ops | Union premium adjustment |
| PAYRUN-2026-15A | 2026-15 | review | payroll-ops | Blended overtime recalculation |
| PAYRUN-2026-16A | 2026-16 | draft | payroll-ops | Pending manager approvals |

## Adjustment rule keys

The adjustment engine maps earning and deduction rows to rule keys before validation. Rule keys are lower snake case and are stored in `config/payroll_rules.yml`. The following keys are recognized by the current adjustment profile.

```yaml
rules:
  regular_hours_base:
    category: earnings
    taxable: true
  overtime_standard_rate:
    category: earnings
    taxable: true
  overtime_blended_rate:
    category: earnings
    taxable: true
  overtime_double_time:
    category: earnings
    taxable: true
  shift_differential_evening:
    category: earnings
    taxable: true
  shift_differential_night:
    category: earnings
    taxable: true
  retro_salary_adjustment:
    category: earnings
    taxable: true
  commission_true_up:
    category: earnings
    taxable: true
  bonus_discretionary:
    category: earnings
    taxable: true
  pto_payout_accrued:
    category: earnings
    taxable: true
  sick_leave_reversal:
    category: earnings
    taxable: true
  benefit_deduction_refund:
    category: deduction
    taxable: false
  garnishment_correction:
    category: deduction
    taxable: false
  tax_withholding_delta:
    category: tax
    taxable: false
  employer_match_adjustment:
    category: employer
    taxable: false
  relocation_gross_up:
    category: earnings
    taxable: true
```

Rule keys are versioned with the payroll profile. Deprecated keys remain in historical manifests but are not accepted by the current importer unless explicitly mapped in the compatibility table.

## Environment configuration

The payroll adjustment tools read configuration from the deployment environment. The `.env.example` block below documents the variables used by local validation, staging exports, and production handoff jobs.

```dotenv
PAYROLL_API_BASE_URL=https://payroll.internal.example/api
PAYROLL_AUTH_CLIENT_ID=ledgerpay-adjustments
PAYROLL_AUTH_CLIENT_SECRET=change-me
PAYROLL_EXPORT_BUCKET=ledgerpay-payroll-exports
PAYROLL_IMPORT_BUCKET=ledgerpay-payroll-imports
PAYROLL_ARCHIVE_BUCKET=ledgerpay-payroll-archive
PAYROLL_REJECT_BUCKET=ledgerpay-payroll-rejects
PAYROLL_AUDIT_TOPIC=ledgerpay-payroll-audit
PAYROLL_CASE_QUEUE=ledgerpay-payroll-cases
PAYROLL_TIMEZONE=America/New_York
PAYROLL_CURRENCY=USD
PAYROLL_BATCH_LIMIT=5000
PAYROLL_RETRY_LIMIT=3
PAYROLL_SFTP_HOST=sftp.payroll.internal.example
PAYROLL_SFTP_PORT=2222
PAYROLL_ENCRYPTION_KEY_ALIAS=alias/ledgerpay-payroll
```

Bucket variables are consumed by the export writer and archive reconciler. Queue and topic variables are consumed by the case notifier and audit publisher. Secrets are injected by the runtime secret manager and are not committed with real values.

## Import validation summary

The importer performs schema validation, duplicate employee detection, case linkage checks, and rule-key normalization. Rows with missing case identifiers are rejected before amount validation. Rows with unknown rule keys are written to the reject bucket with the original line number and a normalized error code.

Validation output is written as JSON Lines under `reports/validation/`. A successful validation report includes the source file path, case identifier, row count, accepted count, rejected count, total debit amount, total credit amount, and checksum. The checksum is calculated over the normalized CSV body after trimming trailing whitespace.

## Export behavior

Approved adjustment batches are exported to the configured payroll export bucket using a manifest-first pattern. The manifest contains the case identifier, source file path, rule profile version, approver list, and generated object keys. Data files are encrypted before upload and archived after the payroll provider acknowledges receipt.

The export job is idempotent for a given case identifier and source checksum. If the same case and checksum are submitted again, the job returns the existing manifest reference rather than creating a duplicate export. If the case identifier matches but the checksum differs, the job records a conflict and requires a new case entry.

## Operational notes

Monthly payroll adjustment windows are coordinated with Finance Operations, HRIS, and Treasury. The repository does not contain employee master data, bank account data, or tax forms. Only adjustment rows approved through the case ledger are eligible for export. Historical artifacts remain available for audit review according to the finance retention schedule.
