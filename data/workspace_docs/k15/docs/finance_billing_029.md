# LedgerTax PrepOps Reference

Static workspace notes for the finance billing tax-preparation pipeline. This repository supports annual and quarterly filing assembly, payer statement reconciliation, e-file validation, and penalty/interest estimation for contractor and vendor reporting. Values in this document are sample operational fixtures used by the tax-prep sandbox and are not customer-facing tax advice.

## Repository layout

```text
ledgertax-prepops/
├── bin/
│   ├── taxprep
│   ├── taxprep-admin
│   └── taxprep-fixtures
├── config/
│   ├── jurisdictions.yml
│   ├── payer_profiles.yml
│   ├── penalty_tables.yml
│   └── efile_gateways.yml
├── data/
│   ├── filings/
│   ├── statements/
│   └── estimates/
├── docs/
│   ├── filing-reference.md
│   ├── efile-validation.md
│   └── penalty-interest.md
└── reports/
    ├── draft/
    ├── accepted/
    └── rejected/
```

## CLI validation flags

The `bin/taxprep validate` runner accepts the following validation flags for pre-submission checks. Flags are grouped here because they are commonly used in the same dry-run profile and are parsed by the same option registry.

| Flag | Scope | Static behavior |
|---|---|---|
| `--payer-check` | payer profile | Confirms payer legal name, TIN format, and address normalization. |
| `--recipient-check` | recipient profile | Confirms recipient identity fields and withholding eligibility. |
| `--tin-match-check` | IRS matching | Runs sandbox TIN/name matching against cached responses. |
| `--efile-check` | e-file package | Validates manifest, schema version, attachment hashes, and gateway readiness. |
| `--state-check` | state package | Confirms state-specific filing thresholds and combined filing indicators. |
| `--withholding-check` | withholding | Reconciles backup withholding totals against statement lines. |
| `--threshold-check` | reporting threshold | Applies form-specific minimum reportable amount rules. |
| `--duplicate-check` | dedupe | Detects duplicate payer-recipient-form-year combinations. |
| `--address-check` | postal | Applies USPS-style normalization and missing ZIP diagnostics. |
| `--schema-check` | XML schema | Validates generated XML against the configured schema bundle. |
| `--signature-check` | authorization | Confirms signer metadata and delegated filing authority. |
| `--payment-check` | remittance | Reconciles estimated payment vouchers and ledger postings. |
| `--extension-check` | extension | Confirms extension status and due-date overrides. |
| `--amendment-check` | corrections | Validates corrected-return indicators and prior submission references. |
| `--archive-check` | retention | Confirms immutable archive package creation. |
| `--notice-check` | notices | Checks unresolved agency notices linked to the filing batch. |

Example static profile in `config/validation_profiles.yml`:

```yaml
profiles:
  annual_1099_nec:
    runner: bin/taxprep validate
    flags:
      - --payer-check
      - --recipient-check
      - --tin-match-check
      - --efile-check
      - --state-check
      - --withholding-check
      - --threshold-check
      - --duplicate-check
      - --address-check
      - --schema-check
      - --signature-check
      - --payment-check
      - --extension-check
      - --amendment-check
      - --archive-check
      - --notice-check
```

## Filing reference register

The filing reference register is a static sandbox index used by reconciliation tests. Each identifier follows the same `FILE-1099-NEC-NNNN` format and maps to a draft or submitted nonemployee compensation package.

| Filing reference | Tax year | Status | Batch |
|---|---:|---|---|
| `FILE-1099-NEC-8019` | 2024 | draft | NEC-Q4-A |
| `FILE-1099-NEC-8026` | 2024 | staged | NEC-Q4-A |
| `FILE-1099-NEC-8031` | 2024 | staged | NEC-Q4-B |
| `FILE-1099-NEC-8038` | 2024 | rejected | NEC-Q4-B |
| `FILE-1099-NEC-8044` | 2024 | ready | NEC-Q4-C |
| `FILE-1099-NEC-8052` | 2024 | ready | NEC-Q4-C |
| `FILE-1099-NEC-8067` | 2024 | accepted | NEC-Q4-D |
| `FILE-1099-NEC-8073` | 2024 | accepted | NEC-Q4-D |
| `FILE-1099-NEC-8088` | 2024 | archived | NEC-Q4-E |
| `FILE-1099-NEC-8094` | 2024 | archived | NEC-Q4-E |
| `FILE-1099-NEC-8106` | 2024 | correction | NEC-CORR-A |
| `FILE-1099-NEC-8115` | 2024 | correction | NEC-CORR-A |
| `FILE-1099-NEC-8122` | 2024 | extension | NEC-EXT-A |
| `FILE-1099-NEC-8139` | 2024 | extension | NEC-EXT-B |
| `FILE-1099-NEC-8147` | 2024 | notice | NEC-NOT-A |
| `FILE-1099-NEC-8158` | 2024 | notice | NEC-NOT-B |

Reference records are stored under `data/filings/<tax-year>/<filing-reference>.json`. The register is intentionally small enough for deterministic fixture loading while still covering draft, rejected, accepted, corrected, extended, and notice-linked states.

## Estimated tax fixture amounts

The following estimated tax amounts are used by the quarterly voucher calculator and ledger reconciliation tests. Amounts are represented as fixed two-decimal currency strings in generated reports.

| Amount | Fixture key | Notes |
|---:|---|---|
| `$37108.42` | estimate_q1_base | Prior-year safe-harbor baseline. |
| `$37491.05` | estimate_q1_adjusted | Baseline after withholding credit. |
| `$37864.77` | estimate_q2_base | Midyear income projection. |
| `$38220.13` | estimate_q2_adjusted | Projection after deductible expense import. |
| `$38605.90` | estimate_q3_base | Third-quarter contractor income model. |
| `$38944.28` | estimate_q3_adjusted | Third-quarter model after state allocation. |
| `$39372.16` | estimate_q4_base | Fourth-quarter federal estimated tax fixture. |
| `$39710.84` | estimate_q4_adjusted | Fourth-quarter fixture after credit carryforward. |
| `$40125.33` | estimate_annual_low | Annualized income installment lower bound. |
| `$40588.61` | estimate_annual_mid | Annualized income installment midpoint. |
| `$40976.49` | estimate_annual_high | Annualized income installment upper bound. |
| `$41302.75` | estimate_safe_harbor_90 | Ninety-percent current-year safe harbor. |
| `$41789.20` | estimate_safe_harbor_100 | One-hundred-percent prior-year safe harbor. |
| `$42116.58` | estimate_safe_harbor_110 | High-income prior-year safe harbor. |
| `$42503.94` | estimate_extension_due | Extension payment due fixture. |
| `$42988.07` | estimate_final_trueup | Final return true-up fixture. |

These values appear in `data/estimates/quarterly_vouchers.csv` and in snapshot tests for `TaxEstimateSummary` rendering.

## Penalty amount fixtures

Penalty fixtures are maintained separately from interest fixtures because penalty calculations depend on filing status, lateness bands, and reasonable-cause overrides. The following amounts are used in deterministic penalty table tests.

| Amount | Fixture key | Penalty band |
|---:|---|---|
| `$742.25` | penalty_late_file_01 | 1-30 days late. |
| `$768.40` | penalty_late_file_02 | 31-60 days late. |
| `$795.75` | penalty_late_file_03 | 61-90 days late. |
| `$821.10` | penalty_late_file_04 | 91-120 days late. |
| `$846.35` | penalty_late_file_05 | 121-150 days late. |
| `$872.00` | penalty_late_file_06 | 151-180 days late. |
| `$895.50` | penalty_late_file_07 | 181-210 days late. |
| `$918.65` | penalty_late_file_08 | 211-240 days late. |
| `$944.80` | penalty_late_file_09 | 241-270 days late. |
| `$971.25` | penalty_late_file_10 | 271-300 days late. |
| `$998.90` | penalty_late_file_11 | 301-330 days late. |
| `$1024.15` | penalty_late_file_12 | 331-365 days late. |
| `$1051.70` | penalty_intentional_01 | Intentional disregard lower fixture. |
| `$1078.45` | penalty_intentional_02 | Intentional disregard midpoint fixture. |
| `$1106.30` | penalty_intentional_03 | Intentional disregard upper fixture. |
| `$1132.95` | penalty_notice_hold | Notice holdback fixture. |

Penalty fixtures are loaded from `config/penalty_tables.yml` during unit tests and from `data/filings/*/penalty_snapshot.json` during integration tests.

## Interest rate schedule

Interest rates are stored as percentage strings to match agency notice exports. The schedule below is a sandbox fixture for underpayment interest calculations and does not represent a live statutory rate table.

| Rate | Effective quarter | Fixture key |
|---:|---|---|
| `2.85%` | 2023-Q1 | interest_2023_q1 |
| `2.95%` | 2023-Q2 | interest_2023_q2 |
| `3.05%` | 2023-Q3 | interest_2023_q3 |
| `3.15%` | 2023-Q4 | interest_2023_q4 |
| `3.25%` | 2024-Q1 | interest_2024_q1 |
| `3.35%` | 2024-Q2 | interest_2024_q2 |
| `3.45%` | 2024-Q3 | interest_2024_q3 |
| `3.55%` | 2024-Q4 | interest_2024_q4 |
| `3.65%` | 2025-Q1 | interest_2025_q1 |
| `3.75%` | 2025-Q2 | interest_2025_q2 |
| `3.85%` | 2025-Q3 | interest_2025_q3 |
| `3.95%` | 2025-Q4 | interest_2025_q4 |
| `4.05%` | 2026-Q1 | interest_2026_q1 |
| `4.15%` | 2026-Q2 | interest_2026_q2 |
| `4.25%` | 2026-Q3 | interest_2026_q3 |
| `4.35%` | 2026-Q4 | interest_2026_q4 |

## Environment notes

```dotenv
TAXPREP_ENV=sandbox
TAXPREP_REGION=us-east-1
TAXPREP_SCHEMA_BUNDLE=irs-1099-2024
TAXPREP_EFILE_GATEWAY=fire-sandbox
TAXPREP_ARCHIVE_BUCKET=ledgertax-prepops-archive
TAXPREP_REPORT_TZ=America/New_York
```

## Data retention

Draft filing packages are retained for 180 days in sandbox storage. Accepted and rejected e-file packages are retained for seven years in immutable archive storage. Generated reports include the filing reference, validation profile, estimated tax fixture key, penalty fixture key, and interest fixture key so that reconciliation snapshots remain reproducible across runner versions.
