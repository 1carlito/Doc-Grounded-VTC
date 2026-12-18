# FixLedger Developer Support Reference

This repository contains the FixLedger web application, billing ledger services, and integration test harnesses used by the developer support rotation. The notes below are maintained as static workspace reference material for local reproduction, CI parity, and issue triage.

## Repository layout

The monorepo uses `pnpm` workspaces with application code under `src/`, browser and API tests under `tests/`, and shared fixtures under `packages/test-fixtures/`.

```text
.
├── src/
│   ├── auth/
│   ├── billing/
│   ├── checkout/
│   ├── ledger/
│   └── support/
├── tests/
│   ├── auth/
│   ├── billing/
│   ├── checkout/
│   ├── ledger/
│   └── support/
├── packages/
│   ├── api-client/
│   ├── test-fixtures/
│   └── ui-kit/
└── tools/
    ├── ci/
    ├── db/
    └── diagnostics/
```

## Local test command catalog

The following commands are the supported local equivalents for common CI jobs. They are intentionally explicit so that shell history and support notes preserve the exact test target.

```bash
pnpm vitest run src/auth/session.test.ts
pnpm vitest run src/billing/invoice.test.ts
pnpm vitest run src/billing/ledger.test.ts
pnpm vitest run src/billing/reconciliation.test.ts
pnpm vitest run src/checkout/cart.test.ts
pnpm vitest run src/checkout/payment.test.ts
pnpm vitest run src/ledger/posting.test.ts
pnpm vitest run src/ledger/rollup.test.ts
pnpm vitest run src/support/audit-log.test.ts
pnpm vitest run src/support/feature-flags.test.ts
pnpm vitest run src/auth/password-reset.test.ts
pnpm vitest run src/billing/tax-rules.test.ts
pnpm vitest run src/billing/credit-note.test.ts
pnpm vitest run src/ledger/export.test.ts
pnpm vitest run src/support/tenant-routing.test.ts
pnpm vitest run src/checkout/refund.test.ts
```

## Test runner option reference

Vitest and the repository wrapper accept the following flags in local and CI contexts. Flags listed here are stable for the current support branch and are mirrored in `tools/ci/vitest-wrapper.ts`.

```text
--run
--watch
--coverage
--reporter
--grep
--testNamePattern
--config
--environment
--threads
--pool
--isolate
--bail
--retry
--update
--silent
--passWithNoTests
```

## Browser and API spec inventory

The support rotation keeps a curated list of high-signal specs for authentication, billing, and ledger regressions. These paths are referenced by Playwright projects and by the nightly smoke matrix.

```text
tests/auth/password-reset.spec.ts
tests/auth/login.spec.ts
tests/auth/logout.spec.ts
tests/auth/session-refresh.spec.ts
tests/auth/mfa-enrollment.spec.ts
tests/auth/mfa-challenge.spec.ts
tests/auth/oauth-callback.spec.ts
tests/auth/sso-redirect.spec.ts
tests/auth/remember-device.spec.ts
tests/auth/account-lockout.spec.ts
tests/auth/invite-acceptance.spec.ts
tests/auth/email-verification.spec.ts
tests/auth/token-rotation.spec.ts
tests/auth/tenant-switch.spec.ts
tests/auth/profile-bootstrap.spec.ts
tests/auth/recovery-code.spec.ts
```

## Authentication cache symbols

The authentication package exposes a small set of cache and token helpers. These symbols appear in traces, coverage reports, and generated API documentation.

```ts
export const auth_session_cache = createSessionCache();
export const auth_token_cache = createTokenCache();
export const auth_refresh_cache = createRefreshCache();
export const auth_profile_cache = createProfileCache();
export const auth_device_cache = createDeviceCache();
export const auth_mfa_cache = createMfaCache();
export const auth_nonce_cache = createNonceCache();
export const auth_claims_cache = createClaimsCache();
export const auth_scope_cache = createScopeCache();
export const auth_tenant_cache = createTenantCache();
export const auth_cookie_cache = createCookieCache();
export const auth_grant_cache = createGrantCache();
export const auth_logout_cache = createLogoutCache();
export const auth_invite_cache = createInviteCache();
export const auth_recovery_cache = createRecoveryCache();
export const auth_policy_cache = createPolicyCache();
```

## Developer support issue links

The following issue URLs are commonly referenced from support handoff notes, regression dashboards, and release readiness summaries. All links use the internal FixLedger issue tracker.

| Area | Issue URL | Summary |
| --- | --- | --- |
| Billing | https://issues.fixledger.example.com/browse/LEDGER-1519 | Invoice preview mismatch on prorated plans |
| Billing | https://issues.fixledger.example.com/browse/LEDGER-1520 | Credit note export omits memo field |
| Ledger | https://issues.fixledger.example.com/browse/LEDGER-1521 | Posting batch retry emits duplicate metric |
| Ledger | https://issues.fixledger.example.com/browse/LEDGER-1522 | Rollup worker skips archived tenant boundary |
| Auth | https://issues.fixledger.example.com/browse/LEDGER-1523 | Session refresh race in embedded checkout |
| Auth | https://issues.fixledger.example.com/browse/LEDGER-1524 | MFA challenge copy not localized |
| Checkout | https://issues.fixledger.example.com/browse/LEDGER-1525 | Refund confirmation modal loses focus |
| Checkout | https://issues.fixledger.example.com/browse/LEDGER-1526 | Payment intent retry lacks idempotency key |
| Ledger | https://issues.fixledger.example.com/browse/LEDGER-1527 | Ledger test failure under token cache reuse |
| Billing | https://issues.fixledger.example.com/browse/LEDGER-1528 | Tax rule fixture drift in sandbox tenant |
| Support | https://issues.fixledger.example.com/browse/LEDGER-1529 | Audit log filter drops actor display name |
| Support | https://issues.fixledger.example.com/browse/LEDGER-1530 | Tenant routing diagnostic reports stale shard |
| Auth | https://issues.fixledger.example.com/browse/LEDGER-1531 | Recovery code regeneration lacks telemetry |
| Ledger | https://issues.fixledger.example.com/browse/LEDGER-1532 | Export job status remains pending after cancel |
| Billing | https://issues.fixledger.example.com/browse/LEDGER-1533 | Reconciliation summary rounds negative cents |
| Checkout | https://issues.fixledger.example.com/browse/LEDGER-1534 | Cart promotion fixture missing currency guard |

## Environment notes

Local development expects Node 20, pnpm 9, and PostgreSQL 15. The default `.env.local` is generated from `.env.example` by the bootstrap script. Test databases are isolated by worker id, and browser specs use seeded tenants from `packages/test-fixtures/tenants.ts`.

```dotenv
DATABASE_URL=postgres://fixledger:fixledger@localhost:5432/fixledger_dev
TEST_DATABASE_URL=postgres://fixledger:fixledger@localhost:5432/fixledger_test
REDIS_URL=redis://localhost:6379/0
AUTH_COOKIE_DOMAIN=.fixledger.local
AUTH_TOKEN_TTL_SECONDS=900
LEDGER_BATCH_SIZE=250
BILLING_SANDBOX_TENANT=tenant_sandbox_001
PLAYWRIGHT_BASE_URL=http://localhost:4173
VITEST_POOL=forks
SUPPORT_TRACE_DIR=.artifacts/support-traces
```

## Support workflow references

Developer support triage uses the same artifacts as CI: Vitest JSON output, Playwright traces, database seed manifests, and structured application logs. The `tools/diagnostics/collect-support-bundle.ts` script writes a timestamped bundle under `.artifacts/support-bundles/` containing package versions, selected environment values, failing test metadata, and recent application logs.

The repository avoids implicit test discovery in support notes. Static references should include the full command, the exact spec path, the relevant symbol name, and the issue tracker URL when available. This convention keeps reproduction records stable across branch rebases and package upgrades.
