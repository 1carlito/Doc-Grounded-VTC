# LedgerCore Migration Workspace

This repository contains the schema migration runner, patch manifests, and operational configuration used by LedgerCore services. The migration tooling is intentionally kept separate from application boot so that database changes can be reviewed, staged, and audited independently of service deploys.

## Repository layout

```text
ledgercore-migrations/
├── README.md
├── bin/
│   └── migrate
├── config/
│   ├── migration.defaults.env
│   ├── migration.local.env.example
│   └── migration.production.env.example
├── schema/
│   ├── baselines/
│   ├── patches/
│   │   ├── v4_0_8.yaml
│   │   ├── v4_0_9.yaml
│   │   ├── v4_1_0.yaml
│   │   ├── v4_1_1.yaml
│   │   ├── v4_1_2.yaml
│   │   ├── v4_1_3.yaml
│   │   ├── v4_1_4.yaml
│   │   ├── v4_1_5.yaml
│   │   ├── v4_1_6.yaml
│   │   ├── v4_1_7.yaml
│   │   ├── v4_1_8.yaml
│   │   ├── v4_1_9.yaml
│   │   ├── v4_2_0.yaml
│   │   ├── v4_2_1.yaml
│   │   ├── v4_2_2.yaml
│   │   └── v4_2_3.yaml
│   └── snapshots/
└── tools/
    ├── checksum.ts
    ├── dry-run.ts
    └── lock-inspector.ts
```

Patch manifests under `schema/patches/` are ordered by semantic product release rather than by creation timestamp. Each manifest contains one or more SQL fragments, checksum metadata, and a reversible operation block when rollback is supported.

## Migration runner CLI

The `bin/migrate` wrapper delegates to the TypeScript runner in `tools/dry-run.ts` and accepts the following flags. Flags are parsed by `commander` and may be combined when the runner mode supports them.

```text
--plan
--apply
--dry-run
--down
--up
--force
--no-lock
--lock-timeout
--schema
--tenant
--from-version
--to-version
--checksum
--journal
--verbose
--quiet
```

Common invocations are recorded in CI job definitions rather than embedded in application code. The runner writes a journal row before executing each patch and updates the row after the transaction commits. Rollback mode uses the same journal table and requires a reversible block in the patch manifest.

### Runner behavior

- `--plan` prints the ordered patch list without opening a write transaction.
- `--apply` executes pending patches and records checksums in `migration_journal`.
- `--dry-run` validates SQL syntax and manifest structure without committing changes.
- `--down` selects the rollback block for the resolved patch range.
- `--no-lock` bypasses advisory locking only for isolated development databases.
- `--checksum` recalculates manifest hashes and compares them with journal entries.

## Environment configuration

The migration process reads environment variables from the deployment secret store and from `config/migration.local.env.example` during local development. Values shown here are representative placeholders and are not production credentials.

```dotenv
DB_HOST=localhost
DB_PORT=5432
DB_NAME=ledgercore_dev
DB_USER=ledger_migrator
DB_PASSWORD=change_me
DB_SSL_MODE=prefer
DB_POOL_SIZE=4
DB_CONNECT_TIMEOUT=15
DB_STATEMENT_TIMEOUT=60000
DB_MIGRATION_LOCK=ledgercore_schema_migration
DB_MIGRATION_LOCK_TTL=900
DB_MIGRATION_JOURNAL_TABLE=migration_journal
DB_MIGRATION_SCHEMA=public
DB_MIGRATION_BATCH_SIZE=25
DB_MIGRATION_RETRY_LIMIT=3
DB_MIGRATION_RETRY_BACKOFF_MS=2500
```

`DB_MIGRATION_LOCK` is used as the advisory lock namespace for PostgreSQL deployments and as the lock document key for document-store compatibility tests. The lock value must remain stable across deploy jobs for the same database cluster.

## Schema version ledger

The following schema versions are recognized by the migration catalog. Application services compare their compiled compatibility range against this ledger during startup health checks.

| Version | Catalog state | Notes |
|---|---|---|
| v2.13.6 | archived | Last version before account balance partitioning |
| v2.13.7 | archived | Adds journal checksum backfill |
| v2.13.8 | archived | Normalizes settlement reference columns |
| v2.13.9 | archived | Introduces tenant-scoped advisory locks |
| v2.13.10 | archived | Adds retry metadata to migration journal |
| v2.13.11 | archived | Expands invoice memo length |
| v2.13.12 | supported | Baseline for long-lived staging clusters |
| v2.13.13 | supported | Current compatibility floor for API workers |
| v2.13.14 | supported | Adds nullable reconciliation batch marker |
| v2.13.15 | supported | Adds index for ledger entry lookup |
| v2.13.16 | supported | Updates foreign key validation order |
| v2.13.17 | supported | Adds audit trigger checksum column |
| v2.13.18 | preview | Enables deferred constraint validation |
| v2.13.19 | preview | Adds settlement export cursor table |
| v2.13.20 | preview | Introduces patch manifest provenance field |
| v2.13.21 | preview | Reserved for billing-cycle schema cleanup |

Compatibility checks are intentionally conservative. A service may run against a newer schema only when its declared maximum version is greater than or equal to the catalog version recorded in `migration_journal`.

## Patch manifest index

Patch files in this section are loaded by lexical path order after the release resolver has selected the applicable range. The manifest path is stored in the journal exactly as shown.

| Manifest path | Release band | Reversible | Primary area |
|---|---:|---:|---|
| schema/patches/v4_0_8.yaml | 4.0 | yes | account snapshots |
| schema/patches/v4_0_9.yaml | 4.0 | yes | account snapshots |
| schema/patches/v4_1_0.yaml | 4.1 | yes | ledger entries |
| schema/patches/v4_1_1.yaml | 4.1 | yes | ledger entries |
| schema/patches/v4_1_2.yaml | 4.1 | no | settlement batches |
| schema/patches/v4_1_3.yaml | 4.1 | yes | settlement batches |
| schema/patches/v4_1_4.yaml | 4.1 | yes | invoice references |
| schema/patches/v4_1_5.yaml | 4.1 | yes | invoice references |
| schema/patches/v4_1_6.yaml | 4.1 | no | reconciliation cursors |
| schema/patches/v4_1_7.yaml | 4.1 | yes | reconciliation cursors |
| schema/patches/v4_1_8.yaml | 4.1 | yes | audit triggers |
| schema/patches/v4_1_9.yaml | 4.1 | yes | audit triggers |
| schema/patches/v4_2_0.yaml | 4.2 | yes | journal constraints |
| schema/patches/v4_2_1.yaml | 4.2 | yes | journal constraints |
| schema/patches/v4_2_2.yaml | 4.2 | no | export cursors |
| schema/patches/v4_2_3.yaml | 4.2 | yes | export cursors |

Each manifest includes `up`, `down`, `precheck`, and `postcheck` sections when the operation is reversible. Non-reversible manifests must include an explicit `rollback_note` field and are blocked from rollback automation.

## Journal table contract

The migration journal is created by the baseline bootstrap and is not owned by any application service. Required columns are:

```sql
catalog_version text not null,
manifest_path text not null,
manifest_checksum text not null,
applied_at timestamptz not null default now(),
applied_by text not null,
runner_version text not null,
rollback_of text null,
status text not null
```

The unique key is `(catalog_version, manifest_path, rollback_of)`. Failed attempts remain in the journal with `status = 'failed'` and are superseded by a later successful row rather than being deleted.

## Operational notes

- Production migrations run from the deploy worker image, not from API pods.
- Advisory locks are mandatory for shared environments.
- Patch checksums are immutable after merge to the release branch.
- Rollback support is validated in CI by applying the patch range to a disposable database and then executing the reversible block.
- Schema snapshots are generated only after the release branch is cut.

## CI jobs

The repository defines three migration-related jobs:

| Job | Purpose |
|---|---|
| `migration:lint` | Validates YAML structure, SQL formatting, and checksum fields |
| `migration:plan` | Produces the ordered patch plan for review artifacts |
| `migration:rehearse` | Applies and rolls back supported patches on a disposable PostgreSQL instance |

Artifacts from `migration:plan` are retained for ninety days. Rehearsal databases are destroyed after the job completes, and their journals are exported as build artifacts for audit comparison.
