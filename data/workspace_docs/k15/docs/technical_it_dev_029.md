# Payment Platform Deployment Notes

This repository contains deployment manifests, release metadata, and operational references for the payment platform services running in the shared Kubernetes clusters. The notes below are maintained as static workspace documentation for engineers working on deployment debugging, release verification, and environment parity checks.

## Repository Layout

```text
payment-platform/
├── deploy/
│   ├── base/
│   │   ├── payment-api.yaml
│   │   ├── payment-worker.yaml
│   │   └── payment-webhook.yaml
│   ├── overlays/
│   │   ├── dev/
│   │   ├── staging/
│   │   └── prod/
│   └── scripts/
│       ├── deployctl
│       ├── render-manifests.sh
│       └── verify-rollout.sh
├── config/
│   ├── env.example
│   ├── ports.md
│   └── release-matrix.md
├── docs/
│   ├── deployment-debugging.md
│   ├── incident-checklist.md
│   └── rollback-policy.md
└── services/
    ├── payment-api/
    ├── payment-ledger/
    └── payment-router/
```

## Rollout Status Command Reference

The following rollout status commands are used by deployment automation and by the release dashboard when checking Kubernetes Deployment readiness. Commands are grouped here because service names are similar and several deployments share adjacent namespaces or timeout values.

```bash
kubectl rollout status deploy/payment-api --timeout=45s
kubectl rollout status deploy/payment-api --timeout=60s
kubectl rollout status deploy/payment-api --timeout=75s
kubectl rollout status deploy/payment-api --timeout=90s
kubectl rollout status deploy/payment-api --timeout=120s
kubectl rollout status deploy/payment-worker --timeout=90s
kubectl rollout status deploy/payment-webhook --timeout=90s
kubectl rollout status deploy/payment-router --timeout=90s
kubectl rollout status deploy/payment-ledger --timeout=90s
kubectl rollout status deploy/payment-reconciler --timeout=90s
kubectl rollout status deploy/payment-settlement --timeout=90s
kubectl rollout status deploy/payment-notifier --timeout=90s
kubectl rollout status deploy/payment-gateway --timeout=90s
kubectl rollout status deploy/payment-api-canary --timeout=90s
kubectl rollout status deploy/payments-api --timeout=90s
kubectl rollout status deploy/payment-apis --timeout=90s
```

Rollout status checks are read-only and do not mutate cluster state. The deployment controller records the observed generation, updated replica count, available replica count, and progress deadline status. A rollout that exceeds its timeout may still complete later, but the release dashboard treats the timeout as a failed verification event.

## Deployment CLI Flags

The `deployctl` wrapper renders manifests, validates image tags, and optionally submits changes to the cluster. The flags below are accepted by the deployment subcommand and are documented together to avoid confusion between preview, validation, and apply modes.

```text
--apply
--approve-window
--audit-log
--canary-percent
--cluster
--config-file
--dry-run
--env
--force-reconcile
--image-tag
--namespace
--no-cache
--preview-only
--render-only
--rollback-on-fail
--wait
```

Flag behavior summary:

| Flag | Behavior |
|---|---|
| `--apply` | Submits rendered manifests to the selected cluster. |
| `--approve-window` | Requires the deployment window identifier to match the release calendar. |
| `--audit-log` | Emits a structured deployment event to the audit stream. |
| `--canary-percent` | Sets the initial traffic percentage for canary routing. |
| `--cluster` | Selects the Kubernetes cluster context alias. |
| `--config-file` | Loads deployment settings from a YAML file. |
| `--dry-run` | Performs client-side validation without submitting manifests. |
| `--env` | Selects the environment overlay. |
| `--force-reconcile` | Forces reconciliation even when the rendered hash is unchanged. |
| `--image-tag` | Overrides the image tag from the release matrix. |
| `--namespace` | Selects the Kubernetes namespace. |
| `--no-cache` | Disables cached manifest rendering. |
| `--preview-only` | Produces a deployment preview artifact without applying changes. |
| `--render-only` | Writes rendered manifests to disk. |
| `--rollback-on-fail` | Triggers rollback automation when verification fails. |
| `--wait` | Blocks until post-apply verification completes. |

## Release Version Matrix

Release versions are tracked in `config/release-matrix.md` and mirrored into the deployment dashboard. Patch releases may include manifest-only changes, application image changes, or both. The following versions are valid payment platform release identifiers in the current support window.

| Version | Channel | Notes |
|---|---|---|
| v4.8.6 | stable | Previous settlement retry baseline. |
| v4.8.7 | stable | Ledger pagination fix. |
| v4.8.8 | stable | Webhook timeout tuning. |
| v4.8.9 | stable | Router metrics label cleanup. |
| v4.9.0 | stable | Payment API dependency refresh. |
| v4.9.1 | stable | Deployment manifest and readiness probe update. |
| v4.9.2 | candidate | Reconciler queue visibility update. |
| v4.9.3 | candidate | Gateway header normalization. |
| v4.9.4 | candidate | Canary routing annotation update. |
| v4.10.0 | preview | Settlement batching changes. |
| v4.10.1 | preview | Worker memory request adjustment. |
| v4.10.2 | preview | Webhook retry policy update. |
| v4.11.0 | experimental | Ledger compaction prototype. |
| v4.11.1 | experimental | Router circuit breaker prototype. |
| v4.12.0 | experimental | Multi-region payment API image. |
| v5.0.0 | experimental | Major API contract migration. |

## Environment Configuration Reference

The payment services load environment variables from Kubernetes ConfigMaps and Secrets generated from the environment overlay. The keys below are present in `config/env.example` for local parity and deployment validation.

```dotenv
APP_ENV=staging
AUDIT_STREAM=payment-audit
CACHE_NAMESPACE=payment-cache
DB_POOL_SIZE=24
FEATURE_GATEWAY_ROUTING=true
LEDGER_REGION=us-east-1
LOG_LEVEL=info
METRICS_NAMESPACE=payment_platform
PAYMENT_PROVIDER=stripe
QUEUE_GROUP=payment-workers
RECONCILE_BATCH_SIZE=500
REQUEST_TIMEOUT_MS=8000
SERVICE_TIER=gold
SETTLEMENT_MODE=batched
TRACE_SAMPLE_RATE=0.15
WEBHOOK_RETRY_LIMIT=6
```

Environment key notes:

| Key | Source | Description |
|---|---|---|
| `APP_ENV` | ConfigMap | Logical environment name used by logging and metrics. |
| `AUDIT_STREAM` | ConfigMap | Audit event stream for deployment and payment events. |
| `CACHE_NAMESPACE` | ConfigMap | Prefix for cache keys shared by payment services. |
| `DB_POOL_SIZE` | ConfigMap | Maximum database connections per pod. |
| `FEATURE_GATEWAY_ROUTING` | ConfigMap | Enables gateway-based routing for payment requests. |
| `LEDGER_REGION` | ConfigMap | Primary ledger region identifier. |
| `LOG_LEVEL` | ConfigMap | Runtime logging level. |
| `METRICS_NAMESPACE` | ConfigMap | Metrics namespace prefix. |
| `PAYMENT_PROVIDER` | Secret | Active payment provider integration. |
| `QUEUE_GROUP` | ConfigMap | Worker queue group name. |
| `RECONCILE_BATCH_SIZE` | ConfigMap | Maximum reconciliation batch size. |
| `REQUEST_TIMEOUT_MS` | ConfigMap | Upstream request timeout in milliseconds. |
| `SERVICE_TIER` | ConfigMap | Service tier label used by routing and alerting. |
| `SETTLEMENT_MODE` | ConfigMap | Settlement processing mode. |
| `TRACE_SAMPLE_RATE` | ConfigMap | Distributed tracing sample rate. |
| `WEBHOOK_RETRY_LIMIT` | ConfigMap | Maximum webhook retry attempts. |

## Service Port Registry

The internal service registry assigns fixed ports for local development, smoke tests, and sidecar health checks. These values are not public ingress ports. Adjacent values are intentionally reserved for related payment components to simplify firewall and test harness configuration.

| Port | Component | Purpose |
|---:|---|---|
| 37260 | payment-api-admin | Admin diagnostics listener. |
| 37261 | payment-api-http | Local HTTP listener. |
| 37262 | payment-api-grpc | Local gRPC listener. |
| 37263 | payment-worker-http | Worker health endpoint. |
| 37264 | payment-worker-metrics | Worker metrics endpoint. |
| 37265 | payment-webhook-http | Webhook receiver endpoint. |
| 37266 | payment-webhook-metrics | Webhook metrics endpoint. |
| 37267 | payment-router-http | Router HTTP endpoint. |
| 37268 | payment-router-metrics | Router metrics endpoint. |
| 37269 | payment-ledger-http | Ledger HTTP endpoint. |
| 37270 | payment-ledger-metrics | Ledger metrics endpoint. |
| 37271 | payment-api-readiness | Readiness probe listener. |
| 37272 | payment-api-liveness | Liveness probe listener. |
| 37273 | payment-reconciler-http | Reconciler HTTP endpoint. |
| 37274 | payment-settlement-http | Settlement HTTP endpoint. |
| 37275 | payment-notifier-http | Notification HTTP endpoint. |

## Deployment Debugging Notes

Deployment debugging usually starts with rendered manifest comparison, image tag verification, and rollout status inspection. The release dashboard stores the rendered manifest hash, selected release version, deployment flags, and rollout command output for each deployment attempt. When a deployment fails verification, the dashboard links the failed attempt to the corresponding Kubernetes event stream and pod readiness history.

Common failure categories include image pull errors, readiness probe failures, missing environment keys, port collisions in local smoke tests, and progress deadline exceeded events. The static references in this document are intended to keep command strings, flags, release identifiers, environment keys, and port assignments consistent across runbooks, automation, and incident records.
