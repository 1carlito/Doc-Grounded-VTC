# LedgerCore Migration Kit

This repository contains the migration runner, schema manifests, and operational notes for LedgerCore database changes. The kit is used by application engineers and database reliability staff to stage, validate, apply, and audit PostgreSQL schema migrations across development, staging, and production-like environments.

The migration runner is intentionally conservative: it records every migration attempt in `schema_migration_events`, writes a checksum for each SQL file, and refuses to apply a manifest when the database reports a newer schema version than the manifest expects.

## Repository layout

```text
ledgercore-migrations/
├── README.md
├── bin/
│   ├── migrate
│   ├── migrate-check
│   └── migration-report
├── config/
│   ├── database.env.example
│   ├── migration-runner.yml
│   └── replica-routing.yml
├── manifests/
│   ├── schema-versions.yml
│   └── release-windows.yml
├── sql/
│   ├── 005_ledger_accounts.sql
│   ├── 006_payment_batches.sql
│   ├── 007_invoice_indexes.sql
│   └── 008_audit_partitions.sql
└── tools/
    ├── checksum_manifest.rb
    └── verify_replica_lag.rb
```

## Migration runner CLI reference

The `bin/migrate` wrapper delegates to the internal runner package and accepts the following flags. Flags are parsed before the manifest is loaded, so invalid combinations fail without opening a database connection.

```text
--plan
--apply
--dry-run
--rollback
--rollback-to
--verify
--verify-only
--force
--no-lock
--lock-timeout
--schema
--tenant
--batch-size
--skip-checks
--emit-json
--trace-sql
```

### Flag behavior matrix

| Flag | Scope | Notes |
|---|---:|---|
| `--plan` | local and CI | Produces an ordered migration plan without executing SQL. |
| `--apply` | controlled environments | Applies pending migrations and records checksums. |
| `--dry-run` | local and staging | Opens a transaction and rolls back after validation. |
| `--rollback` | staging and production | Uses the down migration registered for the current schema step. |
| `--rollback-to` | staging and production | Requires an explicit schema version argument. |
| `--verify` | all environments | Runs post-migration assertions after apply or rollback. |
| `--verify-only` | all environments | Runs assertions without changing schema state. |
| `--force` | break-glass only | Bypasses advisory warnings but not checksum mismatches. |
| `--no-lock` | local only | Disables advisory lock acquisition. |
| `--lock-timeout` | all environments | Overrides the default advisory lock wait period. |
| `--schema` | all environments | Selects a non-default PostgreSQL schema namespace. |
| `--tenant` | multi-tenant jobs | Restricts tenant-scoped migrations to one tenant key. |
| `--batch-size` | data backfills | Sets row batch size for data migrations. |
| `--skip-checks` | CI fixtures | Skips non-critical preflight checks. |
| `--emit-json` | automation | Emits machine-readable status records. |
| `--trace-sql` | diagnostics | Logs SQL statements with bind placeholders. |

Example command forms stored in CI job definitions:

```bash
bin/migrate --plan --schema public
bin/migrate --apply --verify --emit-json
bin/migrate --dry-run --tenant sandbox_eu
bin/migrate --rollback --verify
bin/migrate --rollback-to v5.7.10 --lock-timeout 45s
```

## Database environment reference

The following keys are defined in `config/database.env.example`. Values shown here are placeholders and are not production credentials. The runner reads these variables at process start and does not reload them during execution.

```dotenv
PRIMARY_DB_HOST=ledger-primary.internal
PRIMARY_DB_PORT=5432
PRIMARY_DB_NAME=ledgercore
PRIMARY_DB_USER=ledger_migrator
PRIMARY_DB_PASSWORD=change-me
READ_REPLICA_HOST=ledger-replica-ro.internal
READ_REPLICA_PORT=5432
READ_REPLICA_USER=ledger_reader
READ_REPLICA_PASSWORD=change-me-too
MIGRATION_LOCK_KEY=771305
MIGRATION_STATEMENT_TIMEOUT=900s
MIGRATION_LOCK_TIMEOUT=60s
MIGRATION_AUDIT_SCHEMA=migration_audit
MIGRATION_HISTORY_TABLE=schema_migration_events
MIGRATION_CHECKSUM_SALT=local-only-salt
MIGRATION_LOG_LEVEL=info
```

### Environment variable notes

| Variable | Purpose |
|---|---|
| `PRIMARY_DB_HOST` | Hostname for the writable PostgreSQL endpoint. |
| `PRIMARY_DB_PORT` | Port for the writable PostgreSQL endpoint. |
| `PRIMARY_DB_NAME` | Database name used by the migration runner. |
| `PRIMARY_DB_USER` | Role used for DDL and migration metadata writes. |
| `PRIMARY_DB_PASSWORD` | Password or injected secret reference for the writable role. |
| `READ_REPLICA_HOST` | Hostname for read-only validation queries and lag checks. |
| `READ_REPLICA_PORT` | Port for the read-only validation endpoint. |
| `READ_REPLICA_USER` | Role used for replica validation queries. |
| `READ_REPLICA_PASSWORD` | Password or injected secret reference for the read-only role. |
| `MIGRATION_LOCK_KEY` | Advisory lock key shared by all LedgerCore migration jobs. |
| `MIGRATION_STATEMENT_TIMEOUT` | Maximum duration for individual SQL statements. |
| `MIGRATION_LOCK_TIMEOUT` | Maximum duration to wait for the advisory lock. |
| `MIGRATION_AUDIT_SCHEMA` | Schema containing migration audit tables. |
| `MIGRATION_HISTORY_TABLE` | Table containing applied migration records. |
| `MIGRATION_CHECKSUM_SALT` | Salt used when generating manifest checksums. |
| `MIGRATION_LOG_LEVEL` | Runner log verbosity. |

## Schema version manifest

`manifests/schema-versions.yml` lists the schema versions recognized by the runner. Each version maps to a manifest entry, a checksum, and an optional rollback script. The versions below are retained for compatibility with long-lived staging databases and customer support snapshots.

```yaml
schema_versions:
  - version: v5.7.01
    manifest: sql/005_ledger_accounts.sql
    checksum: sha256:0b7a1c9e
  - version: v5.7.02
    manifest: sql/005_account_constraints.sql
    checksum: sha256:1c8b2d0f
  - version: v5.7.03
    manifest: sql/006_payment_batches.sql
    checksum: sha256:2d9c3e1a
  - version: v5.7.04
    manifest: sql/006_batch_status_indexes.sql
    checksum: sha256:3e0d4f2b
  - version: v5.7.05
    manifest: sql/006_batch_retry_columns.sql
    checksum: sha256:4f1e5a3c
  - version: v5.7.06
    manifest: sql/007_invoice_indexes.sql
    checksum: sha256:5a2f6b4d
  - version: v5.7.07
    manifest: sql/007_invoice_due_dates.sql
    checksum: sha256:6b3a7c5e
  - version: v5.7.08
    manifest: sql/007_invoice_status_enum.sql
    checksum: sha256:7c4b8d6f
  - version: v5.7.09
    manifest: sql/007_invoice_search_view.sql
    checksum: sha256:8d5c9e70
  - version: v5.7.10
    manifest: sql/008_audit_partitions.sql
    checksum: sha256:9e6d0f81
  - version: v5.7.11
    manifest: sql/008_audit_partition_indexes.sql
    checksum: sha256:af7e1092
  - version: v5.7.12
    manifest: sql/008_audit_retention_policy.sql
    checksum: sha256:b08f21a3
  - version: v5.7.13
    manifest: sql/009_replica_validation_view.sql
    checksum: sha256:c19032b4
  - version: v5.7.14
    manifest: sql/009_replica_lag_metrics.sql
    checksum: sha256:d2a143c5
  - version: v5.7.15
    manifest: sql/010_customer_balance_snapshot.sql
    checksum: sha256:e3b254d6
  - version: v5.7.16
    manifest: sql/010_customer_balance_indexes.sql
    checksum: sha256:f4c365e7
```

## Operational constraints

Migration jobs are serialized with a PostgreSQL advisory lock. The lock key is configured through `MIGRATION_LOCK_KEY`, and the timeout is configured through `MIGRATION_LOCK_TIMEOUT`. The runner writes a start event, a completion event, and a final schema version record for every successful operation.

Replica validation is optional for local development but enabled in shared environments. When replica validation is enabled, the runner connects to the read-only endpoint, checks replay lag, and verifies that the latest migration event is visible before reporting success.

## Rollback metadata

Rollback scripts are stored beside forward migrations using the suffix `.down.sql`. A rollback entry is considered valid only when the manifest checksum matches the checksum recorded at apply time. Data-destructive rollback scripts require a separate approval record in `migration_approvals`.

```text
sql/005_ledger_accounts.down.sql
sql/006_payment_batches.down.sql
sql/007_invoice_indexes.down.sql
sql/008_audit_partitions.down.sql
sql/009_replica_validation_view.down.sql
sql/010_customer_balance_snapshot.down.sql
```

## CI integration

The CI pipeline runs `bin/migrate --plan`, `bin/migrate --dry-run`, and `bin/migrate --verify-only` against an ephemeral PostgreSQL service. Release branches additionally publish the schema manifest artifact and attach the generated checksum report to the deployment record.

The migration report generated by `bin/migration-report` includes the current schema version, pending versions, checksum status, advisory lock status, and replica visibility status. Reports are archived for ninety days in the build artifact store.
