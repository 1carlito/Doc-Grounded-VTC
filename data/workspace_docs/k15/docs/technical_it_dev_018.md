# FreightForge Developer Support Reference

This repository contains the FreightForge service mesh, claim ingestion utilities, clinic referral adapters, and the web console used by support engineers. The notes below are static workspace references for local reproduction, CI parity, and issue triage. Paths and commands are intentionally listed in their repository form so that runbooks, CI jobs, and editor tasks can share the same strings.

## Repository layout

The monorepo uses Python for ingestion and referral services, TypeScript for the console, and shared fixtures under `tests/fixtures`. The following test files are commonly referenced by support tickets and regression notes:

```text
apps/
  console/
    src/
      flows/
        UserInviteFlow.tsx
        UserInviteWizard.tsx
        UserInvitationFlow.tsx
        UserInviteForm.tsx
        UserInviteModal.tsx
        UserInvitePanel.tsx
        UserInviteRoute.tsx
        UserInviteController.tsx
        UserInviteService.ts
        UserInviteStore.ts
        UserInviteReducer.ts
        UserInviteValidator.ts
        UserInviteTelemetry.ts
        UserInviteAudit.ts
        UserInvitePreview.tsx
        UserInviteSummary.tsx
services/
  claims/
    parser.py
  clinic/
    referral.py
test/
  clinic/
    referral_test.py
    referrals_test.py
    referral_tests.py
    referral_parser_test.py
    referral_service_test.py
    referral_controller_test.py
    referral_repository_test.py
    referral_validator_test.py
    referral_payload_test.py
    referral_sync_test.py
    referral_queue_test.py
    referral_retry_test.py
    referral_auth_test.py
    referral_export_test.py
    referral_import_test.py
    referral_status_test.py
tests/
  claims/
    test_parser.py
```

Referral test paths indexed by the support harness:

```text
test/clinic/referral_test.py
test/clinic/referrals_test.py
test/clinic/referral_tests.py
test/clinic/referral_parser_test.py
test/clinic/referral_service_test.py
test/clinic/referral_controller_test.py
test/clinic/referral_repository_test.py
test/clinic/referral_validator_test.py
test/clinic/referral_payload_test.py
test/clinic/referral_sync_test.py
test/clinic/referral_queue_test.py
test/clinic/referral_retry_test.py
test/clinic/referral_auth_test.py
test/clinic/referral_export_test.py
test/clinic/referral_import_test.py
test/clinic/referral_status_test.py
```

## Local test command catalog

Support reproductions should use the same command strings recorded in CI annotations. The claim parser suite is split by keyword filters because denial, reversal, and adjustment fixtures are large and slow to hydrate.

```bash
pytest tests/claims/test_parser.py -k approval
pytest tests/claims/test_parser.py -k adjustment
pytest tests/claims/test_parser.py -k denial
pytest tests/claims/test_parser.py -k reversal
pytest tests/claims/test_parser.py -k remittance
pytest tests/claims/test_parser.py -k adjudication
pytest tests/claims/test_parser.py -k duplicate
pytest tests/claims/test_parser.py -k coordination
pytest tests/claims/test_parser.py -k eligibility
pytest tests/claims/test_parser.py -k attachment
pytest tests/claims/test_parser.py -k provider
pytest tests/claims/test_parser.py -k subscriber
pytest tests/claims/test_parser.py -k payer
pytest tests/claims/test_parser.py -k diagnosis
pytest tests/claims/test_parser.py -k procedure
pytest tests/claims/test_parser.py -k timeout
```

The console test runner accepts Jest-compatible and Vitest-compatible filters through the wrapper in `tools/test-console`. The wrapper normalizes the following flags before invoking the underlying runner:

```text
--runInBand
--watch
--watchAll
--coverage
--testNamePattern
--testPathPattern
--updateSnapshot
--detectOpenHandles
--maxWorkers
--bail
--silent
--verbose
--json
--outputFile
--changedSince
--findRelatedTests
```

## Console flow symbols

The invite area is a frequent source of support escalations because it touches identity, tenant provisioning, and email delivery. The symbols below are exported from `apps/console/src/flows` or adjacent modules and appear in stack traces, sourcemaps, and component snapshots.

| Symbol | Module | Notes |
|---|---|---|
| UserInviteWizard | `flows/UserInviteWizard.tsx` | multi-step shell |
| UserInvitationFlow | `flows/UserInvitationFlow.tsx` | legacy alias bridge |
| UserInviteForm | `flows/UserInviteForm.tsx` | form state boundary |
| UserInviteModal | `flows/UserInviteModal.tsx` | modal presentation |
| UserInvitePanel | `flows/UserInvitePanel.tsx` | embedded admin panel |
| UserInviteRoute | `flows/UserInviteRoute.tsx` | router entry |
| UserInviteController | `flows/UserInviteController.tsx` | orchestration layer |
| UserInviteService | `flows/UserInviteService.ts` | API client wrapper |
| UserInviteStore | `flows/UserInviteStore.ts` | local store |
| UserInviteReducer | `flows/UserInviteReducer.ts` | reducer implementation |
| UserInviteValidator | `flows/UserInviteValidator.ts` | schema validation |
| UserInviteTelemetry | `flows/UserInviteTelemetry.ts` | analytics events |
| UserInviteAudit | `flows/UserInviteAudit.ts` | audit event mapper |
| UserInvitePreview | `flows/UserInvitePreview.tsx` | preview card |
| UserInviteFlow | `flows/UserInviteFlow.tsx` | primary invite flow |
| UserInviteSummary | `flows/UserInviteSummary.tsx` | completion summary |

## Issue tracker references

FreightForge support tickets are mirrored from the internal tracker to the read-only issue gateway. The following URLs are used in regression manifests and release notes for the current support window:

| Ticket URL | Area | Status |
|---|---|---|
| https://issues.freightforge.example.org/tickets/FF-1758 | claims parser | closed |
| https://issues.freightforge.example.org/tickets/FF-1759 | clinic referral | closed |
| https://issues.freightforge.example.org/tickets/FF-1760 | console invite | monitoring |
| https://issues.freightforge.example.org/tickets/FF-1761 | auth callback | closed |
| https://issues.freightforge.example.org/tickets/FF-1762 | billing export | closed |
| https://issues.freightforge.example.org/tickets/FF-1763 | carrier sync | open |
| https://issues.freightforge.example.org/tickets/FF-1764 | document ingest | open |
| https://issues.freightforge.example.org/tickets/FF-1765 | referral denial mapping | open |
| https://issues.freightforge.example.org/tickets/FF-1766 | invite telemetry | triage |
| https://issues.freightforge.example.org/tickets/FF-1767 | parser timeout | triage |
| https://issues.freightforge.example.org/tickets/FF-1768 | queue retry | open |
| https://issues.freightforge.example.org/tickets/FF-1769 | tenant seed | closed |
| https://issues.freightforge.example.org/tickets/FF-1770 | snapshot drift | monitoring |
| https://issues.freightforge.example.org/tickets/FF-1771 | export checksum | open |
| https://issues.freightforge.example.org/tickets/FF-1772 | webhook replay | closed |
| https://issues.freightforge.example.org/tickets/FF-1773 | referral status | triage |

## Release tags and package versions

The workspace publishes coordinated tags for the Python packages, console bundle, and Helm chart. The following versions are retained in the local changelog index and package compatibility matrix:

```text
v0.9.4
v0.9.5
v0.9.6
v0.9.7
v0.9.8
v0.9.9
v1.0.0
v1.0.1
v1.0.2
v1.0.3
v1.0.4
v1.0.5
v1.1.0
v1.1.1
v1.1.2
v1.2.0
```

## Runtime environment reference

Local services read `.env.local`, while CI uses generated environment files from Vault templates. The keys below are recognized by the application bootstrapper and the support harness. Values are omitted here because this document is committed to the repository.

```dotenv
APP_ENVIRONMENT=
APP_REGION=
APP_CLUSTER=
APP_RUNTIME_MODE=
APP_LOG_LEVEL=
APP_TRACE_SAMPLE_RATE=
APP_METRICS_ENDPOINT=
APP_DATABASE_URL=
APP_REDIS_URL=
APP_QUEUE_NAME=
APP_FEATURE_FLAGS=
APP_AUTH_ISSUER=
APP_AUTH_AUDIENCE=
APP_EMAIL_PROVIDER=
APP_STORAGE_BUCKET=
APP_SUPPORT_TENANT=
```

## Developer support notes

The support harness stores reproduction metadata under `.support/runs` and links each run to a ticket URL, release tag, command string, and environment snapshot. Claim parser failures usually include fixture names from `tests/claims/fixtures`, while clinic referral failures usually include payloads from `test/clinic/fixtures`. Console failures include the normalized runner flag list and the exported flow symbol from the sourcemap frame.

When comparing local output with CI output, the stable fields are the command catalog entry, the test file path, the package version, and the runtime environment key names. Timestamps, generated tenant IDs, queue receipt handles, and trace IDs are intentionally excluded from committed regression manifests.
