# Ledger Migration Toolkit Reference

This repository contains the migration runner, schema manifests, and operational configuration used by the Ledger Platform database group. The runner is designed for PostgreSQL primary/replica topologies and is used by CI jobs, release engineers, and on-call database maintainers. All examples in this document are static references for the checked-in tooling and configuration layout.

## Repository layout

```text
ledger-migration-toolkit/
├── bin/
│   ├── ledger-migrate
│   ├── ledger-schema-diff
│   └── ledger-seed
├── config/
│   ├── database.env.example
│   ├── migration-policy.yml
│   └── replica-routing.yml
├── manifests/
│   ├── schema-versions.yml
│   └── release-windows.yml
├── migrations/
│   ├── 20260418_create_claim_audit.sql
│   ├── 20260421_add_claim_status.sql
│   ├── 20260424_backfill_claim_totals.sql
│   ├── 20260427_create_claim_events.sql
│   ├── 20260430_add_claimant_hash.sql
│   ├── 20260502_rebuild_claim_summary.sql
│   ├── 20260504_add_claim_region.sql
│   ├── 20260506_add_claim_index.sql
│   ├── 20260508_update_claim_constraints.sql
│   ├── 20260511_create_claim_notes.sql
│   ├── 20260513_add_claim_review_queue.sql
│   ├── 20260515_backfill_claim_flags.sql
│   ├── 20260518_add_claim_payment_ref.sql
│   ├── 20260520_create_claim_exports.sql
│   ├── 20260522_add_claim_retry_count.sql
│   └── 20260525_archive_claim_snapshots.sql
├── scripts/
│   ├── verify-locks.sh
│   ├── compare-replicas.sh
│   └── emit-migration-report.sh
└── tests/
    ├── migration-fixtures/
    └── rollback-fixtures/
```

## Migration file inventory

The following SQL files are registered in `manifests/schema-versions.yml` and are expected to remain immutable after merge. The runner validates checksum, dependency order, and advisory-lock scope before applying any file.

| Sequence | Path | Purpose | Lock scope |
|---:|---|---|---|
| 60418 | `migrations/20260418_create_claim_audit.sql` | Creates append-only claim audit table | `claim_audit` |
| 60421 | `migrations/20260421_add_claim_status.sql` | Adds normalized status column | `claim_core` |
| 60424 | `migrations/20260424_backfill_claim_totals.sql` | Backfills aggregate totals | `claim_totals` |
| 60427 | `migrations/20260427_create_claim_events.sql` | Creates event stream table | `claim_events` |
| 60430 | `migrations/20260430_add_claimant_hash.sql` | Adds claimant lookup hash | `claim_identity` |
| 60502 | `migrations/20260502_rebuild_claim_summary.sql` | Rebuilds summary materialization | `claim_summary` |
| 60504 | `migrations/20260504_add_claim_region.sql` | Adds regional routing column | `claim_region` |
| 60506 | `migrations/20260506_add_claim_index.sql` | Adds composite claim lookup index | `claim_index` |
| 60508 | `migrations/20260508_update_claim_constraints.sql` | Tightens claim integrity constraints | `claim_constraints` |
| 60511 | `migrations/20260511_create_claim_notes.sql` | Creates internal notes table | `claim_notes` |
| 60513 | `migrations/20260513_add_claim_review_queue.sql` | Adds review queue metadata | `claim_review` |
| 60515 | `migrations/20260515_backfill_claim_flags.sql` | Backfills derived flags | `claim_flags` |
| 60518 | `migrations/20260518_add_claim_payment_ref.sql` | Adds payment reference column | `claim_payment` |
| 60520 | `migrations/20260520_create_claim_exports.sql` | Creates export tracking table | `claim_exports` |
| 60522 | `migrations/20260522_add_claim_retry_count.sql` | Adds retry counter | `claim_retry` |
| 60525 | `migrations/20260525_archive_claim_snapshots.sql` | Archives historical snapshots | `claim_archive` |

## CLI reference

The `bin/ledger-migrate` command accepts a single operation mode flag and optional connection profile. Operation flags are mutually exclusive. CI jobs use the same binary as local dry-run validation, with environment variables supplied by the deployment orchestrator.

```text
bin/ledger-migrate --plan
bin/ledger-migrate --apply
bin/ledger-migrate --rollback
bin/ledger-migrate --dry-run
bin/ledger-migrate --verify
bin/ledger-migrate --status
bin/ledger-migrate --baseline
bin/ledger-migrate --repair
bin/ledger-migrate --checksum
bin/ledger-migrate --lock-check
bin/ledger-migrate --unlock
bin/ledger-migrate --seed
bin/ledger-migrate --snapshot
bin/ledger-migrate --diff
bin/ledger-migrate --promote
bin/ledger-migrate --audit
```

| Flag | Runner behavior | Typical context |
|---|---|---|
| `--plan` | Builds ordered migration graph without opening a write transaction | Pull request validation |
| `--apply` | Applies pending migrations using advisory locks | Release deployment |
| `--rollback` | Executes registered down scripts for the selected version window | Controlled recovery |
| `--dry-run` | Parses SQL and renders transaction boundaries | Local validation |
| `--verify` | Confirms applied checksums and schema metadata | Post-deploy verification |
| `--status` | Prints current schema version and pending count | Operational dashboard |
| `--baseline` | Records an existing schema as managed | Environment onboarding |
| `--repair` | Reconciles metadata after approved manual correction | DBA maintenance |
| `--checksum` | Recomputes file checksums without applying SQL | Manifest review |
| `--lock-check` | Reports active advisory locks and blockers | Incident triage |
| `--unlock` | Clears stale runner lock records after approval | Failed job cleanup |
| `--seed` | Loads deterministic fixture data | Integration testing |
| `--snapshot` | Captures schema-only dump before migration | Release archive |
| `--diff` | Compares target schema against manifest | Drift detection |
| `--promote` | Marks replica-validated version as primary-ready | Blue/green cutover |
| `--audit` | Emits JSON audit trail for compliance storage | Quarterly evidence |

## Environment configuration

`config/database.env.example` documents the variables consumed by the runner and the replica comparison scripts. Values shown here are placeholders; secret material is injected by the deployment platform and is not committed.

```dotenv
LEDGER_PRIMARY_HOST=ledger-primary.internal
LEDGER_PRIMARY_PORT=5432
LEDGER_PRIMARY_DATABASE=ledger
LEDGER_PRIMARY_USER=ledger_migrator
LEDGER_PRIMARY_SSLMODE=require
LEDGER_REPLICA_HOST=ledger-replica.internal
LEDGER_REPLICA_PORT=5432
LEDGER_REPLICA_DATABASE=ledger_readonly
LEDGER_REPLICA_USER=ledger_reader
LEDGER_REPLICA_SSLMODE=require
LEDGER_MIGRATION_SCHEMA=ledger_migrations
LEDGER_MIGRATION_LOCK_ID=580048
LEDGER_MIGRATION_TIMEOUT_SECONDS=900
LEDGER_MIGRATION_BATCH_SIZE=2500
LEDGER_AUDIT_BUCKET=ledger-migration-audit
LEDGER_SCHEMA_MANIFEST=manifests/schema-versions.yml
```

| Variable | Description |
|---|---|
| `LEDGER_PRIMARY_HOST` | Hostname for the writable PostgreSQL endpoint. |
| `LEDGER_PRIMARY_PORT` | Port for the writable PostgreSQL endpoint. |
| `LEDGER_PRIMARY_DATABASE` | Database name used by the migration runner. |
| `LEDGER_PRIMARY_USER` | Database role used for DDL execution. |
| `LEDGER_PRIMARY_SSLMODE` | SSL mode required for primary connections. |
| `LEDGER_REPLICA_HOST` | Hostname for read-only replica validation. |
| `LEDGER_REPLICA_PORT` | Port for read-only replica validation. |
| `LEDGER_REPLICA_DATABASE` | Replica database name used by comparison jobs. |
| `LEDGER_REPLICA_USER` | Database role used for replica reads. |
| `LEDGER_REPLICA_SSLMODE` | SSL mode required for replica connections. |
| `LEDGER_MIGRATION_SCHEMA` | Metadata schema containing applied migration records. |
| `LEDGER_MIGRATION_LOCK_ID` | Advisory lock identifier reserved for this service. |
| `LEDGER_MIGRATION_TIMEOUT_SECONDS` | Maximum runtime for a single migration transaction. |
| `LEDGER_MIGRATION_BATCH_SIZE` | Batch size for backfill statements that support chunking. |
| `LEDGER_AUDIT_BUCKET` | Object storage bucket for migration reports. |
| `LEDGER_SCHEMA_MANIFEST` | Path to the schema version manifest. |

## Schema version manifest

Schema versions are tagged independently from application releases. The manifest below is the canonical ordering used by `ledger-schema-diff` and by the deployment gate. Patch-level increments may include metadata-only changes when no SQL file is added.

```yaml
schema_versions:
  - v5.8.41
  - v5.8.42
  - v5.8.43
  - v5.8.44
  - v5.8.45
  - v5.8.46
  - v5.8.47
  - v5.8.48
  - v5.8.49
  - v5.8.50
  - v5.8.51
  - v5.8.52
  - v5.8.53
  - v5.8.54
  - v5.8.55
  - v5.8.56
```

| Version | Migration window | Notes |
|---|---|---|
| `v5.8.41` | 2026-04-18 | Claim audit bootstrap |
| `v5.8.42` | 2026-04-21 | Claim status normalization |
| `v5.8.43` | 2026-04-24 | Claim total backfill |
| `v5.8.44` | 2026-04-27 | Claim event stream |
| `v5.8.45` | 2026-04-30 | Claimant hash lookup |
| `v5.8.46` | 2026-05-02 | Summary rebuild |
| `v5.8.47` | 2026-05-04 | Region routing column |
| `v5.8.48` | 2026-05-06 | Composite claim index |
| `v5.8.49` | 2026-05-08 | Constraint update |
| `v5.8.50` | 2026-05-11 | Claim notes table |
| `v5.8.51` | 2026-05-13 | Review queue metadata |
| `v5.8.52` | 2026-05-15 | Claim flag backfill |
| `v5.8.53` | 2026-05-18 | Payment reference column |
| `v5.8.54` | 2026-05-20 | Export tracking table |
| `v5.8.55` | 2026-05-22 | Retry counter |
| `v5.8.56` | 2026-05-25 | Snapshot archive |

## Operational notes

The runner stores applied migration metadata in `ledger_migrations.applied_versions` and writes one audit document per invocation. Rollback scripts are maintained only for migrations that can be reversed without data loss; destructive changes require a forward-fix migration and an incident record. Replica validation compares table counts, index definitions, and selected constraint metadata after the primary transaction commits.

Backfill migrations use chunked updates when the SQL file declares `-- chunked: true` in its header comment. The batch size is read from `LEDGER_MIGRATION_BATCH_SIZE`, and the timeout is enforced per transaction. Long-running index creation uses PostgreSQL concurrent index syntax where supported by the target version.

## CI jobs

| Job | Command | Artifact |
|---|---|---|
| `migration-plan` | `bin/ledger-migrate --plan` | `plan.json` |
| `migration-checksum` | `bin/ledger-migrate --checksum` | `checksums.json` |
| `migration-diff` | `bin/ledger-migrate --diff` | `schema-diff.txt` |
| `migration-verify` | `bin/ledger-migrate --verify` | `verify.json` |
| `migration-audit` | `bin/ledger-migrate --audit` | `audit.json` |

## Ownership

The Ledger Platform database group owns this repository. Application teams may add migration files through normal pull requests, but manifest edits, rollback registration, and baseline changes require database group review. Release branches are cut after schema manifest validation and before application deployment manifests are updated.
