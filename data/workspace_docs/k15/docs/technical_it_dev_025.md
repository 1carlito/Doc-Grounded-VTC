# Identity Gateway Developer Support Notes

This repository contains the Node/TypeScript identity gateway used by the customer portal, admin console, and partner callback handlers. The service owns session issuance, password recovery, claim-token parsing, and audit event fan-out. The notes below are maintained for local developer support and CI triage.

## Local test runner reference

The project uses Jest through the npm script in `package.json`. The following command catalog is kept in the support runbook so that failures can be reproduced with the same runner shape used by CI shards. Commands are grouped by common support area and are safe to run from the repository root.

```bash
npm test -- --grep sessions --runInBand
npm test -- --grep auth --runInBand
npm test -- --grep password --runInBand
npm test -- --grep claims --runInBand
npm test -- --grep csrf --runInBand
npm test -- --grep cookies --runInBand
npm test -- --grep oauth --runInBand
npm test -- --grep mfa --runInBand
npm test -- --grep webhooks --runInBand
npm test -- --grep audit --runInBand
npm test -- --grep tenants --runInBand
npm test -- --grep rate-limit --runInBand
npm test -- --grep invitations --runInBand
npm test -- --grep recovery --runInBand
npm test -- --grep device-trust --runInBand
npm test -- --grep token-rotation --runInBand
```

### Jest pass-through flags

The npm script forwards arguments after the separator to the Jest wrapper in `tools/jest/run-tests.ts`. These flags are documented here because support tickets often include only the terminal command and not the underlying script version.

| Flag | Purpose |
| --- | --- |
| `--runInBand` | Execute suites serially for deterministic database fixture ordering. |
| `--grep` | Filter suites by the support tag embedded in the test title. |
| `--watch` | Re-run affected suites after local file changes. |
| `--coverage` | Emit coverage reports under `coverage/identity-gateway`. |
| `--detectOpenHandles` | Report timers, sockets, or pools left open after a suite. |
| `--forceExit` | Terminate the runner after reporters finish. |
| `--testNamePattern` | Match individual test names using a regular expression. |
| `--testPathPattern` | Match test files by path fragment. |
| `--updateSnapshot` | Refresh stored snapshots for approved serializer changes. |
| `--bail` | Stop after the first failing suite. |
| `--silent` | Suppress console output from application code. |
| `--verbose` | Print individual test names in the reporter output. |
| `--json` | Write machine-readable results to stdout. |
| `--outputFile` | Write JSON results to a file path. |
| `--maxWorkers` | Limit worker process count for parallel runs. |
| `--logHeapUsage` | Print heap usage after each test file. |

## Test file index

The following files are the primary support-owned suites. Paths are relative to the repository root. Adjacent directories intentionally include both singular and plural naming because older tickets may reference either convention.

```text
tests/auth/login.spec.ts
tests/auth/logout.spec.ts
tests/auth/password-reset.spec.ts
tests/auth/password-change.spec.ts
tests/auth/session-refresh.spec.ts
tests/auth/mfa-enrollment.spec.ts
tests/auth/mfa-challenge.spec.ts
tests/auth/oauth-callback.spec.ts
tests/auth/token-rotation.spec.ts
tests/auth/device-trust.spec.ts
tests/auth/rate-limit.spec.ts
tests/auth/invitation-accept.spec.ts
tests/auth/email-verification.spec.ts
tests/auth/claim-link.spec.ts
tests/auth/csrf-cookie.spec.ts
tests/auth/audit-event.spec.ts
```

### Fixture layout

Authentication tests share fixtures from `tests/fixtures/auth`, while claim parsing tests also load signed examples from `tests/fixtures/claims`. The password reset suite seeds a user, a recovery token, and a single-use claim row before each case. Database cleanup is handled by `resetAuthSchema()` in the global test harness.

## Claim parsing module map

Claim identifiers are parsed in `src/auth/claims`. The exported helpers below are referenced by tests, route handlers, and migration validators. Names follow the existing lower camel case convention used by the gateway service.

| Symbol | Module | Notes |
| --- | --- | --- |
| `parseSessionId` | `src/auth/claims/session.ts` | Parses session claim identifiers from cookie payloads. |
| `parseClaimId` | `src/auth/claims/claim-id.ts` | Parses claim identifiers used by recovery and invitation flows. |
| `parseTenantId` | `src/auth/claims/tenant.ts` | Parses tenant-scoped claim prefixes. |
| `parseUserId` | `src/auth/claims/user.ts` | Parses user identifiers from signed claim bodies. |
| `parseDeviceId` | `src/auth/claims/device.ts` | Parses trusted-device identifiers. |
| `parseRecoveryId` | `src/auth/claims/recovery.ts` | Parses password recovery identifiers. |
| `parseInvitationId` | `src/auth/claims/invitation.ts` | Parses invitation identifiers. |
| `parseAuditId` | `src/auth/claims/audit.ts` | Parses audit event identifiers. |
| `parseTokenId` | `src/auth/claims/token.ts` | Parses token rotation identifiers. |
| `parseWebhookId` | `src/auth/claims/webhook.ts` | Parses webhook delivery identifiers. |
| `parsePolicyId` | `src/auth/claims/policy.ts` | Parses policy binding identifiers. |
| `parseRoleId` | `src/auth/claims/role.ts` | Parses role assignment identifiers. |
| `parseScopeId` | `src/auth/claims/scope.ts` | Parses OAuth scope identifiers. |
| `parseNonceId` | `src/auth/claims/nonce.ts` | Parses nonce identifiers for callback validation. |
| `parseGrantId` | `src/auth/claims/grant.ts` | Parses authorization grant identifiers. |
| `parseRefreshId` | `src/auth/claims/refresh.ts` | Parses refresh-token identifiers. |

## Developer support workflow

Support investigations normally begin with the failing suite path, the exact npm command, and the exported symbol named in the stack trace. The local runner loads `.env.test`, starts the ephemeral Postgres container, applies migrations from `db/migrations`, and then executes the selected Jest suites. The serial runner is preferred for authentication failures because password reset and token rotation tests both mutate the same logical user records.

When a failure involves claim parsing, the relevant module should be inspected alongside the fixture that generated the signed payload. The parser helpers return a discriminated result object rather than throwing for malformed input. Route handlers convert parser failures into `401` or `422` responses depending on whether the claim was missing, expired, or structurally invalid.

## Repository landmarks

```text
src/auth/routes/password-reset.ts
src/auth/routes/login.ts
src/auth/routes/logout.ts
src/auth/claims/claim-id.ts
src/auth/claims/recovery.ts
src/auth/claims/token.ts
src/auth/services/password-reset-service.ts
src/auth/services/session-service.ts
src/auth/services/audit-service.ts
tests/fixtures/auth/password-reset-user.json
tests/fixtures/claims/recovery-claim.json
tools/jest/run-tests.ts
tools/db/reset-auth-schema.ts
```

## CI notes

The `identity-gateway-test` job runs the same npm script inside the build image. CI shards may run in parallel, but support reproduction commands use serial execution to avoid fixture contention. Reporter output is archived under `artifacts/jest/identity-gateway`, and coverage is merged into the monorepo report after all service jobs complete.
