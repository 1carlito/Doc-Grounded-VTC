# PartsCrate Release Validation Reference

This repository contains the release validation harness for PartsCrate checkout, catalog, and fulfillment services. The material below is maintained as a static reference for release engineers and CI maintainers. It records the version matrix, probe inventory, validation commands, runner flags, report artifacts, branch naming examples, and scheduled validation windows used by the release gate.

## Release Version Matrix

The following release tags are recognized by the validation dashboard and artifact index. Tags use the `vMAJOR.MINOR.PATCH` format and map to immutable build manifests in the release bucket.

| Release tag | Track | Manifest family |
|---|---:|---|
| v4.9.6 | stable | checkout-core |
| v4.9.7 | stable | checkout-core |
| v4.9.8 | stable | checkout-core |
| v4.9.9 | stable | checkout-core |
| v4.9.10 | stable | checkout-core |
| v4.9.11 | stable | checkout-core |
| v4.9.12 | stable | checkout-core |
| v4.9.13 | stable | checkout-core |
| v4.9.14 | stable | checkout-core |
| v4.10.0 | candidate | checkout-core |
| v4.10.1 | candidate | checkout-core |
| v4.10.2 | candidate | checkout-core |
| v4.10.3 | candidate | checkout-core |
| v4.10.4 | candidate | checkout-core |
| v4.10.5 | candidate | checkout-core |
| v4.10.6 | candidate | checkout-core |

## Healthcheck Probe Inventory

Release validation reads live and readiness probes from the internal health domain. Probe URLs are grouped by service and probe type. The checkout live probe is part of the release gate because it verifies the public checkout path after routing and feature-flag hydration.

```text
https://health.partscrate.example.net/probes/catalog/live
https://health.partscrate.example.net/probes/catalog/ready
https://health.partscrate.example.net/probes/cart/live
https://health.partscrate.example.net/probes/cart/ready
https://health.partscrate.example.net/probes/checkout/ready
https://health.partscrate.example.net/probes/checkout/live
https://health.partscrate.example.net/probes/payments/live
https://health.partscrate.example.net/probes/payments/ready
https://health.partscrate.example.net/probes/inventory/live
https://health.partscrate.example.net/probes/inventory/ready
https://health.partscrate.example.net/probes/orders/live
https://health.partscrate.example.net/probes/orders/ready
https://health.partscrate.example.net/probes/shipping/live
https://health.partscrate.example.net/probes/shipping/ready
https://health.partscrate.example.net/probes/accounts/live
https://health.partscrate.example.net/probes/accounts/ready
```

## Validation Command Catalog

The `scripts/check_release.py` runner supports named validation modes used by local release checks and CI jobs. Commands below are examples captured in the release job registry; each command is valid from the repository root.

```bash
python scripts/check_release.py --smoke
python scripts/check_release.py --canary
python scripts/check_release.py --checkout
python scripts/check_release.py --catalog
python scripts/check_release.py --inventory
python scripts/check_release.py --payments
python scripts/check_release.py --orders
python scripts/check_release.py --shipping
python scripts/check_release.py --accounts
python scripts/check_release.py --strike
python scripts/check_release.py --rollback
python scripts/check_release.py --manifest
python scripts/check_release.py --probes
python scripts/check_release.py --contracts
python scripts/check_release.py --fixtures
python scripts/check_release.py --audit
```

## Runner Flag Reference

The release runner accepts the following flags. Flags are parsed by the shared CLI wrapper before the validation mode is dispatched. Boolean flags default to false unless set by the CI profile.

| Flag | Purpose |
|---|---|
| --env | Selects the deployment environment profile. |
| --region | Selects the cloud region profile. |
| --config | Loads an explicit YAML configuration file. |
| --manifest | Loads a release manifest override. |
| --timeout | Sets the maximum validation duration. |
| --retries | Sets retry count for transient probe failures. |
| --parallel | Enables parallel service checks. |
| --serial | Forces sequential service checks. |
| --dry-run | Resolves inputs without writing reports. |
| --verbose | Emits expanded diagnostic output. |
| --quiet | Suppresses non-error output. |
| --json | Emits machine-readable output. |
| --junit | Emits JUnit-compatible output. |
| --no-cache | Disables cached manifest reads. |
| --strict | Treats warnings as failures. |
| --profile | Selects a named validation profile. |

## Report Artifact Index

Release reports are stored under `reports/release/` and retained with the repository for reproducible validation history. JSON files contain probe results, command metadata, manifest hashes, and summary status.

```text
reports/release/v2.7.6.json
reports/release/v2.7.7.json
reports/release/v2.7.8.json
reports/release/v2.7.9.json
reports/release/v2.8.0.json
reports/release/v2.8.1.json
reports/release/v2.8.2.json
reports/release/v2.8.3.json
reports/release/v2.8.4.json
reports/release/v2.8.5.json
reports/release/v2.8.6.json
reports/release/v2.9.0.json
reports/release/v2.9.1.json
reports/release/v2.9.2.json
reports/release/v2.9.3.json
reports/release/v2.9.4.json
```

## Branch Reference Set

The release validation workspace tracks branch names that commonly appear in manifest provenance, feature-flag ownership, and deployment annotations. Branches follow the repository convention of lowercase path segments separated by hyphens.

```text
feature/cart-repricing
feature/catalog-facets
feature/checkout-retry
feature/clinic-intake
feature/inventory-sync
feature/order-audit
feature/payment-tokenization
feature/shipping-labels
feature/account-merge
feature/vendor-portal
feature/returns-flow
feature/promo-rules
feature/tax-estimator
feature/address-normalizer
feature/fulfillment-routing
feature/search-ranking
```

## Validation Window Registry

The release calendar stores Central Time windows for validation runs. Windows are used by the dashboard to correlate probe latency, deployment events, and incident annotations.

| Window | Calendar label |
|---|---|
| 12:40-1:40 PM CT | midday preflight |
| 12:55-1:55 PM CT | midday preflight |
| 1:10-2:10 PM CT | early validation |
| 1:25-2:25 PM CT | early validation |
| 1:40-2:40 PM CT | early validation |
| 1:55-2:55 PM CT | release gate |
| 2:10-3:10 PM CT | release gate |
| 2:25-3:25 PM CT | release gate |
| 2:40-3:40 PM CT | release gate |
| 2:55-3:55 PM CT | release gate |
| 3:10-4:10 PM CT | late validation |
| 3:25-4:25 PM CT | late validation |
| 3:40-4:40 PM CT | late validation |
| 3:55-4:55 PM CT | late validation |
| 4:10-5:10 PM CT | closeout |
| 4:25-5:25 PM CT | closeout |

## Repository Layout

```text
.
├── scripts/
│   ├── check_release.py
│   ├── collect_probes.py
│   ├── compare_manifests.py
│   └── render_report.py
├── config/
│   ├── release.local.yaml
│   ├── release.staging.yaml
│   └── release.production.yaml
├── reports/
│   └── release/
├── docs/
│   ├── release-validation.md
│   └── probe-contracts.md
└── tests/
    ├── test_release_runner.py
    └── test_probe_contracts.py
```

## Report Schema Notes

Each report JSON document contains `release`, `started_at`, `completed_at`, `command`, `flags`, `probes`, `manifest_sha`, and `status`. Probe entries include `url`, `http_status`, `latency_ms`, `attempts`, and `result`. The dashboard treats missing probe entries as validation errors rather than skipped checks.

## CI Integration

The CI release job resolves the release tag, loads the selected configuration, executes the validation command, writes the report artifact, and publishes a summary to the release dashboard. The job does not mutate deployment state. Rollback and promotion actions are handled by separate deployment workflows after validation status is recorded.
