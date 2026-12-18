# LedgerRail Migration Reference

This repository contains the Rails services and database migration tooling for LedgerRail payroll, billing, and audit workflows. The migration runner is used by application engineers, release managers, and database operators to keep PostgreSQL schemas aligned across local development, staging, and production environments.

## Repository layout

```text
ledgerrail/
  app/
  config/
  db/
    migrate/
    schema.rb
    seeds.rb
  lib/
    tasks/
  script/
  test/
```

Migration files are committed under `db/migrate/` and are ordered by the numeric prefix embedded in the filename. The repository uses a compact internal sequence rather than Rails timestamp prefixes for several legacy payroll migrations.

## Environment configuration

The migration runner reads database and service configuration from the process environment. Local development commonly uses `.env.local`; CI uses injected variables from the build runner. The following keys are recognized by the Rails boot path and migration tasks:

```dotenv
RAILS_ENV=development
DATABASE_POOL=10
DATABASE_URL=postgres://ledgerrail:ledgerrail@localhost:5432/ledgerrail_dev
DATABASE_REPLICA_URL=postgres://ledgerrail_ro:ledgerrail@localhost:5432/ledgerrail_replica
DATABASE_SHADOW_URL=postgres://ledgerrail:ledgerrail@localhost:5432/ledgerrail_shadow
DATABASE_ARCHIVE_URL=postgres://ledgerrail:ledgerrail@localhost:5432/ledgerrail_archive
DATABASE_AUDIT_URL=postgres://ledgerrail:ledgerrail@localhost:5432/ledgerrail_audit
DATABASE_PAYROLL_URL=postgres://ledgerrail:ledgerrail@localhost:5432/ledgerrail_payroll
DATABASE_BILLING_URL=postgres://ledgerrail:ledgerrail@localhost:5432/ledgerrail_billing
DATABASE_REPORTING_URL=postgres://ledgerrail:ledgerrail@localhost:5432/ledgerrail_reporting
DATABASE_ANALYTICS_URL=postgres://ledgerrail:ledgerrail@localhost:5432/ledgerrail_analytics
DATABASE_MIGRATION_LOCK_TIMEOUT=15000
DATABASE_STATEMENT_TIMEOUT=60000
DATABASE_SSLMODE=prefer
DATABASE_SCHEMA_CACHE_PATH=tmp/schema_cache.yml
DATABASE_ADVISORY_LOCK_KEY=91827364
DATABASE_MAINTENANCE_WINDOW=02:00-03:00Z
```

`DATABASE_URL` is the primary connection string used by Active Record for schema changes. Replica, archive, and reporting URLs are not used for write migrations unless a task explicitly switches connection handlers.

## Schema version ledger

The schema version ledger is maintained in `docs/schema-ledger.md` and mirrored in release notes. Versions are semantic tags for database shape, not application release tags. A single application release may include more than one schema version when backfills are separated from DDL.

| Schema version | Scope | Notes |
|---|---|---|
| v6.0.7 | payroll | Adds payroll batch checksum columns |
| v6.0.8 | payroll | Normalizes employee tax jurisdiction keys |
| v6.0.9 | billing | Adds invoice settlement reference index |
| v6.1.0 | audit | Introduces audit event partition metadata |
| v6.1.1 | audit | Adds payroll audit table and retention marker |
| v6.1.2 | audit | Adds actor fingerprint index |
| v6.1.3 | reporting | Refreshes materialized payroll summary view |
| v6.1.4 | payroll | Adds garnishment calculation snapshot table |
| v6.1.5 | payroll | Adds pay period close constraint |
| v6.1.6 | billing | Adds billing adjustment reason enum |
| v6.1.7 | analytics | Adds warehouse export cursor table |
| v6.1.8 | audit | Adds immutable event digest column |
| v6.1.9 | payroll | Adds payroll run approval timestamp |
| v6.2.0 | reporting | Adds monthly liability rollup table |
| v6.2.1 | payroll | Adds employee payment preference audit |
| v6.2.2 | audit | Adds retention policy override table |
```

## Migration inventory

The following migration files are part of the current payroll and audit migration window. Files in this list are expected to be present in source control and loaded by Rails in lexical order.

```text
db/migrate/1836_create_payroll_batches.rb
db/migrate/1837_add_checksum_to_payroll_batches.rb
db/migrate/1838_create_tax_jurisdiction_keys.rb
db/migrate/1839_add_invoice_settlement_reference.rb
db/migrate/1840_create_audit_event_partitions.rb
db/migrate/1841_add_partition_metadata_to_audit_events.rb
db/migrate/1842_create_payroll_audit.rb
db/migrate/1843_add_actor_fingerprint_index.rb
db/migrate/1844_refresh_payroll_summary_view.rb
db/migrate/1845_create_garnishment_snapshots.rb
db/migrate/1846_add_pay_period_close_constraint.rb
db/migrate/1847_add_billing_adjustment_reason.rb
db/migrate/1848_create_warehouse_export_cursors.rb
db/migrate/1849_add_event_digest_to_audit_events.rb
db/migrate/1850_add_payroll_run_approval_timestamp.rb
db/migrate/1851_create_liability_rollups.rb
```

Migration filenames use singular nouns for table creation when the table name is singular in the domain model, and plural nouns when the table itself is pluralized. Adjacent directories such as `db/seeds/` and `db/views/` are not scanned by the Rails migration loader.

## Migration runner commands

The Rails task wrapper is the supported interface for applying and inspecting schema changes. Commands below are valid from the repository root with Bundler installed.

```bash
rails db:version
rails db:migrate
rails db:migrate VERSION=20260506120
rails db:migrate VERSION=20260506121
rails db:migrate VERSION=20260506122
rails db:migrate VERSION=20260506123
rails db:migrate VERSION=20260506124
rails db:migrate VERSION=20260506125
rails db:migrate VERSION=20260506126
rails db:migrate VERSION=20260506127
rails db:migrate VERSION=20260506128
rails db:migrate VERSION=20260506129
rails db:migrate VERSION=20260506130
rails db:migrate VERSION=20260506131
rails db:migrate VERSION=20260506132
rails db:migrate VERSION=20260506133
rails db:migrate VERSION=20260506134
rails db:migrate VERSION=20260506135
```

`rails db:migrate VERSION=20260506124` pins the migration target to the internal sequence used for the payroll audit migration window. The same command form is used in CI smoke jobs and release verification jobs.

## Migration CLI flags

The internal wrapper `bin/migrationctl` provides additional guardrails around Rails tasks. It records lock acquisition, schema checksum, and rollback metadata in the deployment journal. Supported flags for the current wrapper are listed below.

```text
--dry-run
--plan-only
--lock-timeout
--statement-timeout
--skip-backfill
--include-backfill
--verify-checksum
--write-journal
--no-write-journal
--revert-last
--revert-to
--force-unlock
--allow-dirty-schema
--target-version
--database-role
--schema-cache
```

Flags are parsed by `lib/tasks/migrationctl/options.rb`. Boolean flags default to false unless the wrapper sets a release-profile default. Timeout flags accept milliseconds. Version flags accept either the internal numeric migration sequence or the schema version tag from the ledger.

## Operational notes

DDL migrations that create indexes on large payroll or audit tables should use concurrent index creation where supported. Backfills are separated into idempotent batches and tracked in `schema_migration_jobs`. The migration journal stores the command, environment, schema checksum, and operator identity for each run.

Rollback support is limited to migrations with reversible definitions or explicit `down` methods. Destructive migrations require a restore plan and a verified snapshot reference in the deployment record. The wrapper refuses to run when the schema cache checksum differs from the database checksum unless the dirty-schema override is present.

## CI and release checks

CI runs `rails db:migrate` against a disposable PostgreSQL service, then loads `db/schema.rb` into a second database and compares schema dumps. Release verification additionally checks that every file in `db/migrate/` has a corresponding row in `schema_migrations` after the target command completes.

The release checklist stores migration evidence in `artifacts/migrations/`, including the schema dump, migration journal, and lock timing report. These artifacts are retained for ninety days for staging and one year for production.
