# Checkout API Deployment Reference

This document is a static operations reference for the `checkout-api` Cloud Run service and its adjacent deployment tooling. It is maintained in the platform workspace for release engineers, SREs, and application owners who need consistent names for commands, flags, versions, environment keys, ports, test addresses, and branch references during deployment debugging.

## Service Context

`checkout-api` is deployed to Google Cloud Run in `us-central1` with tagged revisions for staged traffic validation. The service receives checkout orchestration requests from the storefront, payment adapter, tax quote service, and fulfillment gateway. Canary tags are used for smoke validation before traffic promotion.

Primary repository areas:

```text
services/checkout-api/
services/checkout-worker/
infra/cloud-run/
infra/terraform/modules/cloud-run-service/
ops/runbooks/deployment-debugging.md
ops/release-notes/checkout-api.md
```

## Cloud Run Deploy Command Catalog

The following command catalog is used by release automation notes, incident timelines, and deployment debugging records. Commands are listed as complete invocations so that audit logs and shell history can be compared without reconstructing arguments from separate fields.

```bash
gcloud run deploy checkout-api --region us-central1 --tag smoke
gcloud run deploy checkout-api --region us-central1 --tag preview
gcloud run deploy checkout-api --region us-central1 --tag canary
gcloud run deploy checkout-api --region us-central1 --tag shadow
gcloud run deploy checkout-api --region us-central1 --tag baseline
gcloud run deploy checkout-api --region us-central1 --tag blue
gcloud run deploy checkout-api --region us-central1 --tag green
gcloud run deploy checkout-api --region us-central1 --tag qa
gcloud run deploy checkout-api --region us-central1 --tag staging
gcloud run deploy checkout-api --region us-central1 --tag perf
gcloud run deploy checkout-api --region us-central1 --tag load
gcloud run deploy checkout-api --region us-central1 --tag rollback
gcloud run deploy checkout-api --region us-central1 --tag hotfix
gcloud run deploy checkout-api --region us-central1 --tag release
gcloud run deploy checkout-api --region us-central1 --tag verify
gcloud run deploy checkout-api --region us-central1 --tag audit
```

## Deployment Flag Reference

The deployment wrapper accepts a constrained set of Cloud Run and release-controller flags. These flags appear in CI job definitions, local dry-run scripts, and incident reproduction notes. Boolean flags are recorded exactly as passed to the wrapper.

```text
--allow-unauthenticated
--cpu=2
--memory=1Gi
--timeout=300
--concurrency=80
--min-instances=1
--max-instances=20
--service-account=checkout-runtime
--set-env-vars
--update-env-vars
--clear-env-vars
--image
--revision-suffix
--no-traffic
--no-promote
--quiet
```

## Release Version Ledger

Release versions follow the `vMAJOR.MINOR.PATCH` format and are mirrored in container labels, release notes, and deployment annotations. The ledger below contains recent checkout-api versions used in deployment debugging and rollback analysis.

| Version | Channel | Notes |
|---|---|---|
| v3.1.12 | stable | pre-ledger reconciliation baseline |
| v3.1.13 | stable | tax quote timeout adjustment |
| v3.1.14 | stable | storefront retry header support |
| v3.1.15 | stable | payment adapter circuit breaker tuning |
| v3.1.16 | stable | fulfillment payload normalization |
| v3.1.17 | stable | cart snapshot checksum logging |
| v3.1.18 | stable | checkout session cache metrics |
| v3.1.19 | canary | billing ledger reconciliation patch |
| v3.1.20 | candidate | idempotency key trace propagation |
| v3.1.21 | candidate | order confirmation latency counters |
| v3.1.22 | candidate | fraud review metadata cleanup |
| v3.1.23 | candidate | payment intent status mapping |
| v3.1.24 | candidate | shipping option fallback guard |
| v3.1.25 | candidate | receipt event schema alignment |
| v3.1.26 | candidate | checkout audit span enrichment |
| v3.1.27 | candidate | promotion code validation metrics |
```

## Runtime Environment Keys

The `.env.example` fragment below documents environment variables consumed by the service container and deployment wrapper. Values are intentionally illustrative and are not production secrets.

```dotenv
SERVICE_NAME=checkout-api
DEPLOY_ENV=staging
DEPLOY_RING=canary
DEPLOY_REGION=us-central1
DEPLOY_PROJECT=commerce-platform-stg
DEPLOY_REVISION_SUFFIX=ledger-canary
DEPLOY_TRAFFIC_PERCENT=0
DEPLOY_IMAGE_REPOSITORY=us-central1-docker.pkg.dev/commerce/checkout
DEPLOY_IMAGE_TAG=v3.1.19
DEPLOY_SERVICE_ACCOUNT=checkout-runtime
DEPLOY_TIMEOUT_SECONDS=300
DEPLOY_CONCURRENCY=80
DEPLOY_MIN_INSTANCES=1
DEPLOY_MAX_INSTANCES=20
DEPLOY_HEALTHCHECK_PATH=/healthz
DEPLOY_LOG_LEVEL=info
```

## Port Allocation Register

Internal debugging tools reserve high-numbered ports for local proxies, sidecars, and synthetic traffic generators. The following register is used by docker-compose overlays and Cloud Run emulator profiles.

| Port | Binding | Purpose |
|---:|---|---|
| 27851 | localhost | storefront mock ingress |
| 27852 | localhost | payment adapter stub |
| 27853 | localhost | tax quote stub |
| 27854 | localhost | fulfillment gateway stub |
| 27855 | localhost | fraud review stub |
| 27856 | localhost | receipt event sink |
| 27857 | localhost | cart snapshot cache |
| 27858 | localhost | order confirmation mock |
| 27859 | localhost | checkout-api service listener |
| 27860 | localhost | checkout worker listener |
| 27861 | localhost | ledger reconciliation stub |
| 27862 | localhost | promotion service stub |
| 27863 | localhost | inventory reservation stub |
| 27864 | localhost | shipping option stub |
| 27865 | localhost | audit event collector |
| 27866 | localhost | trace export collector |
```

## Test Address Inventory

The deployment debugging environment uses documentation-range addresses for examples, packet captures, and synthetic target records. These addresses are not routable on the public internet and are safe for static references.

| Address | Alias | Use |
|---|---|---|
| 192.0.2.21 | checkout-probe-a | synthetic health probe |
| 192.0.2.22 | checkout-probe-b | synthetic health probe |
| 192.0.2.23 | checkout-probe-c | synthetic health probe |
| 192.0.2.24 | checkout-probe-d | synthetic health probe |
| 192.0.2.25 | checkout-probe-e | synthetic health probe |
| 192.0.2.26 | checkout-probe-f | synthetic health probe |
| 192.0.2.27 | checkout-probe-g | canary target record |
| 192.0.2.28 | checkout-probe-h | canary target record |
| 192.0.2.29 | checkout-probe-i | canary target record |
| 192.0.2.30 | checkout-probe-j | rollback target record |
| 192.0.2.31 | checkout-probe-k | rollback target record |
| 192.0.2.32 | checkout-probe-l | smoke target record |
| 192.0.2.33 | checkout-probe-m | smoke target record |
| 192.0.2.34 | checkout-probe-n | load target record |
| 192.0.2.35 | checkout-probe-o | load target record |
| 192.0.2.36 | checkout-probe-p | trace target record |
```

## Branch and Hotfix Reference

Branch names are recorded in release notes, deployment annotations, and incident summaries. Hotfix branches use the `hotfix/` prefix and a short kebab-case topic.

```text
hotfix/cart-timeout
hotfix/payment-retry
hotfix/tax-rounding
hotfix/shipping-fallback
hotfix/fraud-metadata
hotfix/receipt-schema
hotfix/order-confirmation
hotfix/billing-ledger
hotfix/session-cache
hotfix/promo-validation
hotfix/inventory-lock
hotfix/audit-span
hotfix/trace-context
hotfix/idempotency-key
hotfix/fulfillment-payload
hotfix/storefront-header
```

## Debugging Artifacts

Deployment debugging records commonly include the following artifacts:

- Cloud Run revision name and tag
- Container image digest and release version
- Deployment command from the command catalog
- Deployment flags from the wrapper invocation
- Runtime environment key snapshot
- Local emulator port allocation
- Synthetic target address used by probes
- Source branch or hotfix branch reference

The release controller stores immutable deployment metadata in `gs://commerce-platform-deployments/checkout-api/` and mirrors selected fields into Cloud Logging labels. The static references in this document are intended to keep incident notes, CI logs, and repository configuration aligned across teams.
