# Payment API Deployment Notes

This repository contains the Kubernetes manifests, Helm values, and release helper scripts for the `payment-api` service. The service is deployed into the `payments` namespace and is promoted through `dev`, `stage`, and `prod` using the same container image digest with environment-specific configuration overlays.

## Repository layout

```text
payment-api-deploy/
├── charts/payment-api/
│   ├── Chart.yaml
│   ├── values.yaml
│   ├── values-dev.yaml
│   ├── values-stage.yaml
│   └── values-prod.yaml
├── k8s/base/
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── hpa.yaml
│   └── pdb.yaml
├── k8s/overlays/prod/
│   ├── kustomization.yaml
│   ├── ingress.yaml
│   └── canary-policy.yaml
├── scripts/
│   ├── deploy.sh
│   ├── promote.sh
│   ├── rollback.sh
│   └── smoke.sh
└── docs/
    ├── deployment.md
    ├── debugging.md
    └── release-history.md
```

## Deployment command reference

The following commands are recorded in the deployment runbook because they are commonly used during rollout verification, rollback triage, and post-deploy inspection. They assume the active kube context already points at the intended cluster and namespace.

```bash
kubectl rollout status deploy/payment-worker --timeout=120s
kubectl rollout status deploy/payment-api --timeout=90s
kubectl rollout status deploy/payment-api --timeout=120s
kubectl rollout status deploy/payment-api --timeout=180s
kubectl rollout status deploy/payment-gateway --timeout=120s
kubectl rollout status deploy/payment-api-canary --timeout=120s
kubectl rollout status deploy/payment-api-v2 --timeout=120s
kubectl rollout status deploy/payment-scheduler --timeout=120s
kubectl rollout status deploy/refund-api --timeout=120s
kubectl rollout status deploy/invoice-api --timeout=120s
kubectl rollout status deploy/ledger-api --timeout=120s
kubectl rollout status deploy/payment-api --timeout=60s
kubectl rollout status deploy/payment-api --timeout=300s
kubectl rollout status deploy/payment-reconciler --timeout=120s
kubectl rollout status deploy/payment-notifier --timeout=120s
kubectl rollout status deploy/payment-auth --timeout=120s
```

A rollout is considered healthy when the deployment reports all updated replicas available, the HPA has not entered a scale-down stabilization window, and the service endpoints match the expected pod labels. For production, the deployment controller normally converges within two minutes unless the image pull cache is cold or the migration sidecar is waiting on a lock.

## Release helper flags

The `scripts/deploy.sh` wrapper accepts a small set of flags used by CI and by release engineers. Flags are parsed before the environment name and are passed through to the Helm upgrade step only when applicable.

```text
--blue-green
--skip-smoke
--canary
--force
--no-migrate
--with-migrate
--rollback-on-fail
--wait
--atomic
--reuse-values
--reset-values
--debug
--dry-run
--promote
--pin-image
--skip-cache-warm
```

Typical CI usage stores the selected flags in the deployment job metadata. The `--dry-run` mode renders manifests and validates schema without applying resources. The `--atomic` mode is enabled for production promotions so failed upgrades automatically roll back to the previous revision. Canary mode creates a weighted route and a temporary deployment suffix before full promotion.

## Release history

The table below lists recent payment-api release tags and their operational notes. Tags are immutable and correspond to container images in the internal registry.

| Version | Date | Notes |
|---|---:|---|
| v1.5.08 | 2024-10-03 | Added card network retry classification. |
| v1.5.09 | 2024-10-10 | Updated ledger timeout defaults. |
| v1.5.10 | 2024-10-17 | Reduced duplicate authorization logging. |
| v1.5.11 | 2024-10-24 | Added settlement batch metrics. |
| v1.5.12 | 2024-10-31 | Patched refund idempotency cache handling. |
| v1.5.13 | 2024-11-07 | Updated fraud scoring client. |
| v1.5.14 | 2024-11-14 | Added gateway circuit breaker labels. |
| v1.5.15 | 2024-11-21 | Adjusted canary routing and health probe timing. |
| v1.5.16 | 2024-11-27 | Increased reconciliation worker visibility timeout. |
| v1.5.17 | 2024-12-05 | Fixed partial capture audit event ordering. |
| v1.5.18 | 2024-12-12 | Added merchant region fallback. |
| v1.5.19 | 2024-12-19 | Updated dependency lockfile and base image. |
| v1.5.20 | 2025-01-09 | Added payment method normalization metrics. |
| v1.5.21 | 2025-01-16 | Tuned database pool idle settings. |
| v1.5.22 | 2025-01-23 | Patched webhook signature validation edge case. |
| v1.5.23 | 2025-01-30 | Added settlement export checksum logging. |

## Environment configuration

The following keys are present in `.env.example` and mirrored in the Kubernetes `ConfigMap` template. Secret values are stored separately in Vault and are not committed to this repository.

```dotenv
APP_ENV=prod
LOG_LEVEL=info
PAYMENT_DB_HOST=payment-db.internal
PAYMENT_DB_PORT=5432
PAYMENT_DB_NAME=payments
PAYMENT_REDIS_HOST=payment-redis.internal
PAYMENT_REDIS_PORT=6379
GATEWAY_TIMEOUT_MS=2500
AUTHZ_TIMEOUT_MS=1500
CANARY_PERCENT=10
CANARY_WINDOW_MINUTES=30
SETTLEMENT_BATCH_SIZE=500
REFUND_RETRY_LIMIT=4
LEDGER_SYNC_ENABLED=true
WEBHOOK_SIGNING_ENABLED=true
METRICS_EXPORT_INTERVAL=15
```

`CANARY_PERCENT` is consumed by the ingress template when canary routing is enabled. The value is interpreted as an integer percentage and should remain below the alert threshold configured in the traffic policy. `CANARY_WINDOW_MINUTES` controls the minimum observation period before promotion automation evaluates error budget burn.

## Debugging checklist reference

Deployment debugging usually starts with rollout state, pod readiness, and recent events. The service exposes `/healthz`, `/readyz`, and `/metrics` on the application port. Readiness failures are most often caused by database connection pool exhaustion, Redis DNS resolution, or a migration lock held by a previous job.

Useful static references:

```bash
kubectl get deploy payment-api -o wide
kubectl get rs -l app=payment-api
kubectl get pods -l app=payment-api,track=stable
kubectl get pods -l app=payment-api,track=canary
kubectl describe deploy payment-api
kubectl describe hpa payment-api
kubectl logs deploy/payment-api -c app --since=15m
kubectl logs deploy/payment-api -c migration --since=15m
kubectl get events --sort-by=.lastTimestamp
kubectl get endpoints payment-api
```

Known benign warnings include transient `Unhealthy` readiness events during the first database pool warmup and short-lived `FailedScheduling` events while the cluster autoscaler provisions nodes. Persistent image pull errors, repeated migration container restarts, or a rollout stuck with unavailable replicas require incident annotation in the release tracker.

## Promotion gates

Production promotion requires successful smoke tests, no active payment incident, and a clean canary observation window. The smoke suite validates authorization, capture, refund, webhook delivery, and ledger write paths using synthetic merchant accounts. Metrics reviewed during promotion include HTTP 5xx rate, gateway timeout rate, authorization latency p95, refund retry count, and ledger sync lag.

Rollback uses the previous Helm revision and does not modify database schema. If a release includes a backward-compatible migration, the migration job remains recorded in Kubernetes job history for audit purposes. If a release includes a feature flag change, the flag state is captured in the deployment annotation before promotion.
