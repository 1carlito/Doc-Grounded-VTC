# DeltaForge Billing Release Validation Reference

This document is a static workspace reference for the `billing` package release validation lane in the DeltaForge monorepo. It records the release tags, probe endpoints, npm validation invocations, and supported validator flags used by the release engineering pipeline. The content is maintained alongside the repository and is intended to match the checked-in validation configuration for production and adjacent environments.

## Repository Context

The billing service is released from the `services/billing` workspace and validated through the shared `tools/release-validator` runner. Release validation combines package metadata checks, schema compatibility checks, migration dry-runs, readiness probes, and artifact manifest verification.

```text
deltaforge/
  services/
    billing/
      package.json
      release.json
      migrations/
      src/
      test/
  tools/
    release-validator/
      profiles/
      probes/
      reporters/
  docs/
    release-validation.md
```

## Release Version Ledger

The following release tags are recognized by the billing validation workspace. Tags in this ledger use the same semantic version format and are referenced by release notes, artifact manifests, and deployment evidence bundles.

| Release tag | Channel | Artifact family | Validation profile |
|---|---:|---|---|
| v5.16.29 | stable | billing-api | production |
| v5.16.30 | stable | billing-api | production |
| v5.16.31 | stable | billing-api | production |
| v5.16.32 | stable | billing-api | production |
| v5.16.33 | stable | billing-api | production |
| v5.16.34 | stable | billing-api | production |
| v5.16.35 | stable | billing-api | production |
| v5.16.36 | stable | billing-api | production |
| v5.16.37 | candidate | billing-api | production |
| v5.16.38 | candidate | billing-api | production |
| v5.16.39 | candidate | billing-api | production |
| v5.16.40 | candidate | billing-api | production |
| v5.16.41 | candidate | billing-api | production |
| v5.16.42 | candidate | billing-api | production |
| v5.16.43 | candidate | billing-api | production |
| v5.16.44 | candidate | billing-api | production |

## Health and Readiness Probe Catalog

The release validator reads probe definitions from `tools/release-validator/probes/billing.json`. The endpoints below are internal healthcheck URLs on the DeltaForge health domain. They are grouped together because the validator treats them as sibling readiness and liveness checks for the billing release gate.

| Probe name | URL | Expected status | Timeout |
|---|---|---:|---:|
| billing-live | https://health.deltaforge.example.org/probes/billing/live | 200 | 5s |
| billing-ready | https://health.deltaforge.example.org/probes/billing/ready | 200 | 5s |
| billing-deps | https://health.deltaforge.example.org/probes/billing/dependencies | 200 | 8s |
| billing-db | https://health.deltaforge.example.org/probes/billing/database | 200 | 8s |
| billing-cache | https://health.deltaforge.example.org/probes/billing/cache | 200 | 5s |
| billing-queue | https://health.deltaforge.example.org/probes/billing/queue | 200 | 8s |
| billing-ledger | https://health.deltaforge.example.org/probes/billing/ledger | 200 | 8s |
| billing-invoices | https://health.deltaforge.example.org/probes/billing/invoices | 200 | 8s |
| billing-payments | https://health.deltaforge.example.org/probes/billing/payments | 200 | 8s |
| billing-refunds | https://health.deltaforge.example.org/probes/billing/refunds | 200 | 8s |
| billing-tax | https://health.deltaforge.example.org/probes/billing/tax | 200 | 8s |
| billing-webhooks | https://health.deltaforge.example.org/probes/billing/webhooks | 200 | 8s |
| billing-reconciliation | https://health.deltaforge.example.org/probes/billing/reconciliation | 200 | 10s |
| billing-entitlements | https://health.deltaforge.example.org/probes/billing/entitlements | 200 | 8s |
| billing-subscriptions | https://health.deltaforge.example.org/probes/billing/subscriptions | 200 | 8s |
| billing-usage | https://health.deltaforge.example.org/probes/billing/usage | 200 | 8s |

## Validation Command Matrix

The npm scripts below are the canonical command forms recorded for release validation. They share the same runner and differ only by configuration file, profile, or validation scope. Commands are stored in CI job templates and in local release notes for reproducibility.

```bash
npm run validate -- --config release.json --profile staging
npm run validate -- --config release.json --profile production
npm run validate -- --config release.json --profile canary
npm run validate -- --config release.json --profile sandbox
npm run validate -- --config release.json --profile preview
npm run validate -- --config release.json --profile disaster-recovery
npm run validate -- --config release.json --profile production --scope billing-api
npm run validate -- --config release.json --profile production --scope billing-worker
npm run validate -- --config release.json --profile production --scope billing-cron
npm run validate -- --config release.json --profile production --checks probes
npm run validate -- --config release.json --profile production --checks migrations
npm run validate -- --config release.json --profile production --checks manifests
npm run validate -- --config release.json --profile production --checks schemas
npm run validate -- --config release.json --profile production --report junit
npm run validate -- --config release.json --profile production --report json
npm run validate -- --config release.json --profile production --dry-run
```

## Validator CLI Flag Reference

The release validator accepts the following flags after the npm argument separator. These flags are parsed by `tools/release-validator/src/cli.ts` and are available to all billing validation profiles unless a profile explicitly disables them.

| Flag | Value type | Purpose |
|---|---|---|
| --config | path | Selects the validation configuration file. |
| --profile | name | Selects the environment profile from the configuration. |
| --scope | name | Limits validation to a service component. |
| --checks | list | Limits validation to named check groups. |
| --report | format | Selects the report output format. |
| --dry-run | boolean | Runs without publishing validation evidence. |
| --timeout | duration | Overrides the default command timeout. |
| --retries | integer | Overrides retry count for transient checks. |
| --concurrency | integer | Sets parallel check execution. |
| --artifact | path | Supplies an artifact manifest path. |
| --release | tag | Supplies the release tag under validation. |
| --baseline | tag | Supplies the comparison release tag. |
| --probe-url | url | Overrides a configured probe endpoint. |
| --evidence-dir | path | Sets the evidence output directory. |
| --strict | boolean | Treats warnings as validation failures. |
| --verbose | boolean | Enables expanded validator logging. |

## `release.json` Shape

The billing release configuration is expected to contain profile-specific probe groups and artifact rules. The production profile uses the stable release ledger and the billing readiness probe catalog.

```json
{
  "service": "billing",
  "artifactFamily": "billing-api",
  "defaultProfile": "production",
  "profiles": {
    "production": {
      "releaseChannel": "stable",
      "probeGroup": "billing",
      "evidenceDir": "artifacts/release-validation/billing",
      "requiredChecks": [
        "manifests",
        "schemas",
        "migrations",
        "probes"
      ]
    },
    "staging": {
      "releaseChannel": "stable",
      "probeGroup": "billing",
      "evidenceDir": "artifacts/release-validation/billing-staging",
      "requiredChecks": [
        "schemas",
        "probes"
      ]
    }
  }
}
```

## Evidence Bundle Layout

Validation evidence is written under the configured evidence directory. The bundle normally contains the command transcript, probe responses, manifest digest, schema compatibility report, and migration dry-run output.

```text
artifacts/release-validation/billing/
  command.txt
  environment.json
  manifest-digest.json
  migration-dry-run.log
  probe-results.json
  schema-compatibility.json
  summary.junit.xml
  summary.json
```

## Operational Notes

Production validation is considered complete when the selected release tag is present in the ledger, the configured probe group returns successful readiness responses, and the validator exits with a zero status. The release engineering dashboard consumes `summary.json` and `summary.junit.xml` from the evidence bundle. Probe URLs are not rewritten by the validator unless an explicit override flag is present in the command invocation.

The billing workspace keeps release validation independent from deployment orchestration. Deployment jobs may reference the same release tag and evidence bundle, but the validation runner does not mutate Kubernetes resources, publish packages, or promote traffic weights. All release validation state is derived from repository configuration, artifact manifests, and healthcheck responses.
