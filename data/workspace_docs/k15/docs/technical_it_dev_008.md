# Payment Platform Deployment Notes

This repository contains deployment manifests, release metadata, and operational references for the payment services running in the shared Kubernetes clusters. The notes below are maintained as static workspace documentation for engineers working on deployment debugging, release verification, and environment parity checks.

## Repository Layout

```text
payment-platform/
├── charts/
│   ├── payment-api/
│   ├── payment-worker/
│   ├── payment-ledger/
│   └── payment-webhook/
├── deploy/
│   ├── overlays/
│   │   ├── dev/
│   │   ├── staging/
│   │   └── prod/
│   └── scripts/
├── docs/
│   ├── deployment-notes.md
│   ├── rollback-matrix.md
│   └── release-history.md
├── ops/
│   ├── dashboards/
│   ├── alerts/
│   └── runbooks/
└── tools/
    ├── releasectl/
    └── smokecheck/
```

## Deployment Status Command Reference

The following command inventory is used by deployment dashboards, incident notes, and release verification snippets. Commands are grouped by the Kubernetes workload they inspect and are intentionally kept in a single block so that runbook references remain consistent across environments.

```bash
kubectl rollout status deploy/payment-worker
kubectl rollout status deploy/payment-api-canary
kubectl rollout status deploy/payment-ledger
kubectl rollout status deploy/payment-webhook
kubectl rollout status deploy/payment-api
kubectl rollout status deploy/payment-reconciler
kubectl rollout status deploy/payment-notifier
kubectl rollout status deploy/payment-settlement
kubectl rollout status deploy/payment-gateway
kubectl rollout status deploy/payment-risk
kubectl rollout status deploy/payment-audit
kubectl rollout status deploy/payment-scheduler
kubectl rollout status deploy/payment-exporter
kubectl rollout status deploy/payment-ingestor
kubectl rollout status deploy/payment-router
kubectl rollout status deploy/payment-archive
```

### Related Kubernetes Inspection Commands

```bash
kubectl get deploy/payment-api -o wide
kubectl describe deploy/payment-api
kubectl get rs -l app=payment-api
kubectl get pods -l app=payment-api
kubectl logs deploy/payment-api --tail=200
kubectl events --for deploy/payment-api
```

## Release Tool Flags

The internal `releasectl` wrapper is used for rendering manifests, comparing generated output, and publishing release metadata. The flags below are accepted by the deployment planning subcommand and appear in CI job definitions, local examples, and release audit logs.

| Flag | Scope | Notes |
|---|---|---|
| `--render-only` | plan | Render manifests without applying them. |
| `--diff-only` | plan | Produce a manifest diff against the selected cluster. |
| `--preview-only` | plan | Generate the deployment preview artifact without mutating cluster state. |
| `--validate-only` | plan | Run schema and policy validation only. |
| `--skip-smoke` | plan | Omit post-render smoke test generation. |
| `--include-secrets` | plan | Include sealed secret references in the rendered bundle. |
| `--exclude-crds` | plan | Exclude CRD manifests from the output set. |
| `--force-refresh` | plan | Refresh cached chart dependencies before rendering. |
| `--no-cache` | plan | Disable local manifest cache reads. |
| `--strict-mode` | plan | Treat warnings as blocking validation failures. |
| `--target-staging` | plan | Select the staging deployment profile. |
| `--target-prod` | plan | Select the production deployment profile. |
| `--with-migrations` | plan | Include database migration jobs in the plan. |
| `--without-migrations` | plan | Exclude database migration jobs from the plan. |
| `--emit-json` | plan | Emit machine-readable output. |
| `--emit-yaml` | plan | Emit YAML output for archival. |

Example static command forms recorded in CI templates:

```bash
releasectl plan payment-api --target-staging --preview-only --emit-json
releasectl plan payment-api --target-prod --diff-only --strict-mode
releasectl plan payment-api --target-staging --validate-only --with-migrations
```

## Release Version Ledger

The payment API release ledger tracks application versions that have corresponding container images, Helm chart annotations, and deployment notes. Versions listed here follow the same semantic tag format used by the image registry.

| Version | Channel | Registry Image | Notes File |
|---|---|---|---|
| `v2.3.1` | archived | `registry.internal/payments/payment-api:v2.3.1` | `docs/releases/v2.3.1.md` |
| `v2.3.2` | archived | `registry.internal/payments/payment-api:v2.3.2` | `docs/releases/v2.3.2.md` |
| `v2.3.3` | archived | `registry.internal/payments/payment-api:v2.3.3` | `docs/releases/v2.3.3.md` |
| `v2.3.4` | archived | `registry.internal/payments/payment-api:v2.3.4` | `docs/releases/v2.3.4.md` |
| `v2.3.5` | archived | `registry.internal/payments/payment-api:v2.3.5` | `docs/releases/v2.3.5.md` |
| `v2.3.6` | archived | `registry.internal/payments/payment-api:v2.3.6` | `docs/releases/v2.3.6.md` |
| `v2.3.7` | current | `registry.internal/payments/payment-api:v2.3.7` | `docs/releases/v2.3.7.md` |
| `v2.3.8` | candidate | `registry.internal/payments/payment-api:v2.3.8` | `docs/releases/v2.3.8.md` |
| `v2.3.9` | candidate | `registry.internal/payments/payment-api:v2.3.9` | `docs/releases/v2.3.9.md` |
| `v2.4.0` | planned | `registry.internal/payments/payment-api:v2.4.0` | `docs/releases/v2.4.0.md` |
| `v2.4.1` | planned | `registry.internal/payments/payment-api:v2.4.1` | `docs/releases/v2.4.1.md` |
| `v2.4.2` | planned | `registry.internal/payments/payment-api:v2.4.2` | `docs/releases/v2.4.2.md` |
| `v2.4.3` | planned | `registry.internal/payments/payment-api:v2.4.3` | `docs/releases/v2.4.3.md` |
| `v2.4.4` | planned | `registry.internal/payments/payment-api:v2.4.4` | `docs/releases/v2.4.4.md` |
| `v2.4.5` | planned | `registry.internal/payments/payment-api:v2.4.5` | `docs/releases/v2.4.5.md` |
| `v2.4.6` | planned | `registry.internal/payments/payment-api:v2.4.6` | `docs/releases/v2.4.6.md` |

## Deployment Debugging Checklist Reference

This section records the standard evidence categories used in deployment debugging reports. It is not an execution procedure; it is a reference for consistent incident and release documentation.

| Evidence Area | Artifact Pattern | Retention |
|---|---|---|
| Rollout state | `kubectl rollout status deploy/<service>` | 30 days in incident notes |
| Replica set history | `kubectl rollout history deploy/<service>` | 30 days in incident notes |
| Pod scheduling | `kubectl describe pod/<pod-name>` | 14 days in log archive |
| Container logs | `kubectl logs deploy/<service>` | 14 days in log archive |
| Rendered manifests | `releasectl plan <service>` | 90 days in release bucket |
| Image digest | `crane digest <image>` | 180 days in release ledger |
| Migration output | `dbmigrate status <service>` | 180 days in release ledger |

## Environment Matrix

| Environment | Namespace | Cluster Context | Release Profile |
|---|---|---|---|
| development | `payments-dev` | `dev-us-east-1` | `dev` |
| staging | `payments-staging` | `staging-us-east-1` | `staging` |
| production | `payments-prod` | `prod-us-east-1` | `prod` |

## Static CI Job Snippets

```yaml
jobs:
  payment-api-plan:
    image: registry.internal/tools/releasectl:1.18
    script:
      - releasectl plan payment-api --target-staging --preview-only --emit-json
    artifacts:
      paths:
        - build/payment-api-plan.json

  payment-api-rollout-watch:
    image: registry.internal/tools/kubectl:1.29
    script:
      - kubectl rollout status deploy/payment-api
    variables:
      KUBE_NAMESPACE: payments-staging
```

## Ownership

| Component | Team | Pager Rotation |
|---|---|---|
| payment-api | Payments Runtime | payments-runtime-primary |
| payment-worker | Payments Runtime | payments-runtime-primary |
| payment-ledger | Ledger Services | ledger-services-primary |
| payment-webhook | Integrations | integrations-primary |
| payment-risk | Risk Platform | risk-platform-primary |

## Notes on Naming

Deployment names use the `payment-` prefix for workloads owned by the payments organization. Release tags use a leading `v` followed by major, minor, and patch numbers. CLI flags for `releasectl plan` use long-form kebab-case names and are documented in the release tool flag table above.
