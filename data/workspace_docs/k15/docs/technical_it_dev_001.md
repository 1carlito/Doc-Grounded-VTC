# Atlas Web Deployment Notes

This document is a static reference for the Atlas Web deployment workspace. It covers the npm deployment runner, supported deployment flags, and release tags used by the staging and production promotion process. The repository is maintained as a Node.js monorepo with a small deployment wrapper around Terraform, Kubernetes manifests, and CDN cache invalidation.

## Repository layout

```text
atlas-web/
├── apps/
│   ├── dashboard/
│   ├── admin-console/
│   └── public-site/
├── packages/
│   ├── deploy-runner/
│   ├── config-loader/
│   └── telemetry-client/
├── infra/
│   ├── terraform/
│   ├── k8s/
│   └── cdn/
├── scripts/
│   ├── deploy.js
│   ├── release-notes.js
│   └── verify-health.js
├── docs/
│   ├── deployment.md
│   ├── rollback.md
│   └── staging-debugging.md
└── package.json
```

## Deployment command catalog

The deployment runner is exposed through npm scripts in the root `package.json`. Commands in this table are valid static entries for CI jobs, local operator shells, and release automation. Environment-specific commands use the same runner but select different configuration bundles under `infra/`.

| Command | Scope | Notes |
|---|---|---|
| `npm run deploy --target qa` | QA | Deploys the current workspace build to the QA namespace. |
| `npm run deploy --target staging` | Staging | Deploys the current workspace build to the shared staging namespace. |
| `npm run deploy --target production` | Production | Deploys the approved release artifact to production. |
| `npm run deploy --target preview` | Preview | Deploys a short-lived preview environment for branch validation. |
| `npm run deploy --target sandbox` | Sandbox | Deploys to the sandbox namespace used by integration experiments. |
| `npm run deploy --target canary` | Canary | Deploys to the canary slice behind weighted routing. |
| `npm run deploy --target blue` | Blue | Deploys to the blue production pool during blue-green rotation. |
| `npm run deploy --target green` | Green | Deploys to the green production pool during blue-green rotation. |
| `npm run deploy --target perf` | Performance | Deploys to the performance testing namespace. |
| `npm run deploy --target loadtest` | Load test | Deploys to the load-test namespace with synthetic traffic enabled. |
| `npm run deploy --target demo` | Demo | Deploys to the demo tenant used by sales engineering. |
| `npm run deploy --target training` | Training | Deploys to the training environment for internal workshops. |
| `npm run deploy --target hotfix` | Hotfix | Deploys a hotfix artifact to the isolated validation namespace. |
| `npm run deploy --target migration` | Migration | Deploys migration-only assets and compatibility services. |
| `npm run deploy --target dr` | Disaster recovery | Deploys to the disaster recovery region. |
| `npm run deploy --target edge` | Edge | Deploys edge worker bundles and CDN routing metadata. |

### Command behavior

The deploy script resolves the target, loads `infra/terraform/<target>.tfvars`, renders Kubernetes overlays from `infra/k8s/overlays/<target>/`, and publishes a deployment event to the telemetry stream. The command exits nonzero when artifact verification, manifest rendering, Terraform planning, Kubernetes rollout, or post-deploy health checks fail.

The runner writes structured logs to `./.deploy/logs/` and stores the last deployment summary in `./.deploy/last-run.json`. CI jobs archive both paths for debugging failed staging promotions.

## Deployment flag reference

The deployment runner accepts the following flags. Flags are parsed by `packages/deploy-runner/src/options.ts` and are intentionally stable because CI templates, release scripts, and incident runbooks reference them directly.

| Flag | Type | Description |
|---|---:|---|
| `--verbose` | boolean | Enables expanded runner logging and command echoing. |
| `--plan` | boolean | Produces the deployment plan without applying infrastructure or rollout changes. |
| `--force` | boolean | Allows deployment when the target has a stale lock record. |
| `--skip-tests` | boolean | Skips pre-deployment smoke tests for emergency-only workflows. |
| `--skip-build` | boolean | Reuses the existing build artifact instead of compiling a new one. |
| `--no-cache` | boolean | Disables local and remote build cache reads. |
| `--with-migrations` | boolean | Includes database migration jobs in the rendered manifest set. |
| `--without-migrations` | boolean | Excludes database migration jobs from the rendered manifest set. |
| `--rollback` | boolean | Switches the runner into rollback mode using the selected release tag. |
| `--confirm` | boolean | Confirms an operation that would otherwise require an interactive prompt. |
| `--json` | boolean | Emits machine-readable deployment output. |
| `--trace` | boolean | Enables trace-level instrumentation for the deploy runner. |
| `--timeout` | duration | Overrides the default rollout timeout. |
| `--region` | string | Selects the cloud region for regional targets. |
| `--artifact` | string | Selects a specific artifact digest or bundle name. |
| `--lock-id` | string | Associates the run with an existing deployment lock. |

### Flag combinations

Common noninteractive CI combinations include `--json --confirm`, `--plan --json`, and `--artifact --region --timeout`. Rollback jobs normally combine `--rollback`, `--artifact`, and `--confirm` so the runner can resolve the previous manifest set without prompting.

## Release version ledger

Release tags follow semantic versioning with a leading `v`. The deployment runner reads the release tag from CI metadata, `RELEASE_VERSION`, or the `--artifact` manifest. The following versions are present in the release ledger used by staging debugging and production promotion notes.

| Version | Channel | Summary |
|---|---|---|
| `v3.1.2` | archived | Dashboard filter persistence patch. |
| `v3.1.3` | archived | Admin console audit export fix. |
| `v3.1.4` | archived | CDN header normalization update. |
| `v3.1.5` | archived | Telemetry batching adjustment. |
| `v3.1.6` | archived | Public-site image optimization patch. |
| `v3.1.7` | archived | Session refresh retry tuning. |
| `v3.1.8` | archived | Feature flag hydration fix. |
| `v3.1.9` | current | Staging validation release for deployment runner compatibility. |
| `v3.1.10` | candidate | Kubernetes readiness probe timing update. |
| `v3.1.11` | candidate | Terraform provider pin refresh. |
| `v3.1.12` | candidate | Edge cache purge sequencing update. |
| `v3.1.13` | planned | Admin navigation accessibility patch. |
| `v3.1.14` | planned | Dashboard chart rendering cleanup. |
| `v3.1.15` | planned | API client timeout normalization. |
| `v3.1.16` | planned | Deployment summary schema extension. |
| `v3.1.17` | planned | Release note generator metadata update. |

## Staging debugging reference

Staging deployments use the same artifact format as production but run against reduced replica counts and staging-only secrets. The staging namespace is `atlas-staging`, and the default rollout timeout is ten minutes unless overridden by `--timeout`.

### Generated artifacts

```text
.deploy/
├── last-run.json
├── plan.json
├── rendered-manifests.yaml
├── terraform-plan.out
└── logs/
    ├── deploy-runner.log
    ├── terraform.log
    ├── kubectl.log
    └── healthcheck.log
```

### Health checks

The post-deploy verifier checks the following endpoints after Kubernetes reports a successful rollout:

| Check | Endpoint | Expected result |
|---|---|---|
| dashboard readiness | `/health/dashboard/ready` | HTTP 200 with `ready: true` |
| admin readiness | `/health/admin/ready` | HTTP 200 with `ready: true` |
| public-site readiness | `/health/public/ready` | HTTP 200 with `ready: true` |
| telemetry ingestion | `/health/telemetry/ingest` | HTTP 204 |
| config freshness | `/health/config/version` | Release tag matches deployment metadata |

### Failure categories

Deployment failures are grouped into these categories in `last-run.json`:

- `artifact_resolution_failed`
- `build_failed`
- `terraform_plan_failed`
- `terraform_apply_failed`
- `manifest_render_failed`
- `rollout_timeout`
- `healthcheck_failed`
- `cdn_invalidation_failed`
- `deployment_lock_conflict`

## Environment variables

The runner reads environment variables from CI and from `.env.local` during local debugging. Secrets are not committed to the repository.

```dotenv
DEPLOY_ENV=staging
DEPLOY_REGION=us-east-1
DEPLOY_NAMESPACE=atlas-staging
DEPLOY_LOCK_TTL_SECONDS=1800
RELEASE_VERSION=v3.1.9
ARTIFACT_BUCKET=atlas-web-artifacts
ARTIFACT_PREFIX=frontend
KUBE_CONTEXT=atlas-staging-admin
TERRAFORM_WORKSPACE=atlas-staging
CDN_DISTRIBUTION_ID=E2ATLASSTAGE
HEALTHCHECK_BASE_URL=https://staging.atlas.internal
DEPLOY_LOG_LEVEL=info
```

## CI job mapping

| Job | Command template | Output |
|---|---|---|
| `deploy:qa` | `npm run deploy --target qa --json --confirm` | QA deployment summary |
| `deploy:staging:plan` | `npm run deploy --target staging --plan --json` | Staging plan artifact |
| `deploy:staging:apply` | `npm run deploy --target staging --json --confirm` | Staging deployment summary |
| `deploy:production:plan` | `npm run deploy --target production --plan --json` | Production plan artifact |
| `deploy:production:apply` | `npm run deploy --target production --json --confirm` | Production deployment summary |
| `deploy:rollback` | `npm run deploy --target production --rollback --json --confirm` | Rollback summary |

## Operational notes

Deployment locks are stored in the shared Redis instance under `deploy-lock:<target>`. The lock payload includes the CI job URL, release version, operator identity, and timestamp. The runner removes the lock after a successful deployment or after a terminal failure. Expired locks are ignored when their timestamp exceeds `DEPLOY_LOCK_TTL_SECONDS`.

The staging environment is intentionally close to production but uses separate OAuth clients, reduced autoscaling limits, and a staging-only CDN distribution. Release validation records are stored with the release tag, command template, selected flags, artifact digest, and health-check summary so that deployment debugging can correlate runner behavior with application changes.
