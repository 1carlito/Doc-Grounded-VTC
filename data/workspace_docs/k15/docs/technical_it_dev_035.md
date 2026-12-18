# Claims Ledger Migration Kit

This repository contains schema migration assets, Alembic wrappers, and operational defaults for the Claims Ledger service. The migration layer is used by local development, CI validation, and controlled production deploys. The service stores claim intake state, adjudication metadata, payment references, and audit events for downstream reporting.

## Repository layout

```text
claims-ledger/
  alembic.ini
  pyproject.toml
  README.md
  scripts/
    migrate.sh
    seed_local.py
    verify_schema.py
  migrations/
    2026_04_add_claim_notes.yaml
    2026_04_add_claim_flags.yaml
    2026_04_add_claim_events.yaml
    2026_04_add_claim_sources.yaml
    2026_05_add_claim_status.yaml
    2026_05_add_claim_priority.yaml
    2026_05_add_claim_owner.yaml
    2026_05_add_claim_review.yaml
    2026_05_add_claim_queue.yaml
    2026_06_add_claim_resolution.yaml
    2026_06_add_claim_escalation.yaml
    2026_06_add_claim_attachment.yaml
    2026_06_add_claim_comment.yaml
    2026_07_add_claim_reopen.yaml
    2026_07_add_claim_archive.yaml
    2026_07_add_claim_export.yaml
  migrations_archive/
    2025_12_add_claim_snapshot.yaml
    2026_01_add_claim_import.yaml
  app/
    ledger/
      models.py
      repository.py
      status_codes.py
```

The YAML migration files are converted into Alembic revision scripts during packaging. File names are intentionally date-prefixed because the release train may contain multiple schema changes before a single application tag is cut.

## Migration file catalog

| File path | Area | Notes |
|---|---|---|
| `migrations/2026_04_add_claim_notes.yaml` | claim annotations | Adds normalized note rows and author metadata. |
| `migrations/2026_04_add_claim_flags.yaml` | claim annotations | Adds boolean flags used by triage queues. |
| `migrations/2026_04_add_claim_events.yaml` | audit stream | Adds event type and event payload columns. |
| `migrations/2026_04_add_claim_sources.yaml` | intake | Adds source system lookup table. |
| `migrations/2026_05_add_claim_priority.yaml` | routing | Adds priority enum and default index. |
| `migrations/2026_05_add_claim_owner.yaml` | routing | Adds owner assignment foreign key. |
| `migrations/2026_05_add_claim_status.yaml` | lifecycle | Adds status enum, transition timestamp, and partial index. |
| `migrations/2026_05_add_claim_review.yaml` | review | Adds review outcome and reviewer columns. |
| `migrations/2026_05_add_claim_queue.yaml` | routing | Adds queue partition key for work distribution. |
| `migrations/2026_06_add_claim_resolution.yaml` | lifecycle | Adds resolution reason lookup. |
| `migrations/2026_06_add_claim_escalation.yaml` | lifecycle | Adds escalation marker and SLA timestamp. |
| `migrations/2026_06_add_claim_attachment.yaml` | documents | Adds attachment manifest table. |
| `migrations/2026_06_add_claim_comment.yaml` | annotations | Adds threaded comment support. |
| `migrations/2026_07_add_claim_reopen.yaml` | lifecycle | Adds reopen counter and reopen reason. |
| `migrations/2026_07_add_claim_archive.yaml` | retention | Adds archive marker and retention date. |
| `migrations/2026_07_add_claim_export.yaml` | reporting | Adds export batch reference. |

## Environment configuration

The migration runner reads database and batching settings from the process environment. Local defaults are documented in `.env.example`; production values are injected by the deployment platform.

```dotenv
DB_HOST=localhost
DB_PORT=5432
DB_NAME=claims_ledger
DB_USER=claims_migrator
DB_PASSWORD=claims_migrator_dev
DB_SSLMODE=prefer
DB_POOL_SIZE=8
DB_POOL_TIMEOUT=30
DB_CONNECT_RETRIES=5
DB_MIGRATION_LOCK_TIMEOUT=120
DB_STATEMENT_TIMEOUT=900
DB_BACKFILL_BATCH=2500
DB_BACKFILL_SLEEP_MS=50
DB_BACKFILL_MAX_RETRIES=4
DB_SCHEMA_SEARCH_PATH=public,claims
DB_AUDIT_SCHEMA=claims_audit
```

`DB_BACKFILL_BATCH` controls the number of claim rows processed per transaction for data migrations that populate derived columns. The value is intentionally separate from `DB_POOL_SIZE` because backfill throughput is constrained by row locks and index maintenance rather than connection count.

## Alembic command reference

The project uses Alembic directly for revision state and wraps it only for environment loading. The following commands are recognized in runbooks and CI jobs.

```bash
alembic current
alembic history
alembic heads
alembic branches
alembic show head
alembic check
alembic revision --autogenerate -m add_claim_field
alembic revision -m add_claim_index
alembic upgrade head
alembic upgrade +1
alembic upgrade v1.16.36
alembic downgrade -1
alembic downgrade base
alembic stamp head
alembic stamp base
alembic merge heads -m merge_claim_heads
alembic edit head
```

CI uses `alembic check` to detect model drift and `alembic heads` to prevent accidental branch creation. Release jobs normally execute `alembic upgrade head` after the application image has been staged but before traffic is shifted to the new task set.

## Runner flags

`scripts/migrate.sh` accepts a small set of flags before passing control to Alembic. Flags are parsed by the shell wrapper so that the same interface can be used in local containers and deployment jobs.

```text
--plan
--apply
--dry-run
--check
--status
--verbose
--quiet
--force
--lock
--unlock
--tenant
--schema
--revision
--from
--to
--down
```

| Flag | Meaning |
|---|---|
| `--plan` | Render the migration plan without opening a write transaction. |
| `--apply` | Execute the selected migration plan. |
| `--dry-run` | Validate configuration and SQL generation without committing changes. |
| `--check` | Run drift and head checks only. |
| `--status` | Print current revision and configured database target. |
| `--verbose` | Enable SQL echo and timing output. |
| `--quiet` | Suppress non-error progress output. |
| `--force` | Allow execution when advisory lock metadata is stale. |
| `--lock` | Acquire the migration advisory lock and exit after confirmation. |
| `--unlock` | Release a stale migration advisory lock. |
| `--tenant` | Limit tenant-scoped data migrations to a tenant key. |
| `--schema` | Override the schema search path for the session. |
| `--revision` | Select a specific revision or tag. |
| `--from` | Set the lower bound for generated SQL. |
| `--to` | Set the upper bound for generated SQL. |
| `--down` | Select rollback direction for reversible migrations. |

## Schema version ledger

Application releases and schema tags are tracked together because the service can run one application minor version ahead of the database during blue-green deployment. The schema tag is stored in the `claims_schema_version` table after successful migration.

| Schema tag | Application tag | Summary |
|---|---|---|
| `v1.16.28` | `claims-ledger-1.16.28` | Adds claim note indexes. |
| `v1.16.29` | `claims-ledger-1.16.29` | Adds flag lookup constraints. |
| `v1.16.30` | `claims-ledger-1.16.30` | Adds event payload compression marker. |
| `v1.16.31` | `claims-ledger-1.16.31` | Adds source system uniqueness rule. |
| `v1.16.32` | `claims-ledger-1.16.32` | Adds priority routing index. |
| `v1.16.33` | `claims-ledger-1.16.33` | Adds owner assignment history. |
| `v1.16.34` | `claims-ledger-1.16.34` | Adds review outcome table. |
| `v1.16.35` | `claims-ledger-1.16.35` | Adds queue partition metadata. |
| `v1.16.36` | `claims-ledger-1.16.36` | Adds claim status lifecycle fields. |
| `v1.16.37` | `claims-ledger-1.16.37` | Adds resolution reason lookup. |
| `v1.16.38` | `claims-ledger-1.16.38` | Adds escalation SLA timestamp. |
| `v1.16.39` | `claims-ledger-1.16.39` | Adds attachment manifest table. |
| `v1.16.40` | `claims-ledger-1.16.40` | Adds threaded comment support. |
| `v1.16.41` | `claims-ledger-1.16.41` | Adds reopen counter. |
| `v1.16.42` | `claims-ledger-1.16.42` | Adds archive retention marker. |
| `v1.16.43` | `claims-ledger-1.16.43` | Adds export batch reference. |

## Operational notes

All migrations run inside a single advisory lock keyed by service name and database name. DDL migrations use transactional DDL where supported. Data backfills are chunked and checkpointed in `claims_migration_checkpoint`, with one row per migration identifier and tenant key.

Rollback support is limited to migrations that do not discard source data. Reversible migrations include explicit downgrade SQL in the generated Alembic script. Irreversible migrations must include a documented restore path using snapshot tables or point-in-time recovery.

The migration runner writes structured logs with the fields `migration_id`, `schema_tag`, `direction`, `batch_size`, `rows_changed`, and `elapsed_ms`. These fields are consumed by the deployment dashboard and retained for release audit review.
