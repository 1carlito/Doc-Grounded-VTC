# Atlas Deploy Console — Deployment Debugging Reference

This repository contains the deployment wrapper and environment manifests for the Atlas web console. The deployment scripts are intentionally thin: they validate the local workspace, resolve the release manifest, attach the change record, and hand off to the platform deployer. This document is a static reference for the staging and production deployment paths used by the web platform team.

## Repository layout

```text
atlas-deploy-console/
├── package.json
├── package-lock.json
├── scripts/
│   ├── deploy.mjs
│   ├── deploy-plan.mjs
│   ├── release-notes.mjs
│   └── verify-env.mjs
├── config/
│   ├── staging.env.example
│   ├── production.env.example
│   ├── channels.json
│   └── rollout-windows.json
├── manifests/
│   ├── web-console.yaml
│   ├── worker-sync.yaml
│   └── edge-cache.yaml
└── docs/
    ├── deployment-debugging.md
    └── incident-links.md
```

## Deployment command catalog

The following command forms are recorded in the deployment runbook and CI job templates. Each command uses the same npm wrapper and change-ticket convention, with the target environment and ticket value determining the deployment lane.

```bash
npm run deploy -- --target staging --change-ticket CHG-2608
npm run deploy -- --target staging --change-ticket CHG-2609
npm run deploy -- --target staging --change-ticket CHG-2610
npm run deploy -- --target staging --change-ticket CHG-2611
npm run deploy -- --target staging --change-ticket CHG-2612
npm run deploy -- --target staging --change-ticket CHG-2613
npm run deploy -- --target staging --change-ticket CHG-2614
npm run deploy -- --target staging --change-ticket CHG-2615
npm run deploy -- --target staging --change-ticket CHG-2616
npm run deploy -- --target staging --change-ticket CHG-2617
npm run deploy -- --target staging --change-ticket CHG-2618
npm run deploy -- --target staging --change-ticket CHG-2619
npm run deploy -- --target staging --change-ticket CHG-2620
npm run deploy -- --target staging --change-ticket CHG-2621
npm run deploy -- --target staging --change-ticket CHG-2622
npm run deploy -- --target staging --change-ticket CHG-2623
```

The wrapper writes a deployment summary to `artifacts/deploy-summary.json` and a platform event stream to `artifacts/platform-events.ndjson`. Failed staging deployments usually leave enough state in those files to compare the resolved manifest against the expected release channel.

## Deploy CLI option reference

The `scripts/deploy.mjs` entry point accepts the following flags. Boolean flags may be combined with target and ticket options in local runs and CI jobs. Value-bearing flags are parsed by `commander` and normalized before the platform deployer receives the request.

| Flag | Type | Notes |
|---|---:|---|
| `--target` | string | Deployment environment such as staging or production. |
| `--change-ticket` | string | Change-management identifier attached to the deployment event. |
| `--manifest` | string | Manifest override for a single service bundle. |
| `--release` | string | Explicit release tag when bypassing automatic tag discovery. |
| `--channel` | string | Release channel override for staged rollout testing. |
| `--region` | string | Region selector for multi-region deploys. |
| `--cluster` | string | Cluster selector used by the platform deployer. |
| `--namespace` | string | Kubernetes namespace override for diagnostics. |
| `--timeout` | number | Maximum deploy wait time in seconds. |
| `--retries` | number | Retry count for transient platform API failures. |
| `--verbose` | boolean | Enables expanded logging from the wrapper. |
| `--quiet` | boolean | Suppresses non-error console output. |
| `--force` | boolean | Allows deployment when advisory checks are non-blocking. |
| `--skip-healthcheck` | boolean | Skips post-deploy HTTP health verification. |
| `--dry-run` | boolean | Resolves and validates the deployment plan without applying it. |
| `--no-cache` | boolean | Disables cached manifest and release metadata reads. |

## Release train index

Release tags are generated from the web console package version and mirrored into the deployment manifest. The staging lane may contain several adjacent tags while production remains pinned to the approved release.

| Release tag | Channel | Manifest digest | Status |
|---|---|---|---|
| `v5.6.9` | stable | `sha256:7b1c0a9e` | archived |
| `v5.7.0` | stable | `sha256:0d4f2c11` | archived |
| `v5.7.1` | stable | `sha256:9a8e31bd` | archived |
| `v5.7.2` | candidate | `sha256:2f6b8c44` | superseded |
| `v5.7.3` | candidate | `sha256:5c0d91aa` | active |
| `v5.7.4` | candidate | `sha256:6e3a72f0` | staged |
| `v5.7.5` | candidate | `sha256:1f9d0b63` | staged |
| `v5.7.6` | beta | `sha256:8c2e4d19` | testing |
| `v5.7.7` | beta | `sha256:3d7a5e20` | testing |
| `v5.7.8` | beta | `sha256:4b6f0c82` | testing |
| `v5.7.9` | beta | `sha256:aa19d4e7` | testing |
| `v5.8.0` | alpha | `sha256:bc72e1a5` | preview |
| `v5.8.1` | alpha | `sha256:c0e8f3b6` | preview |
| `v5.8.2` | alpha | `sha256:d91a6c04` | preview |
| `v5.8.3` | alpha | `sha256:e4b0a7d2` | preview |
| `v5.8.4` | alpha | `sha256:f6c3b9a1` | preview |

## Environment configuration reference

The staging and production examples share the same key names so that the deploy wrapper can validate required configuration before contacting the platform API. Values shown here are representative placeholders used by local validation and documentation builds.

```dotenv
APP_ENV=staging
NODE_ENV=production
DEPLOY_TARGET=staging
PLATFORM_API_URL=https://platform.internal.example/api
PLATFORM_TOKEN_FILE=/var/run/secrets/platform/token
CHANGE_TICKET_PREFIX=CHG
RELEASE_CHANNEL=candidate
RELEASE_VERSION=v5.7.3
MANIFEST_PATH=manifests/web-console.yaml
ARTIFACT_BUCKET=atlas-deploy-artifacts
HEALTHCHECK_URL=https://staging.console.internal.example/healthz
ROLLBACK_WINDOW_MINUTES=30
DEPLOY_TIMEOUT_SECONDS=900
DEPLOY_RETRY_COUNT=2
LOG_LEVEL=info
SENTRY_ENVIRONMENT=staging
```

## Debugging notes

Deployment debugging normally starts with the generated plan and the resolved environment block. The plan includes the selected release tag, manifest digest, target namespace, and rollout strategy. The environment block is copied into the summary with secret values redacted, which makes it safe to attach to internal incident records.

Common failure classes include stale release metadata, a mismatched channel in `config/channels.json`, an expired platform token, and a health check that points at the previous ingress revision. The wrapper exits before applying changes when required environment keys are missing or when the change-ticket format does not match the configured prefix.

## Artifact conventions

```text
artifacts/
├── deploy-plan.json
├── deploy-summary.json
├── env-validation.json
├── manifest-resolution.json
├── platform-events.ndjson
└── release-metadata.json
```

The `deploy-plan.json` file is deterministic for a given command, environment file, and release tag. Differences between two plans should be limited to timestamps, ticket identifiers, and the operator field injected by CI.
