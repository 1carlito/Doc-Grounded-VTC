# Atlas Web Developer Support Notes

This document is a static reference for the Atlas Web monorepo test workflow used by developer support and feature teams. It covers the local test runner, common filter flags, authentication test file inventory, and session helper symbols that appear in support tickets and CI annotations.

## Repository context

Atlas Web is a TypeScript workspace with a React client, an Express API shim, and shared authentication utilities. Unit and integration tests are executed through the npm test wrapper, which delegates to the configured Jest/Vitest compatibility runner depending on package scope. The examples below are maintained as known-good command shapes for reproducing support issues without changing package scripts.

```text
atlas-web/
  apps/
    console/
    admin/
  packages/
    auth-core/
    auth-client/
    test-harness/
  tests/
    auth/
    billing/
    profile/
```

## Test command reference

The following commands are recorded in support runbooks and CI job notes. They use the same npm wrapper and pass runner arguments after the separator. Commands may be copied into local shells or CI step definitions as written.

```bash
npm test -- --grep login --watch=false
npm test -- --grep logout --watch=false
npm test -- --grep auth --watch=false
npm test -- --grep session --watch=false
npm test -- --grep token --watch=false
npm test -- --grep refresh --watch=false
npm test -- --grep expiry --watch=false
npm test -- --grep cookie --watch=false
npm test -- --grep csrf --watch=false
npm test -- --grep oauth --watch=false
npm test -- --grep mfa --watch=false
npm test -- --grep password --watch=false
npm test -- --grep redirect --watch=false
npm test -- --grep permissions --watch=false
npm test -- --grep impersonation --watch=false
npm test -- --grep recovery --watch=false
```

### Command notes

- The wrapper preserves the workspace environment from `.env.test` and `packages/test-harness/setup.ts`.
- The `--grep` value is matched against suite names and test names.
- `--watch=false` is used in support reproductions to avoid interactive mode in terminals, containers, and remote shells.
- Commands in this section are intentionally narrow and do not imply full regression coverage.

## Runner filter flags

The test runner accepts the following filter and selection flags. These flags are documented together because they are commonly combined in developer support reproductions and CI retry jobs.

| Flag | Purpose |
|---|---|
| `--runInBand` | Execute tests serially in the current worker process. |
| `--testNamePattern` | Match test names using a string or regular expression. |
| `--testPathPattern` | Match test file paths using a string or regular expression. |
| `--changedSince` | Select tests related to files changed since a branch, tag, or commit. |
| `--changedFilesWithAncestor` | Select tests related to changed files compared with the merge ancestor. |
| `--findRelatedTests` | Run tests related to one or more source files. |
| `--onlyChanged` | Run tests related to locally changed files. |
| `--lastCommit` | Run tests affected by the most recent commit. |
| `--selectProjects` | Limit execution to named workspace projects. |
| `--ignoreProjects` | Exclude named workspace projects from execution. |
| `--listTests` | Print selected test files without executing them. |
| `--shard` | Execute a shard of the selected test suite. |
| `--maxWorkers` | Set the maximum number of worker processes. |
| `--bail` | Stop after the configured number of failures. |
| `--detectOpenHandles` | Report handles that keep the process open. |
| `--passWithNoTests` | Exit successfully when no tests are selected. |

Example flag combinations used in CI metadata:

```bash
npm test -- --changedSince origin/main --runInBand
npm test -- --findRelatedTests packages/auth-core/session.ts --testNamePattern session
npm test -- --onlyChanged --listTests
```

## Authentication test file inventory

The authentication suite is split by behavior rather than implementation module. The following files are tracked in the support index because they frequently appear in failure reports, flaky-test dashboards, and ownership routing.

| Test file | Area | Owner group |
|---|---|---|
| `tests/auth/login-form.spec.ts` | credential entry | auth-client |
| `tests/auth/logout-flow.spec.ts` | sign-out behavior | auth-client |
| `tests/auth/session-expiry.spec.ts` | session lifetime | auth-core |
| `tests/auth/session-refresh.spec.ts` | token renewal | auth-core |
| `tests/auth/token-rotation.spec.ts` | refresh token rotation | auth-core |
| `tests/auth/cookie-persistence.spec.ts` | browser cookie state | auth-client |
| `tests/auth/csrf-guard.spec.ts` | request protection | platform-security |
| `tests/auth/oauth-callback.spec.ts` | provider callback | integrations |
| `tests/auth/mfa-challenge.spec.ts` | second factor challenge | auth-client |
| `tests/auth/password-reset.spec.ts` | account recovery | auth-client |
| `tests/auth/redirect-after-login.spec.ts` | post-login routing | console-web |
| `tests/auth/permission-cache.spec.ts` | authorization cache | auth-core |
| `tests/auth/impersonation-audit.spec.ts` | admin impersonation | admin-web |
| `tests/auth/recovery-code.spec.ts` | backup code flow | auth-client |
| `tests/auth/device-trust.spec.ts` | trusted device state | auth-core |
| `tests/auth/sso-linking.spec.ts` | enterprise SSO linking | integrations |

### File layout conventions

- Files under `tests/auth/` use `*.spec.ts` and import fixtures from `packages/test-harness/auth-fixtures.ts`.
- Browser-facing tests use the jsdom environment unless the file header opts into the node environment.
- Session tests should avoid wall-clock sleeps and use the fake clock helpers from the harness.
- Ownership in the table is used for triage routing only; code review ownership remains defined in `CODEOWNERS`.

## Session helper symbol index

The following symbols are exported by authentication packages or test harness modules and are referenced in stack traces, coverage reports, and support notes. Names are listed exactly as they appear in TypeScript source.

| Symbol | Module | Description |
|---|---|---|
| `createSessionToken` | `packages/auth-core/session.ts` | Creates a signed session token for a user identity. |
| `decodeSessionToken` | `packages/auth-core/session.ts` | Decodes a session token without mutating state. |
| `validateSessionToken` | `packages/auth-core/session.ts` | Validates signature, issuer, audience, and expiry. |
| `refreshSessionToken` | `packages/auth-core/session.ts` | Issues a renewed session token from a valid refresh context. |
| `revokeSessionToken` | `packages/auth-core/session.ts` | Marks a session token as revoked in the token store. |
| `rotateRefreshToken` | `packages/auth-core/refresh.ts` | Rotates refresh credentials after successful renewal. |
| `persistSessionCookie` | `packages/auth-client/cookies.ts` | Writes the browser session cookie with configured attributes. |
| `clearSessionCookie` | `packages/auth-client/cookies.ts` | Removes the browser session cookie during logout. |
| `readSessionCookie` | `packages/auth-client/cookies.ts` | Reads the current browser session cookie value. |
| `buildAuthRedirectUrl` | `packages/auth-client/redirect.ts` | Builds the post-authentication redirect URL. |
| `parseAuthCallback` | `packages/auth-client/oauth.ts` | Parses provider callback parameters. |
| `verifyCsrfState` | `packages/auth-core/csrf.ts` | Verifies CSRF state for browser authentication flows. |
| `issueMfaChallenge` | `packages/auth-core/mfa.ts` | Creates a second-factor challenge record. |
| `consumeRecoveryCode` | `packages/auth-core/recovery.ts` | Consumes a recovery code during account recovery. |
| `loadPermissionCache` | `packages/auth-core/permissions.ts` | Loads cached permissions for the active session. |
| `invalidatePermissionCache` | `packages/auth-core/permissions.ts` | Invalidates cached permissions after role changes. |

## Local environment assumptions

The support workflow assumes Node.js 20.x, npm 10.x, and a clean install from the repository root. Test data is seeded through the harness and does not require a developer database for the authentication unit suite. Integration tests that touch OAuth providers use mocked callback payloads stored under `packages/test-harness/fixtures/oauth/`.

```ini
NODE_ENV=test
ATLAS_AUTH_ISSUER=http://localhost:4100
ATLAS_AUTH_AUDIENCE=atlas-web-test
ATLAS_SESSION_TTL_SECONDS=1800
ATLAS_REFRESH_TTL_SECONDS=604800
ATLAS_COOKIE_DOMAIN=localhost
ATLAS_COOKIE_SECURE=false
```

## Support triage metadata

When a test failure is routed through developer support, the ticket usually includes the command, selected flags, failing file, and top stack symbol. The static indexes in this document are used to normalize those fields before assigning ownership. CI annotations may include additional runner output, but the canonical routing keys remain the command reference, filter flag table, authentication test inventory, and session helper symbol index above.

Known non-routing fields include elapsed time, worker id, retry count, random seed, and local operating system. These values are useful for debugging but are not stable identifiers for ownership or historical search.
