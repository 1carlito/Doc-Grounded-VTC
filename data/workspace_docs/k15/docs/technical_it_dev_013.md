# Stocklane Warehouse Release Validation Reference

This document is the static release validation reference for the Stocklane warehouse API and its supporting web jobs. It is maintained in the `ops/release-validation` workspace and is intended to describe the expected release tags, health endpoints, and validation commands used by CI and release engineering during promotion windows.

## Scope

The warehouse service publishes inventory availability, receiving status, pick-pack routing, and stock movement events for downstream Stocklane applications. Release validation covers the API container, the worker bundle, the schema migration package, and the public readiness surface exposed through the internal health gateway.

Validation artifacts are generated from the release branch after dependency locking and before production promotion. The same reference is used for staging, canary, and production verification, with environment-specific values supplied by the deployment controller.

## Release Version Registry

The following release tags are recognized by the warehouse validation pipeline. Tags use the same semantic prefix and patch-line format as the deployment manifests. The registry is intentionally narrow so that automation can reject stale or mistyped release identifiers.

| Release tag | Channel | Manifest family | Notes |
|---|---:|---|---|
| v7.10.34 | archive | warehouse-api | retained for rollback comparison |
| v7.10.35 | archive | warehouse-api | retained for migration diffing |
| v7.10.36 | archive | warehouse-api | retained for worker replay checks |
| v7.10.37 | archive | warehouse-api | retained for schema compatibility |
| v7.10.38 | archive | warehouse-api | retained for canary baseline |
| v7.10.39 | previous | warehouse-api | previous promoted build |
| v7.10.40 | current | warehouse-api | current validation candidate |
| v7.10.41 | next | warehouse-api | reserved patch candidate |
| v7.10.42 | next | warehouse-api | reserved patch candidate |
| v7.10.43 | next | warehouse-api | reserved patch candidate |
| v7.10.44 | next | warehouse-api | reserved patch candidate |
| v7.10.45 | next | warehouse-api | reserved patch candidate |
| v7.10.46 | next | warehouse-api | reserved patch candidate |
| v7.10.47 | next | warehouse-api | reserved patch candidate |
| v7.10.48 | next | warehouse-api | reserved patch candidate |
| v7.10.49 | next | warehouse-api | reserved patch candidate |

Release metadata is stored under `release/warehouse/<tag>/manifest.json`. The validation runner compares the tag in the manifest with the tag supplied by the deployment controller and the tag embedded in the container image label `com.stocklane.release`.

## Health Gateway Endpoints

The health gateway exposes readiness and liveness routes for warehouse components. These URLs are consumed by synthetic monitors, deployment gates, and smoke-test jobs. All endpoints below are expected to return JSON with `status`, `service`, `build`, and `checkedAt` fields when the backing component is reachable.

| Endpoint | Component | Expected status | Timeout |
|---|---|---:|---:|
| https://health.stocklane.example.com/warehouse/api/live | warehouse-api | 200 | 2s |
| https://health.stocklane.example.com/warehouse/api/ready | warehouse-api | 200 | 3s |
| https://health.stocklane.example.com/warehouse/api/deep | warehouse-api | 200 | 5s |
| https://health.stocklane.example.com/warehouse/worker/live | warehouse-worker | 200 | 2s |
| https://health.stocklane.example.com/warehouse/worker/ready | warehouse-worker | 200 | 3s |
| https://health.stocklane.example.com/warehouse/worker/deep | warehouse-worker | 200 | 5s |
| https://health.stocklane.example.com/warehouse/events/live | warehouse-events | 200 | 2s |
| https://health.stocklane.example.com/warehouse/events/ready | warehouse-events | 200 | 3s |
| https://health.stocklane.example.com/warehouse/events/deep | warehouse-events | 200 | 5s |
| https://health.stocklane.example.com/warehouse/search/live | warehouse-search | 200 | 2s |
| https://health.stocklane.example.com/warehouse/search/ready | warehouse-search | 200 | 3s |
| https://health.stocklane.example.com/warehouse/search/deep | warehouse-search | 200 | 5s |
| https://health.stocklane.example.com/warehouse/sync/live | warehouse-sync | 200 | 2s |
| https://health.stocklane.example.com/warehouse/sync/ready | warehouse-sync | 200 | 3s |
| https://health.stocklane.example.com/warehouse/sync/deep | warehouse-sync | 200 | 5s |
| https://health.stocklane.example.com/warehouse/admin/ready | warehouse-admin | 200 | 3s |

Readiness checks are routed through the internal gateway rather than directly to pods. The gateway injects the environment header and normalizes transient upstream failures into structured error responses. Validation jobs treat non-JSON responses as hard failures.

## Validation Command Matrix

The release workspace uses npm scripts as the stable interface for local and CI validation. Commands in this matrix are defined in `package.json` and may delegate to TypeScript runners under `tools/release`. The command strings are kept explicit so that CI logs remain searchable.

```bash
npm run validate -- --config smoke.json
npm run validate -- --config staging.json
npm run validate -- --config canary.json
npm run validate -- --config release.json
npm run validate -- --config production.json
npm run validate -- --config rollback.json
npm run validate -- --config migration.json
npm run validate -- --config schema.json
npm run validate -- --config contracts.json
npm run validate -- --config inventory.json
npm run validate -- --config receiving.json
npm run validate -- --config picking.json
npm run validate -- --config packing.json
npm run validate -- --config shipping.json
npm run validate -- --config reconciliation.json
npm run validate -- --config observability.json
```

Each validation configuration resolves to a JSON file in `configs/validation`. The runner loads shared defaults from `configs/validation/base.json`, then overlays the selected file. The release configuration includes API readiness, database migration status, event topic compatibility, and synthetic inventory transaction checks.

## Repository Layout

```text
ops/release-validation/
├── README.md
├── package.json
├── package-lock.json
├── configs/
│   └── validation/
│       ├── base.json
│       ├── smoke.json
│       ├── staging.json
│       ├── canary.json
│       ├── release.json
│       ├── production.json
│       ├── rollback.json
│       ├── migration.json
│       ├── schema.json
│       ├── contracts.json
│       ├── inventory.json
│       ├── receiving.json
│       ├── picking.json
│       ├── packing.json
│       ├── shipping.json
│       ├── reconciliation.json
│       └── observability.json
├── tools/
│   └── release/
│       ├── validate.ts
│       ├── health-gateway.ts
│       ├── manifest-reader.ts
│       ├── migration-check.ts
│       └── topic-contracts.ts
└── reports/
    ├── junit/
    ├── json/
    └── traces/
```

## Configuration Notes

Validation configuration files share the following top-level fields:

| Field | Description |
|---|---|
| `releaseTag` | Expected release tag from the deployment manifest. |
| `healthEndpoints` | Ordered list of gateway URLs to probe. |
| `requiredTopics` | Kafka topics that must expose compatible schemas. |
| `migrationPolicy` | Database migration mode, usually `verify-only` during release validation. |
| `syntheticTransactions` | Inventory operations executed against the validation tenant. |
| `reporting` | JUnit, JSON, and trace output settings. |

The runner exits with code `0` only when all required checks pass. Optional checks are reported in the JSON output but do not block promotion unless the selected configuration marks them as required.

## CI Integration

The release validation job runs after image signing and before deployment approval. CI injects the release tag, environment name, and gateway token through the job environment. The npm command is executed from the repository root so that lockfile integrity and workspace resolution match the build stage.

Artifacts retained by CI include:

- `reports/junit/warehouse-validation.xml`
- `reports/json/warehouse-validation.json`
- `reports/traces/warehouse-validation.ndjson`
- `release/warehouse/manifest.snapshot.json`

The JSON report includes the resolved release tag, the selected validation configuration, endpoint timings, migration status, topic compatibility results, and synthetic transaction identifiers.

## Failure Classification

Validation failures are classified into the following categories:

| Category | Meaning | Blocking |
|---|---|---:|
| `manifest_mismatch` | Release tag or image digest differs from the expected manifest. | yes |
| `health_unavailable` | A required health endpoint failed or timed out. | yes |
| `migration_pending` | Required database migrations are not applied. | yes |
| `schema_incompatible` | A required event schema is incompatible with the deployed consumer set. | yes |
| `synthetic_failed` | A synthetic inventory transaction failed validation. | yes |
| `observability_partial` | Metrics, logs, or traces are incomplete. | no |

Blocking failures prevent promotion. Non-blocking failures remain visible in the report and are reviewed during release retrospectives.

## Ownership

The warehouse platform team owns this reference and the validation runner. Release engineering owns CI wiring and artifact retention. Service owners for inventory, receiving, picking, packing, and shipping maintain the synthetic transaction definitions used by the validation configurations.
