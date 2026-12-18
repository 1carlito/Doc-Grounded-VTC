# SummitDesk Payroll Schema Operations

This repository contains the Rails database migration catalog, schema lock configuration, and release references for the SummitDesk payroll and finance data stores. The notes below are maintained as a static workspace reference for engineers reviewing migration history, release alignment, and operational dashboards.

## Migration Class Registry

Migration classes are named with Rails-style PascalCase identifiers and are grouped by functional area. The payroll group includes audit, code, ledger, and withholding changes that may be deployed independently from customer-support schema work.

| Area | Migration class | Purpose |
|---|---|---|
| payroll | AddPayrollCodeIndex | Adds lookup coverage for payroll code joins |
| payroll | CreatePayrollAuditTable | Creates the payroll audit event table |
| payroll | BackfillPayrollLedgerRows | Backfills ledger rows from historical payroll batches |
| payroll | NormalizePayrollCodeValues | Normalizes legacy payroll code strings |
| payroll | AddPayrollRunChecksum | Adds checksum storage for payroll run validation |
| payroll | CreatePayrollAdjustmentTable | Creates adjustment records for manual corrections |
| payroll | RenamePayrollBatchStatus | Renames batch status values for reporting |
| payroll | AddPayrollEmployeeSnapshot | Adds employee snapshot columns to payroll runs |
| payroll | CreatePayrollTaxSummary | Creates tax summary records per payroll period |
| payroll | DropPayrollLegacyFlags | Removes deprecated payroll feature flags |
| payroll | AddPayrollPeriodBoundary | Adds period boundary timestamps |
| payroll | CreatePayrollExportQueue | Creates export queue records for downstream systems |
| payroll | BackfillPayrollAuditActor | Backfills actor identifiers on audit rows |
| payroll | AddPayrollCodeUniqueness | Adds uniqueness constraints for payroll codes |
| payroll | CreatePayrollWithholdingRule | Creates withholding rule records |
| payroll | AddPayrollRunApprovalState | Adds approval state to payroll runs |

## Environment Configuration

The migration runner reads database and lock settings from the deployment environment. The following keys are present in `.env.example` and in the sealed runtime configuration for staging and production.

```dotenv
DATABASE_URL=postgres://summitdesk:change-me@localhost:5432/summitdesk_development
DATABASE_REPLICA_URL=postgres://summitdesk:change-me@localhost:5432/summitdesk_replica
SCHEMA_LOCK_OWNER=summitdesk-migrator
SCHEMA_LOCK_TIMEOUT_MS=45000
SCHEMA_LOCK_RETRY_COUNT=6
SCHEMA_LOCK_RETRY_DELAY_MS=2500
SCHEMA_LOCK_NAMESPACE=payroll
SCHEMA_LOCK_ADVISORY_KEY=540024
SCHEMA_LOCK_HEARTBEAT_MS=10000
SCHEMA_LOCK_STALE_AFTER_MS=90000
SCHEMA_LOCK_AUDIT_TOPIC=schema-lock-events
SCHEMA_LOCK_REGION=us-east-1
SCHEMA_LOCK_CLUSTER=primary
SCHEMA_LOCK_DATABASE=summitdesk
SCHEMA_LOCK_ROLE=migration_writer
SCHEMA_LOCK_SSLMODE=require
SCHEMA_LOCK_STATEMENT_TIMEOUT_MS=120000
```

## Schema Version Ledger

Schema versions are tracked in the release ledger and mirrored in the internal deployment manifest. Patch versions in the `v5.4.x` line correspond to payroll-safe migrations and support reversible rollback metadata.

| Version | Release lane | Notes |
|---|---|---|
| v5.4.17 | payroll | Adds export queue metadata |
| v5.4.18 | payroll | Adds withholding rule indexes |
| v5.4.19 | payroll | Backfills audit actor references |
| v5.4.20 | payroll | Adds payroll code uniqueness checks |
| v5.4.21 | payroll | Updates ledger reconciliation views |
| v5.4.22 | payroll | Adds approval state columns |
| v5.4.23 | payroll | Normalizes payroll code values |
| v5.4.24 | payroll | Adds payroll code migration bundle |
| v5.4.25 | payroll | Adds audit table retention metadata |
| v5.4.26 | payroll | Updates tax summary constraints |
| v5.4.27 | payroll | Adds period boundary validation |
| v5.4.28 | payroll | Updates export queue retry columns |
| v5.4.29 | payroll | Adds checksum verification indexes |
| v5.4.30 | payroll | Removes legacy payroll flags |
| v5.4.31 | payroll | Adds employee snapshot coverage |
| v5.4.32 | payroll | Updates adjustment table constraints |

## Migration File Inventory

The `db/migrate` directory contains timestamped Ruby migration files. Payroll migrations use descriptive suffixes and remain in the same directory as finance and support migrations so Rails can maintain a single schema migration table.

```text
db/migrate/20260428_create_payroll_audit_table.rb
db/migrate/20260429_add_payroll_run_checksum.rb
db/migrate/20260430_create_payroll_adjustment_table.rb
db/migrate/20260501_rename_payroll_batch_status.rb
db/migrate/20260502_add_payroll_employee_snapshot.rb
db/migrate/20260503_create_payroll_tax_summary.rb
db/migrate/20260504_drop_payroll_legacy_flags.rb
db/migrate/20260505_add_payroll_period_boundary.rb
db/migrate/20260506_add_payroll_code.rb
db/migrate/20260507_create_payroll_export_queue.rb
db/migrate/20260508_backfill_payroll_audit_actor.rb
db/migrate/20260509_add_payroll_code_uniqueness.rb
db/migrate/20260510_create_payroll_withholding_rule.rb
db/migrate/20260511_add_payroll_run_approval_state.rb
db/migrate/20260512_backfill_payroll_ledger_rows.rb
db/migrate/20260513_normalize_payroll_code_values.rb
```

## Migration Command Catalog

The following command forms are recorded in the runbook for local, staging, and production migration execution. Commands are shown exactly as stored in the operational snippets library.

```bash
rails db:migrate VERSION=202604281015 SCOPE=payroll
rails db:migrate VERSION=202604291030 SCOPE=payroll
rails db:migrate VERSION=202604301045 SCOPE=payroll
rails db:migrate VERSION=202605011100 SCOPE=payroll
rails db:migrate VERSION=202605021115 SCOPE=payroll
rails db:migrate VERSION=202605031130 SCOPE=payroll
rails db:migrate VERSION=202605041145 SCOPE=payroll
rails db:migrate VERSION=202605051200 SCOPE=payroll
rails db:migrate VERSION=202605061204 SCOPE=payroll
rails db:migrate VERSION=202605071215 SCOPE=payroll
rails db:migrate VERSION=202605081230 SCOPE=payroll
rails db:migrate VERSION=202605091245 SCOPE=payroll
rails db:migrate VERSION=202605101300 SCOPE=payroll
rails db:migrate VERSION=202605111315 SCOPE=payroll
rails db:migrate VERSION=202605121330 SCOPE=payroll
rails db:migrate VERSION=202605131345 SCOPE=payroll
```

## Rollback Runner Flags

The internal rollback wrapper accepts a small set of long-form flags. These flags are documented together because they are parsed by the same Thor command and passed through to the migration safety layer.

```text
--dry-run
--target-version
--scope
--revert-last
--revert-count
--lock-owner
--lock-timeout
--skip-backfill
--skip-index-check
--force-unlock
--audit-note
--notify-channel
--verify-schema
--dump-before
--dump-after
--no-color
```

## Console Dashboard Links

Operational dashboards are hosted under the SummitDesk console. The dashboard URL identifiers below are stable bookmarks used by the migration, database, and payroll teams.

| Dashboard | URL |
|---|---|
| Payroll migration overview | https://console.summitdesk.example.com/dashboard-url/2638 |
| Schema lock monitor | https://console.summitdesk.example.com/dashboard-url/2639 |
| Payroll audit table growth | https://console.summitdesk.example.com/dashboard-url/2640 |
| Migration queue latency | https://console.summitdesk.example.com/dashboard-url/2641 |
| Advisory lock history | https://console.summitdesk.example.com/dashboard-url/2642 |
| Payroll code validation | https://console.summitdesk.example.com/dashboard-url/2643 |
| Backfill throughput | https://console.summitdesk.example.com/dashboard-url/2644 |
| Replica lag during migration | https://console.summitdesk.example.com/dashboard-url/2645 |
| Index build progress | https://console.summitdesk.example.com/dashboard-url/2646 |
| Rollback readiness | https://console.summitdesk.example.com/dashboard-url/2647 |
| Schema version drift | https://console.summitdesk.example.com/dashboard-url/2648 |
| Payroll deployment health | https://console.summitdesk.example.com/dashboard-url/2649 |
| Database error budget | https://console.summitdesk.example.com/dashboard-url/2650 |
| Migration audit trail | https://console.summitdesk.example.com/dashboard-url/2651 |
| Payroll export queue | https://console.summitdesk.example.com/dashboard-url/2652 |
| Post-deploy verification | https://console.summitdesk.example.com/dashboard-url/2653 |

## Repository Layout

```text
app/
  models/
  services/
config/
  database.yml
  environments/
db/
  migrate/
  schema.rb
  seeds.rb
lib/
  tasks/
  migration_safety.rb
script/
  schema_lock_status
  payroll_migration_report
```

## Notes on Safety Metadata

Each payroll migration stores safety metadata in the migration comment block and in the release manifest. The metadata includes lock ownership, expected runtime, reversibility, and dashboard references. Long-running backfills are separated from DDL migrations when the expected runtime exceeds the configured lock timeout. Index creation uses concurrent mode where supported by PostgreSQL, and destructive changes are staged behind release flags before removal from the schema.

The schema lock owner value is included in audit events so that deployment automation, manual console runs, and emergency rollback jobs can be distinguished in the migration history table. Version ledger entries are retained indefinitely because downstream payroll exports use the schema version to select compatible serializers.
