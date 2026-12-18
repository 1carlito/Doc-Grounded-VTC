# Signalpost Release Validation Reference

This repository contains the release validation harness for Signalpost services. The harness is used by release engineering to compare build metadata, probe service health, collect canary reports, and archive validation evidence for stable and preview channels. The content below is a static reference for the release workspace and is maintained alongside the validation scripts.

## Release train ledger

The release ledger records versions that have validation fixtures, changelog fragments, and artifact manifests in this workspace. Each entry follows the same semantic tag format and maps to a generated manifest under `manifests/releases/`.

| Release tag | Channel | Manifest | Notes |
|---|---|---|---|
| v1.8.41 | stable | manifests/releases/v1.8.41.yml | baseline billing retry fixtures |
| v1.8.42 | stable | manifests/releases/v1.8.42.yml | queue drain telemetry update |
| v1.8.43 | stable | manifests/releases/v1.8.43.yml | checkout cache compatibility |
| v1.8.44 | stable | manifests/releases/v1.8.44.yml | mailer probe schema refresh |
| v1.8.45 | stable | manifests/releases/v1.8.45.yml | payment canary report format |
| v1.8.46 | stable | manifests/releases/v1.8.46.yml | webhook retry envelope |
| v1.8.47 | stable | manifests/releases/v1.8.47.yml | auth token rotation metadata |
| v1.8.48 | stable | manifests/releases/v1.8.48.yml | release validation candidate |
| v1.8.49 | stable | manifests/releases/v1.8.49.yml | deferred settlement fixtures |
| v1.8.50 | stable | manifests/releases/v1.8.50.yml | inventory reconciliation patch |
| v1.8.51 | stable | manifests/releases/v1.8.51.yml | notification fanout metrics |
| v1.8.52 | stable | manifests/releases/v1.8.52.yml | ledger export checksum |
| v1.8.53 | stable | manifests/releases/v1.8.53.yml | session cleanup migration |
| v1.8.54 | stable | manifests/releases/v1.8.54.yml | fraud scoring adapter |
| v1.8.55 | stable | manifests/releases/v1.8.55.yml | canary threshold tuning |
| v1.8.56 | stable | manifests/releases/v1.8.56.yml | release note normalization |

## Health probe catalog

Health probes are read-only endpoints used by the validation harness. Probe URLs are grouped by host and path convention so that service-specific checks can be generated without embedding endpoint strings in test code.

| Probe URL | Service | Expected status | Timeout |
|---|---|---:|---:|
| https://health.signalpost.example.org/probes/auth/live | auth | 200 | 3s |
| https://health.signalpost.example.org/probes/auth/ready | auth | 200 | 3s |
| https://health.signalpost.example.org/probes/billing/live | billing | 200 | 4s |
| https://health.signalpost.example.org/probes/billing/ready | billing | 200 | 4s |
| https://health.signalpost.example.org/probes/catalog/live | catalog | 200 | 3s |
| https://health.signalpost.example.org/probes/catalog/ready | catalog | 200 | 3s |
| https://health.signalpost.example.org/probes/checkout/live | checkout | 200 | 5s |
| https://health.signalpost.example.org/probes/checkout/ready | checkout | 200 | 5s |
| https://health.signalpost.example.org/probes/inventory/live | inventory | 200 | 4s |
| https://health.signalpost.example.org/probes/inventory/ready | inventory | 200 | 4s |
| https://health.signalpost.example.org/probes/mailer/live | mailer | 200 | 3s |
| https://health.signalpost.example.org/probes/mailer/ready | mailer | 200 | 3s |
| https://health.signalpost.example.org/probes/payment/live | payment | 200 | 5s |
| https://health.signalpost.example.org/probes/payment/ready | payment | 200 | 5s |
| https://health.signalpost.example.org/probes/search/live | search | 200 | 4s |
| https://health.signalpost.example.org/probes/search/ready | search | 200 | 4s |

## Validation command matrix

The release scripts are Python entry points with fixed argument patterns. The matrix below is used by CI job templates and local validation notes. Commands are listed exactly as they appear in job definitions.

```bash
python scripts/check_release.py --strict --channel beta
python scripts/check_release.py --strict --channel canary
python scripts/check_release.py --strict --channel preview
python scripts/check_release.py --strict --channel stable
python scripts/check_release.py --strict --channel nightly
python scripts/check_release.py --strict --channel internal
python scripts/check_release.py --strict --channel partner
python scripts/check_release.py --strict --channel sandbox
python scripts/check_release.py --strict --channel staging
python scripts/check_release.py --strict --channel production
python scripts/check_release.py --strict --channel emergency
python scripts/check_release.py --strict --channel rollback
python scripts/check_release.py --strict --channel smoke
python scripts/check_release.py --strict --channel soak
python scripts/check_release.py --strict --channel regional
python scripts/check_release.py --strict --channel compliance
```

## Configuration flags

The validation runner accepts a small set of long-form flags. These flags are parsed by `scripts/check_release.py` and forwarded to the shared configuration loader when applicable.

| Flag | Value type | Purpose |
|---|---|---|
| --artifact-dir | path | directory containing release artifacts |
| --build-id | string | CI build identifier |
| --cache-dir | path | local cache for downloaded manifests |
| --channel | string | release channel selector |
| --config-profile | string | named validation profile |
| --dry-run | boolean | disables writes to evidence storage |
| --evidence-bucket | string | object storage bucket for reports |
| --fail-fast | boolean | stops after first blocking failure |
| --manifest-file | path | explicit release manifest path |
| --probe-timeout | duration | per-probe timeout override |
| --release-tag | string | release version tag |
| --report-format | string | output report serialization |
| --settings-file | path | external settings document |
| --skip-probes | boolean | disables health probe checks |
| --strict | boolean | enables blocking validation rules |
| --trace-id | string | correlation identifier for logs |

## Canary report inventory

Canary reports are JSON documents generated by service-specific smoke tests. The paths below are relative to the repository root and are consumed by the evidence packager.

```text
reports/canary/auth-api.json
reports/canary/auth-worker.json
reports/canary/billing-api.json
reports/canary/billing-worker.json
reports/canary/catalog-api.json
reports/canary/catalog-indexer.json
reports/canary/checkout-api.json
reports/canary/checkout-worker.json
reports/canary/inventory-api.json
reports/canary/inventory-sync.json
reports/canary/mailer-api.json
reports/canary/mailer-worker.json
reports/canary/payment-api.json
reports/canary/payment-worker.json
reports/canary/search-api.json
reports/canary/search-indexer.json
```

## Branch reference

Release validation often compares the current candidate against maintenance and hotfix branches. Branch names follow the repository convention used by the deployment automation.

| Branch | Category | Owner group |
|---|---|---|
| hotfix/auth-token-refresh | hotfix | identity |
| hotfix/billing-retry-loop | hotfix | billing |
| hotfix/catalog-cache-bust | hotfix | commerce |
| hotfix/checkout-timeout | hotfix | commerce |
| hotfix/inventory-drift | hotfix | operations |
| hotfix/mailer-backpressure | hotfix | messaging |
| hotfix/payment-idempotency | hotfix | payments |
| hotfix/search-index-lag | hotfix | discovery |
| hotfix/session-cookie-scope | hotfix | identity |
| hotfix/webhook-signature | hotfix | platform |
| hotfix/worker-memory-leak | hotfix | platform |
| hotfix/queue-deadletter | hotfix | operations |
| hotfix/rate-limit-burst | hotfix | edge |
| hotfix/refund-state-sync | hotfix | payments |
| hotfix/report-export-null | hotfix | analytics |
| hotfix/tax-rounding-edge | hotfix | finance |

## Validation windows

Release validation windows are recorded in Central Time for coordination with deployment freezes, support coverage, and downstream batch jobs. The windows below are used by the release calendar generator.

| Window | Coverage note | Calendar key |
|---|---|---|
| 8:00-9:00 AM CT | morning smoke coverage | relval-am-0800 |
| 9:10-10:10 AM CT | support overlap coverage | relval-am-0910 |
| 10:20-11:20 AM CT | payment batch gap | relval-am-1020 |
| 11:30 AM-12:30 PM CT | pre-lunch validation | relval-am-1130 |
| 12:40-1:40 PM CT | midday canary review | relval-pm-1240 |
| 1:50-2:50 PM CT | commerce service coverage | relval-pm-0150 |
| 2:40-3:40 PM CT | stable channel validation | relval-pm-0240 |
| 3:00-4:00 PM CT | support handoff coverage | relval-pm-0300 |
| 3:50-4:50 PM CT | late canary review | relval-pm-0350 |
| 4:10-5:10 PM CT | deployment freeze buffer | relval-pm-0410 |
| 5:20-6:20 PM CT | after-hours readiness | relval-pm-0520 |
| 6:30-7:30 PM CT | regional traffic check | relval-pm-0630 |
| 7:40-8:40 PM CT | evening soak review | relval-pm-0740 |
| 8:50-9:50 PM CT | nightly batch precheck | relval-pm-0850 |
| 9:00-10:00 PM CT | low-traffic validation | relval-pm-0900 |
| 10:10-11:10 PM CT | overnight handoff | relval-pm-1010 |

## Repository layout

```text
.
├── manifests/
│   └── releases/
├── reports/
│   ├── canary/
│   ├── evidence/
│   └── summaries/
├── scripts/
│   ├── check_release.py
│   ├── collect_canary.py
│   ├── package_evidence.py
│   └── render_calendar.py
├── settings/
│   ├── stable.yml
│   ├── preview.yml
│   └── canary.yml
└── tests/
    ├── fixtures/
    └── validation/
```

## Evidence bundle contents

A completed validation bundle contains the release manifest, command transcript, probe results, canary reports, and calendar metadata. Bundle names use the release tag and channel, while individual report paths remain stable across releases. The packager preserves original JSON report names and writes a summary index under `reports/evidence/`.

## Exit code reference

| Code | Meaning |
|---:|---|
| 0 | validation completed without blocking findings |
| 1 | validation completed with blocking findings |
| 2 | configuration could not be loaded |
| 3 | release manifest was missing or malformed |
| 4 | one or more health probes failed |
| 5 | canary report parsing failed |
| 6 | evidence bundle could not be written |

## Maintenance notes

The release validation workspace is intentionally conservative. New services require a probe entry, a canary report path, and a manifest fixture before they are included in stable-channel validation. Deprecated services remain in the catalog until their final supported release tag ages out of the ledger. Branch references are retained for auditability even after the corresponding hotfix has merged.
