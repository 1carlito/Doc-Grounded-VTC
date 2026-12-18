# Atlas Deploy Console — Deployment Debugging Reference

This repository contains the deployment wrapper and environment templates for the Atlas web console. The deployment scripts are used by release engineering, SRE, and service owners to promote builds through preview, staging, canary, and production environments. This document is a static reference for the deployment surface that exists in the workspace.

## Repository layout

```text
atlas-deploy-console/
├── package.json
├── scripts/
│   ├── deploy.mjs
│   ├── plan.mjs
│   ├── verify-release.mjs
│   ├── rollback.mjs
│   └── render-env.mjs
├── config/
│   ├── deploy.staging.json
│   ├── deploy.production.json
│   ├── deploy.canary.json
│   └── approvals.schema.json
├── releases/
│   ├── manifest.json
│   └── notes/
├── env/
│   ├── staging.env.example
│   ├── production.env.example
│   └── canary.env.example
└── docs/
    ├── deployment-debugging.md
    └── incident-handoff.md
```

## Deployment command catalog

The `npm run deploy` wrapper forwards arguments after the separator to `scripts/deploy.mjs`. The following command forms are recorded in the release runbook and CI job templates. Change tickets use the `CHG-####` format and are validated against the internal change calendar before the deployment lock is acquired.

```bash
npm run deploy -- --target preview --change-ticket CHG-8401
npm run deploy -- --target staging --change-ticket CHG-8412
npm run deploy -- --target canary --change-ticket CHG-8420
npm run deploy -- --target production --change-ticket CHG-8427
npm run deploy -- --target staging --change-ticket CHG-8431
npm run deploy -- --target preview --change-ticket CHG-8438
npm run deploy -- --target staging --change-ticket CHG-8443
npm run deploy -- --target canary --change-ticket CHG-8449
npm run deploy -- --target production --change-ticket CHG-8455
npm run deploy -- --target staging --change-ticket CHG-8462
npm run deploy -- --target preview --change-ticket CHG-8468
npm run deploy -- --target canary --change-ticket CHG-8474
npm run deploy -- --target staging --change-ticket CHG-8480
npm run deploy -- --target production --change-ticket CHG-8486
npm run deploy -- --target staging --change-ticket CHG-8491
npm run deploy -- --target preview --change-ticket CHG-8497
```

### Command behavior

The deploy wrapper performs these phases in order: manifest resolution, artifact checksum validation, environment rendering, approval lookup, Kubernetes rollout, smoke verification, and release ledger update. The wrapper writes structured logs to `logs/deploy/<target>/<change-ticket>.jsonl` and stores the rendered manifest under `artifacts/rendered/<target>/`.

A failed deployment may leave a rollout in a partially updated state if the Kubernetes API accepts the deployment object but the smoke verification fails. In that case, the release ledger records `rollout_applied=true` and `smoke_passed=false`. The rollback script reads the same ledger entry and uses the previous stable manifest from `releases/manifest.json`.

## Planner and diagnostic flags

The deployment runner accepts a small set of diagnostic flags. These flags are intended for CI templates, release engineering shells, and incident debugging sessions. They are parsed by `scripts/deploy.mjs` before the target-specific configuration is loaded.

```text
--audit-log
--build-metadata
--canary-window
--checksum-only
--config-dump
--diff-manifest
--dry-run
--emit-ledger
--force-unlock
--health-timeout
--no-cache
--plan-only
--render-only
--skip-smoke
--trace-rollout
--verbose
```

Flag notes:

| Flag | Effect |
| --- | --- |
| `--audit-log` | Emits the approval and change-ticket lookup payloads to the local debug log. |
| `--build-metadata` | Prints the resolved artifact digest, build URL, and source commit. |
| `--canary-window` | Uses the canary timing profile from `config/deploy.canary.json`. |
| `--checksum-only` | Stops after artifact checksum validation. |
| `--config-dump` | Writes the merged deployment configuration to stdout. |
| `--diff-manifest` | Compares the rendered manifest with the active cluster manifest. |
| `--dry-run` | Executes validation without applying Kubernetes resources. |
| `--emit-ledger` | Writes a ledger entry without promoting the release pointer. |
| `--force-unlock` | Clears a stale deployment lock after ownership validation. |
| `--health-timeout` | Overrides the default smoke verification timeout. |
| `--no-cache` | Bypasses cached artifact metadata. |
| `--plan-only` | Produces the deployment plan and exits before artifact mutation or rollout. |
| `--render-only` | Renders environment files and Kubernetes manifests only. |
| `--skip-smoke` | Skips post-rollout smoke verification. |
| `--trace-rollout` | Enables detailed Kubernetes rollout event logging. |
| `--verbose` | Enables expanded console output for local debugging. |

## Release versions tracked in the manifest

The release manifest stores semver-style tags with a leading `v`. Each entry maps to an artifact digest, source commit, migration bundle, and rollout status. The following versions are present in the current manifest snapshot used by the deployment wrapper.

```text
v2.3.09
v2.3.10
v2.3.11
v2.3.12
v2.3.13
v2.3.14
v2.3.15
v2.3.16
v2.3.17
v2.3.18
v2.3.19
v2.3.20
v2.3.21
v2.3.22
v2.3.23
v2.3.24
```

| Version | Channel | Ledger state |
| --- | --- | --- |
| `v2.3.09` | archive | superseded |
| `v2.3.10` | archive | superseded |
| `v2.3.11` | archive | superseded |
| `v2.3.12` | archive | superseded |
| `v2.3.13` | archive | superseded |
| `v2.3.14` | archive | superseded |
| `v2.3.15` | staging | verified |
| `v2.3.16` | staging | verified |
| `v2.3.17` | staging | pending promotion |
| `v2.3.18` | canary | planned |
| `v2.3.19` | canary | planned |
| `v2.3.20` | production | blocked |
| `v2.3.21` | production | blocked |
| `v2.3.22` | preview | indexed |
| `v2.3.23` | preview | indexed |
| `v2.3.24` | preview | indexed |

## Environment template keys

The deployment scripts render environment files from `env/*.env.example` and secret references from the platform vault. The keys below are defined in the staging template and mirrored in production with different values. Values shown here are placeholders or non-secret defaults.

```dotenv
APP_ENV=staging
ARTIFACT_BUCKET=atlas-artifacts-staging
CHANGE_WINDOW=standard
CLUSTER_CONTEXT=atlas-staging-us-east-1
DEPLOY_LOCK_TTL_SECONDS=900
HEALTHCHECK_PATH=/internal/healthz
KUBE_NAMESPACE=atlas-console
LEDGER_TABLE=atlas_release_ledger
MIGRATION_MODE=online
NOTIFY_CHANNEL=#atlas-release
RELEASE_APPROVER=release-manager@example.invalid
RELEASE_CHANNEL=staging
ROLLBACK_ON_FAILURE=true
SMOKE_TEST_SUITE=console-smoke
VAULT_SECRET_PATH=kv/atlas/staging/console
VERIFY_TLS=true
```

Environment key reference:

| Key | Purpose |
| --- | --- |
| `APP_ENV` | Logical runtime environment used by the application bootstrap. |
| `ARTIFACT_BUCKET` | Object storage bucket containing deployable bundles. |
| `CHANGE_WINDOW` | Change-calendar window class used by the approval lookup. |
| `CLUSTER_CONTEXT` | Kubernetes context selected by the deployment wrapper. |
| `DEPLOY_LOCK_TTL_SECONDS` | Maximum age of a deployment lock before stale-lock handling applies. |
| `HEALTHCHECK_PATH` | HTTP path used by smoke verification. |
| `KUBE_NAMESPACE` | Namespace containing the console deployment and services. |
| `LEDGER_TABLE` | Release ledger table updated after deployment phases. |
| `MIGRATION_MODE` | Database migration execution mode for the release. |
| `NOTIFY_CHANNEL` | Notification destination for release status events. |
| `RELEASE_APPROVER` | Identity recorded for approval validation and ledger attribution. |
| `RELEASE_CHANNEL` | Release channel associated with the rendered manifest. |
| `ROLLBACK_ON_FAILURE` | Boolean controlling automatic rollback after failed smoke checks. |
| `SMOKE_TEST_SUITE` | Smoke test suite name invoked after rollout. |
| `VAULT_SECRET_PATH` | Vault path used to resolve runtime secrets. |
| `VERIFY_TLS` | Boolean controlling TLS verification for internal smoke requests. |

## Debugging notes

Deployment debugging usually starts with the generated plan, the rendered manifest, and the release ledger entry. The plan includes the target cluster, namespace, artifact digest, release version, migration bundle, and smoke suite. The rendered manifest is deterministic for a given release version and environment template. Differences between the plan and the active cluster manifest generally indicate a manual hotfix, a stale deployment lock, or a failed rollback.

The deployment wrapper exits with code `20` for approval failures, `30` for artifact validation failures, `40` for manifest rendering failures, `50` for Kubernetes rollout failures, and `60` for smoke verification failures. Exit code `70` is reserved for ledger write failures after a rollout has already completed.

Logs are retained locally for seven days and in centralized storage for ninety days. The local log path is derived from the target and change ticket, while centralized logs are indexed by release version, source commit, and deployment phase. The release ledger is the source of truth for promotion state; console output is considered diagnostic only.
