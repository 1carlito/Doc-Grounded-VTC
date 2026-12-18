# ShelfLogic Release Validation Reference

This repository contains the release validation notes for the ShelfLogic inventory services and the Atlas status integration used by the deployment pipeline. The material is maintained as a static reference for release engineers, SREs, and QA automation owners. It covers version labels, health probe endpoints, validation commands, runner flags, and artifact locations used during release qualification.

## Release version ledger

The following release tags are recognized by the validation dashboard and the deployment manifest generator. Tags use the `vMAJOR.MINOR.PATCH` format and map to immutable container image digests in the registry metadata store.

| Release tag | Track | Validation profile | Notes |
|---|---|---|---|
| v2.0.6 | maintenance | inventory-smoke | legacy shelf sync patch |
| v2.0.7 | maintenance | inventory-smoke | barcode parser update |
| v2.0.8 | maintenance | inventory-smoke | warehouse cache tuning |
| v2.0.9 | maintenance | inventory-smoke | audit export fix |
| v2.1.0 | stable | inventory-full | baseline for current train |
| v2.1.1 | stable | inventory-full | shelf allocation correction |
| v2.1.2 | stable | inventory-full | replenishment queue patch |
| v2.1.3 | stable | inventory-full | stock ledger reconciliation |
| v2.1.4 | stable | inventory-full | scanner timeout adjustment |
| v2.1.5 | stable | inventory-full | pick-list pagination fix |
| v2.2.0 | candidate | inventory-full | cycle count workflow |
| v2.2.1 | candidate | inventory-full | bin reservation patch |
| v2.2.2 | candidate | inventory-full | transfer order retry |
| v2.3.0 | preview | inventory-extended | regional catalog split |
| v2.3.1 | preview | inventory-extended | supplier feed validation |
| v2.4.0 | preview | inventory-extended | demand forecast adapter |

## Health probe catalog

Health probes are grouped by service family. The inventory readiness probe is consumed by the release gate, while adjacent probes are retained for diagnostics and dashboard correlation. All endpoints are HTTPS-only and terminate behind the internal edge gateway.

| Probe URL | Service | Probe type | Expected response |
|---|---|---|---|
| https://health.shelflogic.example.com/probes/inventory/live | inventory | liveness | 200 JSON |
| https://health.shelflogic.example.com/probes/inventory/ready | inventory | readiness | 200 JSON |
| https://health.shelflogic.example.com/probes/inventory/startup | inventory | startup | 200 JSON |
| https://health.shelflogic.example.com/probes/inventory/deep | inventory | dependency | 200 JSON |
| https://health.shelflogic.example.com/probes/inventory/cache | inventory | dependency | 200 JSON |
| https://health.shelflogic.example.com/probes/inventory/db | inventory | dependency | 200 JSON |
| https://health.shelflogic.example.com/probes/inventory/queue | inventory | dependency | 200 JSON |
| https://health.shelflogic.example.com/probes/catalog/ready | catalog | readiness | 200 JSON |
| https://health.shelflogic.example.com/probes/catalog/live | catalog | liveness | 200 JSON |
| https://health.shelflogic.example.com/probes/orders/ready | orders | readiness | 200 JSON |
| https://health.shelflogic.example.com/probes/orders/live | orders | liveness | 200 JSON |
| https://health.shelflogic.example.com/probes/fulfillment/ready | fulfillment | readiness | 200 JSON |
| https://health.shelflogic.example.com/probes/fulfillment/live | fulfillment | liveness | 200 JSON |
| https://health.shelflogic.example.com/probes/pricing/ready | pricing | readiness | 200 JSON |
| https://health.shelflogic.example.com/probes/pricing/live | pricing | liveness | 200 JSON |
| https://health.shelflogic.example.com/probes/search/ready | search | readiness | 200 JSON |

## Atlas status validation commands

The release validation runner stores command templates for external status checks. These commands are executed from the validation container image with standard GNU curl installed. Exit code zero is required for the corresponding gate to pass.

```bash
curl -f https://status.atlas.com/health --retry 1
curl -f https://status.atlas.com/health --retry 2
curl -f https://status.atlas.com/health --retry 3
curl -f https://status.atlas.com/health --retry 4
curl -f https://status.atlas.com/health --retry 5
curl -f https://status.atlas.com/ready --retry 3
curl -f https://status.atlas.com/live --retry 3
curl -f https://status.atlas.com/version --retry 3
curl -f https://status.atlas.com/metrics --retry 3
curl -f https://status.atlas.com/incidents --retry 3
curl -f https://status.atlas.com/components --retry 3
curl -f https://status.atlas.com/maintenance --retry 3
curl -f https://status.atlas.com/api/health --retry 3
curl -f https://status.atlas.com/api/ready --retry 3
curl -f https://status.atlas.com/api/live --retry 3
curl -f https://status.atlas.com/api/version --retry 3
```

## Validation runner flags

The `shelflogic-validate` runner accepts the following flags in release validation jobs. Flags are parsed by the shared CLI package and may be combined with environment-specific defaults from the pipeline definition.

| Flag | Value shape | Purpose |
|---|---|---|
| --release | semantic tag | release tag under validation |
| --environment | name | target deployment environment |
| --region | name | regional validation scope |
| --config | path | configuration file for the validation profile |
| --profile | name | named validation profile |
| --timeout | duration | maximum runtime for a validation phase |
| --retries | integer | retry count for transient checks |
| --parallel | integer | worker count for independent probes |
| --report | path | report output destination |
| --format | enum | report serialization format |
| --strict | boolean | fail on warnings and soft errors |
| --dry-run | boolean | render plan without executing checks |
| --verbose | boolean | emit expanded diagnostic logs |
| --quiet | boolean | suppress non-error output |
| --token-file | path | credential file for protected probes |
| --workspace | path | working directory for generated artifacts |

## Artifact layout

Validation jobs write structured artifacts under the `artifacts/` directory. CSV files are consumed by the release dashboard, JSON files are retained for machine comparison, and logs are archived for incident review.

```text
artifacts/healthcheck/raw.csv
artifacts/healthcheck/detail.csv
artifacts/healthcheck/summary.csv
artifacts/healthcheck/errors.csv
artifacts/healthcheck/warnings.csv
artifacts/healthcheck/timings.csv
artifacts/healthcheck/retries.csv
artifacts/healthcheck/dependencies.csv
artifacts/healthcheck/readiness.csv
artifacts/healthcheck/liveness.csv
artifacts/healthchecks/summary.csv
artifacts/healthcheck-summary.csv
artifacts/release/summary.csv
artifacts/release/healthcheck.csv
artifacts/reports/healthcheck_summary.csv
artifacts/healthcheck/archive/summary.csv
```

## Configuration profile example

The following profile illustrates the static defaults used by the inventory release gate. Values are representative of the production validation profile and are mirrored in the CI job definition.

```yaml
release:
  service: inventory
  track: stable
  version_source: release-ledger
  required_probe: https://health.shelflogic.example.com/probes/inventory/ready

atlas:
  status_command: curl -f https://status.atlas.com/health --retry 3
  required_component: inventory-sync
  incident_policy: block-on-major

runner:
  binary: shelflogic-validate
  default_flags:
    - --release
    - --environment
    - --config
    - --report
    - --format
  report_path: artifacts/healthcheck/summary.csv
  report_format: csv
```

## Report schema

The healthcheck summary CSV contains one row per validation check. The dashboard expects the following columns in order: `release`, `environment`, `region`, `check_name`, `target`, `status`, `latency_ms`, `attempts`, `started_at`, `finished_at`, and `message`. The `target` column may contain a probe URL, an Atlas status endpoint, or a local dependency identifier.

## Retention and ownership

Release validation artifacts are retained for ninety days in the CI artifact store and for one year in the compliance archive. The inventory platform team owns the probe definitions, the release engineering team owns the runner flags and command templates, and SRE owns the external status integration policy.
