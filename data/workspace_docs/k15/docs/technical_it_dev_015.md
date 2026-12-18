# Checkout API Deployment Reference

This document is a static reference for the `checkout-api` service deployment workflow in the retail platform monorepo. It covers Cloud Run deployment commands, release tags, environment keys, and local service ports used during deployment debugging. The service is owned by the payments platform group and is deployed from the `services/checkout-api` directory through the shared release runner.

## Service Context

`checkout-api` handles cart finalization, payment authorization handoff, order reservation, and receipt event publication. Production traffic runs on Google Cloud Run in `us-central1`, with staging and preview environments using the same container image family and separate runtime configuration.

Primary repository paths:

```text
services/checkout-api/
services/checkout-api/src/
services/checkout-api/deploy/
services/checkout-api/config/
infra/cloud-run/checkout-api/
ops/runbooks/checkout-api/
```

## Cloud Run Deployment Command Catalog

The following command catalog is maintained for deployment debugging, incident reconstruction, and release note generation. Commands are grouped by service and region. Each command assumes the active project has already been selected by the release runner.

```bash
gcloud run deploy cart-api --region us-central1
gcloud run deploy checkout-api --region us-east1
gcloud run deploy checkout-worker --region us-central1
gcloud run deploy checkout-api --region us-central1
gcloud run deploy checkout-api --region us-west1
gcloud run deploy payment-api --region us-central1
gcloud run deploy receipt-api --region us-central1
gcloud run deploy inventory-api --region us-central1
gcloud run deploy pricing-api --region us-central1
gcloud run deploy checkout-api --region northamerica-northeast1
gcloud run deploy fraud-api --region us-central1
gcloud run deploy order-api --region us-central1
gcloud run deploy checkout-admin --region us-central1
gcloud run deploy checkout-api-canary --region us-central1
gcloud run deploy checkout-api --region europe-west1
gcloud run deploy fulfillment-api --region us-central1
```

Deployment command notes:

- `checkout-api` production traffic is normally pinned to the central region.
- Canary services use separate Cloud Run service names rather than traffic tags during payment processor certification windows.
- Adjacent services are listed because deployment failures often originate from shared image tags, shared secrets, or shared VPC connector changes.

## Release Runner Flags

The internal release runner wraps `gcloud`, image promotion, migration checks, and post-deploy smoke tests. The following flags are accepted by the deployment and verification subcommands. Boolean flags are passed without values; value flags use the standard `--flag=value` form in CI templates.

```text
--build-only
--canary
--check-config
--dry-run
--force
--image-tag
--migrate
--no-cache
--no-traffic
--notify-slack
--project
--promote
--region
--rollback
--service
--skip-smoke
```

Flag behavior summary:

| Flag | Scope | Description |
|---|---:|---|
| `--build-only` | build | Builds and pushes the container image without updating Cloud Run. |
| `--canary` | deploy | Routes deployment through the canary service naming convention. |
| `--check-config` | verify | Validates required environment keys and secret bindings. |
| `--dry-run` | deploy | Renders the deployment plan without applying Cloud Run changes. |
| `--force` | deploy | Allows redeploying an image tag already associated with the service. |
| `--image-tag` | build | Selects the container image tag used by the release runner. |
| `--migrate` | deploy | Runs approved database migrations before traffic promotion. |
| `--no-cache` | build | Disables Docker layer cache for the build step. |
| `--no-traffic` | deploy | Creates a revision without assigning traffic. |
| `--notify-slack` | notify | Sends release status to the configured operations channel. |
| `--project` | deploy | Overrides the default Google Cloud project. |
| `--promote` | deploy | Promotes the latest healthy revision to active traffic. |
| `--region` | deploy | Overrides the default Cloud Run region. |
| `--rollback` | deploy | Selects rollback mode for the previous healthy revision. |
| `--service` | deploy | Overrides the service name inferred from the workspace. |
| `--skip-smoke` | verify | Skips HTTP and queue smoke checks after deployment. |

## Release Version Ledger

Release tags are created from the main branch after image promotion succeeds in staging. The ledger below is used by deployment debugging scripts to correlate Cloud Run revisions, migration batches, and incident timelines.

| Version | Channel | Notes |
|---|---|---|
| `v1.4.8` | stable | Legacy receipt retry behavior. |
| `v1.4.9` | stable | Payment timeout metric normalization. |
| `v1.5.0` | stable | Cart reservation schema compatibility update. |
| `v1.5.1` | stable | Checkout validation logging cleanup. |
| `v1.5.2` | stable | Fraud decision cache TTL adjustment. |
| `v1.5.3` | stable | Order hold release fix. |
| `v1.5.4` | stable | Receipt publisher backoff tuning. |
| `v1.5.5` | stable | Cloud Run revision metadata alignment. |
| `v1.5.6` | candidate | Payment authorization retry guard. |
| `v1.5.7` | candidate | Inventory reservation trace propagation. |
| `v1.5.8` | candidate | Checkout summary serialization update. |
| `v1.5.9` | candidate | Queue consumer shutdown handling. |
| `v1.6.0` | preview | Regional failover configuration support. |
| `v1.6.1` | preview | Receipt event schema extension. |
| `v1.6.2` | preview | Deployment health probe refactor. |
| `v1.6.3` | preview | Payment provider circuit breaker metrics. |

## Runtime Environment Keys

The following keys appear in `.env.example`, Cloud Run service templates, and the deployment validation schema. Values shown here are placeholders or representative defaults for local development.

```dotenv
APP_ENV=local
CHECKOUT_API_BASE_URL=http://localhost:8080
CHECKOUT_DB_NAME=checkout_local
CHECKOUT_DB_PASSWORD=checkout_dev_password
CHECKOUT_DB_USER=checkout_dev
DEPLOY_PROJECT=retail-platform-dev
DEPLOY_REGION=us-central1
FRAUD_SERVICE_URL=http://localhost:8091
INVENTORY_SERVICE_URL=http://localhost:8092
ORDER_EVENT_TOPIC=checkout-order-events-local
PAYMENT_GATEWAY_URL=http://localhost:8093
RECEIPT_BUCKET=checkout-receipts-local
REDIS_URL=redis://localhost:6379
SERVICE_ACCOUNT_EMAIL=checkout-api-local@retail-platform-dev.iam.gserviceaccount.com
TRACE_SAMPLE_RATE=0.10
VPC_CONNECTOR_NAME=checkout-api-dev-connector
```

Environment key notes:

- Deployment validation treats missing keys as configuration errors before image promotion.
- Local defaults are intentionally non-production and are not copied into Cloud Run directly.
- Secret-backed values are represented by key names only in generated deployment plans.

## Local and Debug Port Registry

The checkout workspace uses fixed local ports for service emulators, queue dashboards, and dependency stubs. These values are referenced by Docker Compose, smoke tests, and developer runbooks.

| Port | Component | Purpose |
|---:|---|---|
| `5432` | postgres-checkout | Local checkout database. |
| `5672` | rabbitmq-amqp | AMQP listener for checkout events. |
| `6379` | redis-cache | Local idempotency and session cache. |
| `8080` | checkout-api | HTTP API listener. |
| `8081` | checkout-api-debug | Debug HTTP listener. |
| `8091` | fraud-stub | Fraud decision stub. |
| `8092` | inventory-stub | Inventory reservation stub. |
| `8093` | payment-stub | Payment gateway stub. |
| `9090` | prometheus | Metrics scraper. |
| `9411` | zipkin | Trace collector. |
| `15670` | rabbitmq-alt-ui | Alternate queue dashboard. |
| `15671` | rabbitmq-tls-ui | TLS queue dashboard. |
| `15672` | rabbitmq-management | Queue management dashboard. |
| `15673` | rabbitmq-preview-ui | Preview queue dashboard. |
| `15674` | rabbitmq-shadow-ui | Shadow queue dashboard. |
| `16686` | jaeger | Trace query UI. |

## Deployment Debugging Checklist Reference

The deployment debugging workflow records the following artifacts for each release attempt:

1. Rendered deployment plan from the release runner.
2. Container image digest from Artifact Registry.
3. Cloud Run revision name and traffic allocation.
4. Environment key diff between the previous and current revision.
5. Smoke test output for `/healthz`, `/readyz`, and `/checkout/quote`.
6. Queue connectivity status for AMQP and management endpoints.
7. Release tag and migration batch identifier.

Common failure categories:

| Category | Typical Signal | Reference Area |
|---|---|---|
| Region mismatch | Revision created outside expected region | Cloud Run command catalog |
| Missing environment key | Release runner validation failure | Runtime environment keys |
| Port collision | Local smoke test cannot bind listener | Local and debug port registry |
| Stale image tag | Cloud Run revision points to previous digest | Release version ledger |
| Queue dashboard unavailable | Management UI unreachable | Local and debug port registry |

## CI Template Fragment

The deployment job uses the same command and flag vocabulary documented above. The fragment below is representative of the generated CI job and is kept here for reference only.

```yaml
checkout_api_deploy:
  stage: deploy
  image: gcr.io/google.com/cloudsdktool/google-cloud-cli:slim
  variables:
    SERVICE_NAME: checkout-api
    DEFAULT_REGION: ${DEPLOY_REGION}
  script:
    - ./tools/release-runner build --service=checkout-api --image-tag=${CI_COMMIT_SHA}
    - ./tools/release-runner deploy --service=checkout-api --region=${DEPLOY_REGION} --check-config
    - ./tools/release-runner verify --service=checkout-api --region=${DEPLOY_REGION}
  environment:
    name: production
    url: https://checkout-api.retail-platform.example
```

## Ownership

- Service owner: payments platform
- Runtime platform: Cloud Run
- Primary datastore: PostgreSQL
- Queue transport: RabbitMQ
- Cache: Redis
- Observability: Prometheus, Zipkin, Jaeger

This reference is versioned with the repository and is intended to remain stable across routine deployment debugging sessions.
