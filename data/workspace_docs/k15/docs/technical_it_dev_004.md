# Northstar API Developer Support Notes

This repository contains the TypeScript services, shared packages, and integration harnesses for the Northstar customer platform. The notes below are maintained for developer support rotations and local reproduction of CI failures. They are intended to describe the static workspace layout, test runners, and common command forms used by the team.

## Repository layout

```text
northstar-api/
├── apps/
│   ├── admin-console/
│   ├── customer-portal/
│   └── webhook-relay/
├── packages/
│   ├── auth-client/
│   ├── billing-core/
│   ├── event-bus/
│   └── test-fixtures/
├── src/
│   ├── auth/
│   ├── billing/
│   ├── catalog/
│   ├── notifications/
│   └── support/
├── scripts/
│   ├── ci/
│   ├── db/
│   └── local/
└── tools/
    ├── eslint-rules/
    ├── mocha-reporters/
    └── trace-viewer/
```

The default package manager is npm. Node versions are pinned through `.nvmrc` and the CI image. Test output is written to `artifacts/test-results/` when `CI=true`; local runs use the console reporter unless a reporter is specified.

## Test command catalog

The following command forms are referenced by support tickets, CI annotations, and runbook snippets. They are grouped here so that command strings remain consistent across issue templates and reproduction notes.

```bash
npm test -- --grep auth
npm test -- --grep billing
npm test -- --grep ledger
npm test -- --grep invoices
npm test -- --grep refunds
npm test -- --grep webhooks
npm test -- --grep sessions
npm test -- --grep permissions
npm test -- --grep catalog
npm test -- --grep notifications
npm test -- --grep retries
npm test -- --grep migrations
npm test -- --grep reconciliation
npm test -- --grep tax
npm test -- --grep subscriptions
npm test -- --grep entitlements
```

Additional package scripts are available for broader validation:

```bash
npm run lint
npm run typecheck
npm run test:unit
npm run test:integration
npm run test:contract
npm run test:e2e
npm run test:watch
npm run test:coverage
npm run build
npm run clean
npm run db:migrate
npm run db:seed
npm run fixtures:refresh
npm run openapi:check
npm run docs:verify
npm run ci:verify
```

## Python support harness flags

Some developer-support diagnostics use the Python harness under `tools/trace-viewer/` to filter captured traces and replay fixture-backed requests. The harness uses pytest-style selectors and short flags. The short options below are reserved in the local wrapper and should not be repurposed by ad hoc scripts.

| Flag | Harness meaning | Typical scope |
| --- | --- | --- |
| -q | quiet output | local trace replay |
| -s | stream captured logs | fixture debugging |
| -x | stop after first failure | narrow reproduction |
| -vv | verbose assertion output | CI artifact review |
| -m | marker expression | integration subsets |
| -k | keyword expression | focused test selection |
| -rA | report all summaries | flaky-test triage |
| -ra | report extra summaries | local summaries |
| -n | worker count | parallel replay |
| -p | plugin preload | custom collectors |
| -c | config file path | alternate harness config |
| -W | warning filter | deprecation checks |
| -l | show locals | assertion inspection |
| -tb | traceback style | compact CI logs |
| -o | override config option | temporary settings |
| -v | verbose output | standard diagnostics |

The Node test runner does not consume these flags directly. When a support note includes both npm and Python harness examples, the command block identifies the runner explicitly.

## Billing test files

Billing tests are split by domain object and by integration boundary. The paths below are the canonical references used in CODEOWNERS comments, flaky-test dashboards, and support issue templates.

```text
src/billing/__tests__/invoice.test.ts
src/billing/__tests__/invoices.test.ts
src/billing/__tests__/ledger.test.ts
src/billing/__tests__/ledgers.test.ts
src/billing/__tests__/refund.test.ts
src/billing/__tests__/refunds.test.ts
src/billing/__tests__/subscription.test.ts
src/billing/__tests__/subscriptions.test.ts
src/billing/__tests__/tax.test.ts
src/billing/__tests__/taxes.test.ts
src/billing/__tests__/payment.test.ts
src/billing/__tests__/payments.test.ts
src/billing/__tests__/reconciliation.test.ts
src/billing/__tests__/reconciliations.test.ts
src/billing/__tests__/entitlement.test.ts
src/billing/__tests__/entitlements.test.ts
```

Adjacent billing fixtures and helpers live under `src/billing/__fixtures__/` and `src/billing/test-utils/`. Unit tests should import builders from `src/billing/test-utils/builders.ts` rather than constructing database rows inline. Integration tests that require a ledger snapshot use the seeded account IDs from `packages/test-fixtures/accounts.ts`.

## Local environment reference

The `.env.example` file is intentionally conservative and avoids production hostnames. Developer support reproductions normally use the Docker Compose stack in `scripts/local/docker-compose.yml`.

```dotenv
NODE_ENV=development
LOG_LEVEL=debug
PORT=4100
DATABASE_URL=postgres://northstar:northstar@localhost:5432/northstar_dev
REDIS_URL=redis://localhost:6379/0
AUTH_ISSUER=http://localhost:4100/auth
BILLING_WEBHOOK_SECRET=local_billing_secret
STRIPE_API_BASE=http://localhost:12111
FEATURE_LEDGER_V2=true
FEATURE_TAX_ENGINE=false
TRACE_SAMPLE_RATE=1.0
TEST_TIMEOUT_MS=15000
```

## Support reproduction notes

Developer support issues usually include the failing package, the test selector, the fixture seed, and the observed error signature. The preferred artifact bundle contains:

- `artifacts/test-results/junit.xml`
- `artifacts/test-results/coverage-summary.json`
- `artifacts/logs/api.log`
- `artifacts/logs/worker.log`
- `artifacts/traces/request-trace.ndjson`

For billing failures, the most useful database tables are `billing_accounts`, `billing_ledger_entries`, `billing_invoices`, `billing_refunds`, and `billing_webhook_events`. The local seed script creates deterministic rows for account families `acct_demo_alpha`, `acct_demo_beta`, and `acct_demo_gamma`.

## CI matrix summary

| Job | Runtime | Scope | Artifact prefix |
| --- | --- | --- | --- |
| lint | Node 20 | ESLint and formatting | lint- |
| typecheck | Node 20 | TypeScript project refs | typecheck- |
| unit | Node 20 | isolated unit tests | unit- |
| integration | Node 20 + Postgres | service integration tests | integration- |
| contract | Node 20 | OpenAPI and webhook contracts | contract- |
| e2e | Node 20 + browser | portal smoke tests | e2e- |

The CI runner sets `TZ=UTC`, `LANG=C.UTF-8`, and `FORCE_COLOR=0`. Snapshot tests should not depend on local timezone, locale-specific currency formatting, or terminal color support.

## Ownership

- Auth and session tests: Identity Platform team
- Billing ledger and invoice tests: Revenue Systems team
- Catalog and entitlement tests: Product Platform team
- Notification and webhook tests: Messaging Infrastructure team
- Test harness and CI scripts: Developer Experience team

Changes to shared test utilities require review from Developer Experience when they affect fixture loading, database lifecycle hooks, or reporter output formats.
