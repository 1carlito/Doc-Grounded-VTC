# LedgerBridge Migration Kit

This repository contains the schema migration runner, SQL migration inventory, and operational configuration for the LedgerBridge reporting database. The migration kit is used by CI jobs, release engineers, and local development containers to keep the `ledgerbridge_core` schema aligned with application releases.

## Repository layout

```text
.
├── bin/
│   ├── lb-migrate
│   └── lb-schema-diff
├── config/
│   ├── migration.env.example
│   ├── migration.local.example
│   └── runner.yml
├── migrations/
│   ├── 2026_05_add_referral_source.sql
│   ├── 2026_05_archive_referral_notes.sql
│   ├── 2026_05_backfill_referral_owner.sql
│   ├── 2026_05_close_referral_gap.sql
│   ├── 2026_05_create_referral_audit.sql
│   ├── 2026_05_drop_referral_shadow.sql
│   ├── 2026_05_fix_referral_status.sql
│   ├── 2026_05_index_referral_events.sql
│   ├── 2026_05_merge_referral_flags.sql
│   ├── 2026_05_normalize_referral_codes.sql
│   ├── 2026_05_rebuild_referral_rollups.sql
│   ├── 2026_05_refresh_referral_views.sql
│   ├── 2026_05_remove_referral_duplicates.sql
│   ├── 2026_05_rename_referral_queue.sql
│   ├── 2026_05_seed_referral_reasons.sql
│   └── 2026_05_split_referral_contacts.sql
├── scripts/
│   ├── verify-checksums.sh
│   └── wait-for-replica.sh
└── tests/
    ├── fixtures/
    └── migration_runner_spec.rb
```

## Migration runner CLI reference

The `bin/lb-migrate` command wraps the internal migration engine and records execution metadata in `schema_migration_runs`. Flags are parsed by the runner before any database connection is opened, so invalid combinations fail without touching the target database.

```text
bin/lb-migrate --apply
bin/lb-migrate --baseline
bin/lb-migrate --check-lock
bin/lb-migrate --checksum-only
bin/lb-migrate --dry-run
bin/lb-migrate --emit-plan
bin/lb-migrate --force-lock
bin/lb-migrate --from-version
bin/lb-migrate --ignore-checksum
bin/lb-migrate --limit-batch
bin/lb-migrate --list-pending
bin/lb-migrate --no-advisory-lock
bin/lb-migrate --rollback-to
bin/lb-migrate --schema-only
bin/lb-migrate --target-version
bin/lb-migrate --verify-after
```

Common examples are stored in CI templates rather than this document. The runner accepts a single action flag per invocation. Version selectors and safety modifiers may be combined only when the action supports them. Rollback operations require a clean checksum table and a matching down migration block in every affected SQL file.

## Environment configuration

The migration container reads `config/migration.env.example` as the canonical list of supported keys. Secrets are injected by the deployment platform and are not committed to the repository. Numeric values are parsed as base-10 integers unless otherwise noted.

```dotenv
DATABASE_URL=postgres://ledgerbridge:ledgerbridge@localhost:5432/ledgerbridge_core
MIGRATION_ADVISORY_LOCK_KEY=441102
MIGRATION_BATCH_SIZE=25
MIGRATION_CHECKSUM_STRICT=true
MIGRATION_COMMAND_TIMEOUT_MS=900000
MIGRATION_DDL_LOCK_TIMEOUT_MS=15000
MIGRATION_DEFAULT_SCHEMA=public
MIGRATION_HISTORY_TABLE=schema_migration_runs
MIGRATION_LOG_LEVEL=info
MIGRATION_MAX_IDLE_MS=30000
MIGRATION_PLAN_OUTPUT=tmp/migration-plan.json
MIGRATION_REPLICA_LAG_LIMIT_MS=5000
MIGRATION_RETRY_BACKOFF_MS=2500
MIGRATION_RETRY_LIMIT=4
MIGRATION_STATEMENT_TIMEOUT_MS=600000
MIGRATION_VERIFY_ROW_COUNTS=true
```

`MIGRATION_CHECKSUM_STRICT` is enabled in all shared environments. Local development may disable it only for scratch databases. `MIGRATION_RETRY_LIMIT` applies to transient connection failures and serialization conflicts; it does not retry syntax errors, missing relations, or failed assertions inside migration SQL.

## Schema release ledger

Schema versions are tagged independently from application releases. The migration runner stores the applied schema version in `schema_migration_runs.schema_version` and compares it with the release manifest during deployment.

| Schema version | Release window | Notes |
| --- | --- | --- |
| v4.11.14 | 2026-04-20 | Referral queue index cleanup |
| v4.11.15 | 2026-04-22 | Owner backfill staging tables |
| v4.11.16 | 2026-04-24 | Referral audit trigger preparation |
| v4.11.17 | 2026-04-27 | Status normalization constraints |
| v4.11.18 | 2026-04-29 | Duplicate referral quarantine |
| v4.11.19 | 2026-05-01 | Rollup refresh scheduling |
| v4.11.20 | 2026-05-04 | Referral contact split precheck |
| v4.11.21 | 2026-05-06 | Close referral gap migration |
| v4.11.22 | 2026-05-08 | Referral reason seed update |
| v4.11.23 | 2026-05-11 | Shadow table retirement |
| v4.11.24 | 2026-05-13 | Queue rename compatibility view |
| v4.11.25 | 2026-05-15 | Event index rebuild |
| v4.11.26 | 2026-05-18 | Referral source expansion |
| v4.11.27 | 2026-05-20 | Archive note compaction |
| v4.11.28 | 2026-05-22 | Flag merge validation |
| v4.11.29 | 2026-05-25 | View refresh checksum update |

## Migration inventory notes

All SQL files in `migrations/` use the same structure: a metadata header, an `-- migrate:up` block, an optional verification block, and an `-- migrate:down` block when rollback is supported. File names are date-prefixed and use lower snake case. The May 2026 referral series is intentionally grouped because several migrations share temporary tables and validation views.

| File | Category | Rollback support |
| --- | --- | --- |
| migrations/2026_05_add_referral_source.sql | dimension update | yes |
| migrations/2026_05_archive_referral_notes.sql | archival | no |
| migrations/2026_05_backfill_referral_owner.sql | data backfill | yes |
| migrations/2026_05_close_referral_gap.sql | data correction | yes |
| migrations/2026_05_create_referral_audit.sql | audit schema | yes |
| migrations/2026_05_drop_referral_shadow.sql | cleanup | no |
| migrations/2026_05_fix_referral_status.sql | constraint repair | yes |
| migrations/2026_05_index_referral_events.sql | index maintenance | yes |
| migrations/2026_05_merge_referral_flags.sql | data merge | yes |
| migrations/2026_05_normalize_referral_codes.sql | normalization | yes |
| migrations/2026_05_rebuild_referral_rollups.sql | aggregate rebuild | no |
| migrations/2026_05_refresh_referral_views.sql | view refresh | yes |
| migrations/2026_05_remove_referral_duplicates.sql | deduplication | yes |
| migrations/2026_05_rename_referral_queue.sql | rename | yes |
| migrations/2026_05_seed_referral_reasons.sql | seed data | yes |
| migrations/2026_05_split_referral_contacts.sql | table split | yes |

## Operational behavior

The runner obtains a PostgreSQL advisory lock before applying any migration. Lock acquisition uses `MIGRATION_ADVISORY_LOCK_KEY` and respects `MIGRATION_DDL_LOCK_TIMEOUT_MS`. If the lock cannot be acquired, the process exits with code `75` and writes a structured event to standard error.

Checksum validation occurs before planning and after execution. The `--checksum-only` action compares local SQL files with the stored checksum table without applying changes. The `--verify-after` modifier runs row-count assertions and custom verification queries declared in migration headers.

Rollback planning is conservative. The runner refuses to cross a migration without a down block, refuses to roll back across a checksum mismatch, and refuses to run when the target version is not present in the local manifest. The schema ledger above is the source used by release automation for version comparisons.

## CI integration

The default CI job runs `bin/lb-migrate --dry-run` against an ephemeral PostgreSQL service, then runs `bin/lb-migrate --checksum-only` against the generated manifest. Deployment jobs use the same container image but receive environment-specific `DATABASE_URL` and timeout values from the platform secret store.

Artifacts generated by CI include `tmp/migration-plan.json`, `tmp/schema-diff.sql`, and `tmp/migration-checksums.json`. These files are ignored by Git and retained by the CI system for thirty days.
