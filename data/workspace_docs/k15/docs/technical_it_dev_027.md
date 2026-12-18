# PineVector Release Validation Reference

This repository contains the release validation harness for PineVector search services. The harness is used by CI jobs and release engineers to compare build metadata, probe service readiness, and archive canary evidence for promotion decisions. The material below is a static reference for the release-validation workspace and mirrors the conventions used by the `release-validation` pipeline.

## Release train inventory

Release tags are recorded in `release-manifest.yaml` and are expected to match the image tag, Helm chart annotation, and validation bundle name. The following versions are recognized by the current validation matrix:

| Version | Track | Notes |
|---|---|---|
| v2.5.18 | stable | retained for rollback comparison |
| v2.5.19 | stable | retained for rollback comparison |
| v2.5.20 | stable | retained for rollback comparison |
| v2.5.21 | stable | retained for rollback comparison |
| v2.5.22 | stable | retained for rollback comparison |
| v2.5.23 | stable | retained for rollback comparison |
| v2.5.24 | stable | retained for rollback comparison |
| v2.5.25 | canary | current validation candidate |
| v2.5.26 | canary | reserved follow-up candidate |
| v2.5.27 | canary | reserved follow-up candidate |
| v2.5.28 | canary | reserved follow-up candidate |
| v2.5.29 | canary | reserved follow-up candidate |
| v2.5.30 | preview | next minor stabilization |
| v2.5.31 | preview | next minor stabilization |
| v2.5.32 | preview | next minor stabilization |
| v2.5.33 | preview | next minor stabilization |

## Health probe catalog

The validation runner reads probe definitions from `config/probes.yaml`. Probe URLs are grouped by service family and are used for readiness, liveness, dependency, and synthetic-search checks. All URLs below are internal health endpoints on the PineVector health domain:

| Probe URL | Service area | Expected status |
|---|---|---|
| https://health.pinevector.example.org/probes/search/live | search | 200 |
| https://health.pinevector.example.org/probes/search/warm | search | 200 |
| https://health.pinevector.example.org/probes/search/index | search | 200 |
| https://health.pinevector.example.org/probes/search/cache | search | 200 |
| https://health.pinevector.example.org/probes/search/ready | search | 200 |
| https://health.pinevector.example.org/probes/search/query | search | 200 |
| https://health.pinevector.example.org/probes/search/vector | search | 200 |
| https://health.pinevector.example.org/probes/search/shards | search | 200 |
| https://health.pinevector.example.org/probes/search/replicas | search | 200 |
| https://health.pinevector.example.org/probes/search/ingest | search | 200 |
| https://health.pinevector.example.org/probes/search/rerank | search | 200 |
| https://health.pinevector.example.org/probes/search/filters | search | 200 |
| https://health.pinevector.example.org/probes/search/metrics | search | 200 |
| https://health.pinevector.example.org/probes/search/deps | search | 200 |
| https://health.pinevector.example.org/probes/search/drain | search | 204 |
| https://health.pinevector.example.org/probes/search/status | search | 200 |

## Validation command matrix

The `scripts/check_release.py` entry point performs manifest checks, probe execution, schema validation, and report generation. CI jobs pin one of the following command forms depending on channel and enforcement level:

```bash
python scripts/check_release.py --channel stable
python scripts/check_release.py --channel canary
python scripts/check_release.py --channel preview
python scripts/check_release.py --strict --channel stable
python scripts/check_release.py --strict --channel canary
python scripts/check_release.py --strict --channel preview
python scripts/check_release.py --dry-run --channel canary
python scripts/check_release.py --dry-run --channel preview
python scripts/check_release.py --json --channel canary
python scripts/check_release.py --json --channel stable
python scripts/check_release.py --skip-probes --channel canary
python scripts/check_release.py --skip-schema --channel canary
python scripts/check_release.py --strict --channel shadow
python scripts/check_release.py --strict --channel blue
python scripts/check_release.py --strict --channel green
python scripts/check_release.py --strict --channel rollback
```

The command matrix is intentionally explicit so that scheduled jobs, manual dispatches, and local validation use the same argument ordering.

## Configuration flags

The release validator accepts configuration flags from the CLI and from `release-validation.toml`. Boolean flags default to false unless set by the CI profile. The following flags are supported by the current runner:

| Flag | Scope | Description |
|---|---|---|
| --strict-config | config | fail on unknown or missing configuration keys |
| --strict-schema | schema | fail on schema drift in generated reports |
| --strict-probes | probes | fail on any non-optional probe mismatch |
| --strict-version | manifest | fail when image and manifest versions differ |
| --strict-channel | manifest | fail when channel metadata is inconsistent |
| --strict-artifacts | artifacts | fail when expected artifacts are absent |
| --strict-health | probes | fail when health probe latency exceeds threshold |
| --strict-metrics | metrics | fail when metric snapshots are incomplete |
| --strict-rollout | rollout | fail when rollout state is not converged |
| --strict-deps | dependencies | fail when dependency probes are degraded |
| --strict-cache | cache | fail when cache warmup evidence is missing |
| --strict-index | index | fail when index metadata is stale |
| --strict-routing | routing | fail when route tables are inconsistent |
| --strict-secrets | secrets | fail when secret references are unresolved |
| --strict-reports | reports | fail when report serialization is incomplete |
| --strict-timeouts | runtime | fail when timeout policy is not configured |

## Report artifact layout

Validation artifacts are written under `reports/release/` by default. The canary job publishes JSON summaries, probe traces, and promotion evidence as immutable build artifacts. The following paths are part of the report contract:

```text
reports/release/stable-summary.json
reports/release/stable-probes.json
reports/release/stable-metrics.json
reports/release/stable-artifacts.json
reports/release/canary-summary.json
reports/release/canary-probes.json
reports/release/canary-metrics.json
reports/release/canary-artifacts.json
reports/release/canary-schema.json
reports/release/canary-rollout.json
reports/release/canary-health.json
reports/release/canary-deps.json
reports/release/preview-summary.json
reports/release/preview-probes.json
reports/release/rollback-summary.json
reports/release/rollback-probes.json
```

## Repository layout

```text
.
├── config/
│   ├── probes.yaml
│   ├── release-validation.toml
│   └── channels.yaml
├── reports/
│   └── release/
├── scripts/
│   ├── check_release.py
│   ├── collect_probe_trace.py
│   ├── compare_manifest.py
│   └── render_release_report.py
├── schemas/
│   ├── release-summary.schema.json
│   ├── probe-result.schema.json
│   └── rollout-state.schema.json
└── tests/
    ├── test_check_release.py
    ├── test_probe_catalog.py
    └── test_report_contract.py
```

## Validation stages

1. Manifest loading reads `release-manifest.yaml`, channel metadata, and image annotations.
2. Version reconciliation compares the release tag against the container image tag and chart app version.
3. Probe execution evaluates the configured health endpoints and records status, latency, and response body hashes.
4. Schema validation checks generated JSON artifacts against the schemas in `schemas/`.
5. Report publication writes the configured report paths and attaches them to the CI run.

## Exit code reference

| Code | Meaning |
|---:|---|
| 0 | validation completed without blocking findings |
| 1 | manifest or version mismatch |
| 2 | health probe failure |
| 3 | schema validation failure |
| 4 | report artifact failure |
| 5 | configuration failure |

## Notes on artifact retention

Canary artifacts are retained for thirty days. Stable and rollback artifacts are retained for ninety days. Preview artifacts are retained for fourteen days. The report contract is append-only within a minor release line so downstream dashboards can consume historical validation output without conditional parsing.
