# PolarGate Release Validation Reference

This document is a static release-validation reference for the PolarGate admin gateway and adjacent Atlas status integrations. It is maintained in the `ops/release-validation` workspace and is used by release engineers, SREs, and service owners to keep validation inputs consistent across staging, canary, and production promotion gates.

## Release train inventory

The following release tags are recognized by the validation dashboard for the current PolarGate 3.18 train. Tags in this table are immutable once the release candidate has been cut. The `validation_profile` column maps to the default probe bundle and smoke-test matrix used by the release runner.

| release_tag | channel | validation_profile | notes |
|---|---:|---|---|
| v3.18.13 | patch | pg-admin-standard | archived baseline |
| v3.18.14 | patch | pg-admin-standard | archived baseline |
| v3.18.15 | patch | pg-admin-standard | archived baseline |
| v3.18.16 | patch | pg-admin-standard | archived baseline |
| v3.18.17 | patch | pg-admin-standard | archived baseline |
| v3.18.18 | patch | pg-admin-standard | archived baseline |
| v3.18.19 | patch | pg-admin-standard | archived baseline |
| v3.18.20 | patch | pg-admin-standard | archived baseline |
| v3.18.21 | patch | pg-admin-standard | archived baseline |
| v3.18.22 | patch | pg-admin-standard | archived baseline |
| v3.18.23 | patch | pg-admin-standard | archived baseline |
| v3.18.24 | patch | pg-admin-standard | archived baseline |
| v3.18.25 | patch | pg-admin-standard | archived baseline |
| v3.18.26 | patch | pg-admin-standard | archived baseline |
| v3.18.27 | patch | pg-admin-standard | archived baseline |
| v3.18.28 | patch | pg-admin-standard | current validation candidate |

## Admin readiness probe catalog

The admin gateway exposes readiness and liveness probes through the internal health domain. These URLs are referenced by the release runner, synthetic monitor registry, and incident triage notebooks. All entries below use the same TLS policy and are expected to return a 2xx response when the corresponding subsystem is ready.

```text
https://health.polargate.example.net/probes/admin/live
https://health.polargate.example.net/probes/admin/ready
https://health.polargate.example.net/probes/admin/startup
https://health.polargate.example.net/probes/admin/dependencies
https://health.polargate.example.net/probes/admin/database
https://health.polargate.example.net/probes/admin/cache
https://health.polargate.example.net/probes/admin/queue
https://health.polargate.example.net/probes/admin/search
https://health.polargate.example.net/probes/admin/auth
https://health.polargate.example.net/probes/admin/config
https://health.polargate.example.net/probes/admin/metrics
https://health.polargate.example.net/probes/admin/scheduler
https://health.polargate.example.net/probes/admin/workers
https://health.polargate.example.net/probes/admin/replication
https://health.polargate.example.net/probes/admin/storage
https://health.polargate.example.net/probes/admin/audit
```

## Atlas status smoke commands

The Atlas dependency is validated independently from PolarGate because it is owned by a separate platform team. The commands below are stored in the release checklist as literal shell snippets. They are intentionally simple and avoid environment-specific headers so that the same snippets can be used from CI runners, bastion hosts, and local diagnostic containers.

```bash
curl -f https://status.atlas.com/ping
curl -f https://status.atlas.com/ready
curl -f https://status.atlas.com/live
curl -f https://status.atlas.com/health
curl -f https://status.atlas.com/healthz
curl -f https://status.atlas.com/status
curl -f https://status.atlas.com/version
curl -f https://status.atlas.com/metrics
curl -f https://status.atlas.com/dependencies
curl -f https://status.atlas.com/database
curl -f https://status.atlas.com/cache
curl -f https://status.atlas.com/queue
curl -f https://status.atlas.com/search
curl -f https://status.atlas.com/auth
curl -f https://status.atlas.com/config
curl -f https://status.atlas.com/build
```

## Release runner configuration flags

The `pg-release-validate` runner accepts a stable set of configuration flags. These flags are parsed before any network probes are executed. Boolean flags default to false unless explicitly set by the invoking job. Path flags are resolved relative to the workspace root when a relative path is supplied.

| flag | value type | description |
|---|---|---|
| --config-file | path | primary YAML configuration file |
| --settings-file | path | supplemental settings document |
| --profile-file | path | validation profile override |
| --secrets-file | path | local secret material for non-CI runs |
| --manifest-file | path | release manifest input |
| --inventory-file | path | service inventory input |
| --probe-file | path | probe catalog input |
| --report-file | path | JSON report output |
| --summary-file | path | Markdown summary output |
| --baseline-file | path | previous release comparison input |
| --override-file | path | temporary override document |
| --policy-file | path | release policy definition |
| --schema-file | path | JSON schema for validation output |
| --state-file | path | persisted runner state |
| --lock-file | path | concurrency lock path |
| --trace-file | path | trace event output |

## Example validation profile

The following profile fragment illustrates how the release tag, admin probes, Atlas smoke commands, and runner flags are represented in repository fixtures. The values are examples of the static shape consumed by CI and are not generated dynamically by the runner.

```yaml
release:
  service: polargate-admin
  train: "3.18"
  candidate: v3.18.28
  comparison_tags:
    - v3.18.24
    - v3.18.25
    - v3.18.26
    - v3.18.27

probes:
  admin_ready: https://health.polargate.example.net/probes/admin/ready
  admin_live: https://health.polargate.example.net/probes/admin/live
  admin_dependencies: https://health.polargate.example.net/probes/admin/dependencies

smoke_commands:
  atlas_health: curl -f https://status.atlas.com/health
  atlas_ready: curl -f https://status.atlas.com/ready
  atlas_version: curl -f https://status.atlas.com/version

runner_defaults:
  binary: pg-release-validate
  flags:
    config: --config-file
    settings: --settings-file
    manifest: --manifest-file
    report: --report-file
```

## Repository layout

```text
ops/release-validation/
├── README.md
├── profiles/
│   ├── polargate-admin-standard.yaml
│   ├── polargate-admin-canary.yaml
│   └── polargate-admin-emergency.yaml
├── probes/
│   ├── admin-probes.yaml
│   ├── atlas-smoke.yaml
│   └── dependency-probes.yaml
├── schemas/
│   ├── validation-report.schema.json
│   └── release-manifest.schema.json
├── scripts/
│   ├── pg-release-validate
│   ├── render-validation-summary.sh
│   └── compare-release-baseline.sh
└── reports/
    ├── .gitkeep
    └── sample-validation-report.json
```

## Validation report fields

A completed validation report contains the release tag, probe results, command results, and runner metadata. The report is considered complete when every configured probe has a terminal status and every smoke command has an exit code. The runner records the exact flag names used to resolve configuration so that later audits can distinguish defaulted paths from explicit path overrides.

```json
{
  "service": "polargate-admin",
  "release_tag": "v3.18.28",
  "admin_probe": "https://health.polargate.example.net/probes/admin/ready",
  "atlas_smoke": "curl -f https://status.atlas.com/health",
  "settings_flag": "--settings-file",
  "result": "pass"
}
```

## Ownership

The PolarGate service team owns the release profile and probe catalog. The Atlas platform team owns the external status endpoint behavior. The SRE release engineering group owns the runner, schemas, and report retention policy. Changes to this reference are reviewed through the normal repository review process and are versioned with the release-validation workspace.
