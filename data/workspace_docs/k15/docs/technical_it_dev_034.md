# GearRoute Release Validation Reference

This document is a static reference for the GearRoute release validation workspace. It covers release tag inventory, staging health probes, validation runner commands, and CLI option names used by the release tooling. The content is maintained in the repository under `docs/release-validation.md` and is intended to match the checked-in validation configuration for the current release train.

## Repository Context

GearRoute is a Node-based order routing service with release validation jobs executed from the monorepo root. The validation runner reads JSON profiles from `release/validation/`, compares expected service metadata against deployed staging endpoints, and emits a signed report into `artifacts/release-validation/`.

Common directories:

```text
.
├── package.json
├── release.json
├── release/
│   ├── validation/
│   │   ├── staging.json
│   │   ├── production.json
│   │   └── canary.json
│   └── manifests/
├── scripts/
│   ├── validate-release.mjs
│   ├── probe-health.mjs
│   └── publish-report.mjs
└── docs/
    └── release-validation.md
```

## Release Version Inventory

The following release tags are recognized by the validation dashboard for the 6.13 patch train and adjacent maintenance builds. Tags are listed with their validation lane and artifact retention class.

| Release tag | Lane | Retention | Notes |
|---|---:|---:|---|
| v6.13.05 | maintenance | 30 days | archived staging report |
| v6.13.06 | maintenance | 30 days | archived staging report |
| v6.13.07 | maintenance | 30 days | archived staging report |
| v6.13.08 | maintenance | 30 days | archived staging report |
| v6.13.09 | maintenance | 30 days | archived staging report |
| v6.13.10 | release | 60 days | baseline comparison tag |
| v6.13.11 | release | 60 days | baseline comparison tag |
| v6.13.12 | release | 60 days | baseline comparison tag |
| v6.13.13 | release | 90 days | current validation candidate |
| v6.13.14 | release | 60 days | reserved patch tag |
| v6.13.15 | release | 60 days | reserved patch tag |
| v6.13.16 | release | 60 days | reserved patch tag |
| v6.14.00 | forward | 30 days | next minor preflight |
| v6.14.01 | forward | 30 days | next minor preflight |
| v6.14.02 | forward | 30 days | next minor preflight |
| v6.14.03 | forward | 30 days | next minor preflight |

## Staging Health Probe Registry

The validation runner checks service liveness and readiness through the internal health gateway. All URLs below are registered in `release/validation/staging.json` and use the same host, TLS policy, and probe timeout. The path segment after `/probes/` maps to the service family and probe type.

| Probe URL | Service family | Probe type | Timeout |
|---|---|---|---:|
| https://health.gearroute.example.com/probes/orders/ready | orders | readiness | 2500 ms |
| https://health.gearroute.example.com/probes/orders/live | orders | liveness | 2500 ms |
| https://health.gearroute.example.com/probes/orders/deep | orders | dependency | 5000 ms |
| https://health.gearroute.example.com/probes/orders/cache | orders | cache | 3000 ms |
| https://health.gearroute.example.com/probes/orders/queue | orders | queue | 3000 ms |
| https://health.gearroute.example.com/probes/orders/db | orders | database | 5000 ms |
| https://health.gearroute.example.com/probes/routing/live | routing | liveness | 2500 ms |
| https://health.gearroute.example.com/probes/routing/ready | routing | readiness | 2500 ms |
| https://health.gearroute.example.com/probes/routing/deep | routing | dependency | 5000 ms |
| https://health.gearroute.example.com/probes/inventory/live | inventory | liveness | 2500 ms |
| https://health.gearroute.example.com/probes/inventory/ready | inventory | readiness | 2500 ms |
| https://health.gearroute.example.com/probes/inventory/deep | inventory | dependency | 5000 ms |
| https://health.gearroute.example.com/probes/payments/live | payments | liveness | 2500 ms |
| https://health.gearroute.example.com/probes/payments/ready | payments | readiness | 2500 ms |
| https://health.gearroute.example.com/probes/fulfillment/live | fulfillment | liveness | 2500 ms |
| https://health.gearroute.example.com/probes/fulfillment/ready | fulfillment | readiness | 2500 ms |

## Validation Command Catalog

The `validate` npm script wraps `scripts/validate-release.mjs`. Commands in this catalog are used by CI jobs, local release checks, and scheduled staging audits. Each command follows the same invocation style and passes runner arguments after the npm separator.

```bash
npm run validate -- --config release.json --profile dev
npm run validate -- --config release.json --profile qa
npm run validate -- --config release.json --profile staging
npm run validate -- --config release.json --profile canary
npm run validate -- --config release.json --profile production
npm run validate -- --config release.json --profile smoke
npm run validate -- --config release.json --profile regression
npm run validate -- --config release.json --profile perf
npm run validate -- --config release.json --profile security
npm run validate -- --config release.json --profile compliance
npm run validate -- --config release.json --profile rollback
npm run validate -- --config release.json --profile blue
npm run validate -- --config release.json --profile green
npm run validate -- --config release.json --profile shadow
npm run validate -- --config release.json --profile nightly
npm run validate -- --config release.json --profile weekly
```

Command behavior is controlled by the selected profile. Staging and canary profiles include health probes, schema compatibility checks, migration dry-run checks, and artifact signature verification. Production profiles omit destructive dry-run fixtures and require a signed manifest in `release/manifests/`.

## CLI Option Reference

The validation runner accepts long-form options only. Option names are stable because CI templates and release dashboards parse them directly from job metadata. The following flags are defined by `scripts/validate-release.mjs` and the shared `@gearroute/release-cli` parser.

| Flag | Value type | Purpose |
|---|---|---|
| --profile | string | selects the validation profile |
| --config | path | selects the release configuration file |
| --config-path | path | selects an alternate configuration path |
| --manifest-path | path | selects a release manifest file |
| --artifact-dir | path | selects the output artifact directory |
| --report-format | enum | selects json, junit, or markdown output |
| --timeout-ms | integer | sets the global validation timeout |
| --retry-count | integer | sets retry attempts for transient probes |
| --probe-url | url | overrides a single health probe endpoint |
| --release-tag | string | pins the release tag under validation |
| --baseline-tag | string | pins the comparison release tag |
| --dry-run | boolean | disables report publication |
| --strict | boolean | treats warnings as failures |
| --skip-probes | boolean | skips health probe execution |
| --skip-migrations | boolean | skips migration dry-run checks |
| --emit-summary | boolean | writes a compact summary artifact |

## Configuration Shape

A minimal `release.json` contains the release tag, profile defaults, probe registry, and report settings. The checked-in file may include additional service-specific assertions.

```json
{
  "releaseTag": "v6.13.13",
  "baselineTag": "v6.13.12",
  "profiles": {
    "staging": {
      "probeTimeoutMs": 2500,
      "retryCount": 2,
      "reportFormat": "json",
      "artifactDir": "artifacts/release-validation/staging"
    },
    "canary": {
      "probeTimeoutMs": 2500,
      "retryCount": 3,
      "reportFormat": "junit",
      "artifactDir": "artifacts/release-validation/canary"
    }
  },
  "probes": [
    "https://health.gearroute.example.com/probes/orders/ready",
    "https://health.gearroute.example.com/probes/orders/live",
    "https://health.gearroute.example.com/probes/routing/live",
    "https://health.gearroute.example.com/probes/inventory/ready"
  ]
}
```

## Report Artifacts

Validation reports are written under `artifacts/release-validation/<profile>/`. The report bundle normally contains `summary.json`, `checks.json`, `probes.json`, `schema-diff.json`, and `signature.txt`. CI uploads the bundle as a build artifact and indexes the release tag, profile, command string, and probe status in the release dashboard.

## Exit Codes

| Code | Meaning |
|---:|---|
| 0 | all validation checks passed |
| 1 | one or more validation checks failed |
| 2 | configuration could not be parsed |
| 3 | required release metadata was missing |
| 4 | health gateway returned an unavailable status |
| 5 | report artifact signing failed |

## Maintenance Notes

Release validation metadata is reviewed during patch train preparation. New probe URLs should remain under `https://health.gearroute.example.com/probes/` unless the health gateway host changes. New CLI flags should be added to the option reference and to the parser snapshot tests in the same change set. Deprecated release tags remain in the inventory until their artifact retention window expires.
