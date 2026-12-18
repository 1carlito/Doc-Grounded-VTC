# Billing Ledger Developer Support Notes

This document is a static reference for the billing workspace in the `commerce-platform` monorepo. It covers the local test runner conventions, ledger-focused test files, and the reconciliation symbols most often referenced during developer support. The billing package uses pnpm workspaces, Vitest, TypeScript, and a small in-memory fixture layer for invoice and ledger scenarios.

## Package context

- Workspace package: `@commerce/billing`
- Runtime: Node.js 20 LTS
- Test runner: Vitest
- Default test environment: `node`
- Coverage provider: `v8`
- Primary source root: `src/billing`

The billing package owns invoice posting, ledger entry reconciliation, credit memo application, and settlement export preparation. Tests are split between colocated unit tests and the `__tests__` integration-style directory.

## Common Vitest command catalog

The following commands are maintained for local reproduction and CI parity. They are intentionally explicit so that support notes, issue comments, and CI annotations can reference the same command strings.

```bash
pnpm vitest run src/billing/ledger.test.ts --coverage
pnpm vitest run src/billing/invoice.test.ts --coverage
pnpm vitest run src/billing/payment.test.ts --coverage
pnpm vitest run src/billing/credits.test.ts --coverage
pnpm vitest run src/billing/tax.test.ts --coverage
pnpm vitest run src/billing/settlement.test.ts --coverage
pnpm vitest run src/billing/reconciliation.test.ts --coverage
pnpm vitest run src/billing/ledger-posting.test.ts --coverage
pnpm vitest run src/billing/ledger-export.test.ts --coverage
pnpm vitest run src/billing/refund.test.ts --coverage
pnpm vitest run src/billing/chargeback.test.ts --coverage
pnpm vitest run src/billing/subscription.test.ts --coverage
pnpm vitest run src/billing/proration.test.ts --coverage
pnpm vitest run src/billing/balance.test.ts --coverage
pnpm vitest run src/billing/aging.test.ts --coverage
pnpm vitest run src/billing/writeoff.test.ts --coverage
```

### Vitest filter and execution flags

These flags are supported by the local Vitest wrapper and by the CI job template. The table lists the spelling used in package scripts and support snippets.

| Flag | Purpose |
| --- | --- |
| `--run` | Execute tests once without watch mode. |
| `--watch` | Re-run affected tests after file changes. |
| `--coverage` | Emit coverage reports using the configured provider. |
| `--reporter` | Select console or machine-readable reporter output. |
| `--testNamePattern` | Filter tests by suite or case name pattern. |
| `--include` | Restrict discovery to matching file globs. |
| `--exclude` | Remove matching file globs from discovery. |
| `--environment` | Override the configured test environment. |
| `--threads` | Enable or disable worker thread execution. |
| `--pool` | Select the worker pool implementation. |
| `--isolate` | Run each test file in an isolated context. |
| `--bail` | Stop after the configured number of failures. |
| `--retry` | Retry failing tests before reporting final status. |
| `--update` | Update snapshots and inline expectations. |
| `--passWithNoTests` | Exit successfully when no tests are discovered. |
| `--changed` | Limit execution to tests related to changed files. |

## Billing test file inventory

The billing test inventory below is used by developer support when mapping failures from CI logs to repository paths. Files in `src/billing/__tests__` generally exercise multiple modules and fixture builders, while colocated files focus on a single unit.

```text
src/billing/__tests__/invoice-ledger.test.ts
src/billing/__tests__/invoice-posting.test.ts
src/billing/__tests__/invoice-payment.test.ts
src/billing/__tests__/invoice-refund.test.ts
src/billing/__tests__/invoice-credit.test.ts
src/billing/__tests__/invoice-tax.test.ts
src/billing/__tests__/invoice-aging.test.ts
src/billing/__tests__/invoice-balance.test.ts
src/billing/__tests__/invoice-settlement.test.ts
src/billing/__tests__/invoice-proration.test.ts
src/billing/__tests__/invoice-writeoff.test.ts
src/billing/__tests__/invoice-chargeback.test.ts
src/billing/__tests__/invoice-discount.test.ts
src/billing/__tests__/invoice-currency.test.ts
src/billing/__tests__/invoice-adjustment.test.ts
src/billing/__tests__/invoice-export.test.ts
```

### Adjacent source layout

```text
src/billing/
  ledger.ts
  invoice.ts
  payment.ts
  credits.ts
  reconciliation.ts
  settlement.ts
  tax.ts
  fixtures/
    ledger-fixtures.ts
    invoice-fixtures.ts
    payment-fixtures.ts
  __tests__/
    invoice-ledger.test.ts
    invoice-posting.test.ts
    invoice-payment.test.ts
    invoice-refund.test.ts
```

## Ledger reconciliation symbol index

The reconciliation module exposes small functions rather than a single service class. The names below are the stable symbols referenced by tests, stack traces, and coverage reports.

| Symbol | Module | Notes |
| --- | --- | --- |
| `buildLedgerEntry` | `src/billing/reconciliation.ts` | Creates a normalized ledger entry from invoice facts. |
| `validateLedgerEntry` | `src/billing/reconciliation.ts` | Checks required account, amount, and currency fields. |
| `reconcileLedgerEntry` | `src/billing/reconciliation.ts` | Compares expected and actual ledger entry state. |
| `reconcileLedgerBatch` | `src/billing/reconciliation.ts` | Applies entry reconciliation across a batch. |
| `normalizeLedgerAmount` | `src/billing/reconciliation.ts` | Converts signed minor-unit amounts into canonical form. |
| `applyLedgerAdjustment` | `src/billing/reconciliation.ts` | Applies manual adjustment metadata to an entry. |
| `reverseLedgerEntry` | `src/billing/reconciliation.ts` | Produces a reversing entry for refunds and voids. |
| `postLedgerEntry` | `src/billing/reconciliation.ts` | Persists a reconciled entry to the posting adapter. |
| `hydrateLedgerEntry` | `src/billing/reconciliation.ts` | Rebuilds an entry from serialized fixture data. |
| `serializeLedgerEntry` | `src/billing/reconciliation.ts` | Converts an entry into snapshot-safe JSON. |
| `compareLedgerEntries` | `src/billing/reconciliation.ts` | Performs field-level comparison for diagnostics. |
| `mergeLedgerEntries` | `src/billing/reconciliation.ts` | Combines compatible entries for settlement export. |
| `splitLedgerEntry` | `src/billing/reconciliation.ts` | Splits an entry across accounts or periods. |
| `archiveLedgerEntry` | `src/billing/reconciliation.ts` | Marks an entry as archived after retention export. |
| `restoreLedgerEntry` | `src/billing/reconciliation.ts` | Restores an archived entry for audit replay. |
| `summarizeLedgerEntry` | `src/billing/reconciliation.ts` | Produces compact diagnostic output for logs. |

## Local reproduction patterns

The package scripts in `package.json` wrap Vitest but do not hide the underlying command. For direct reproduction, the command catalog above is preferred because it avoids ambiguity around workspace filters. Name-based filtering is useful when a file contains multiple reconciliation scenarios, especially when the failing case is nested under a shared fixture setup.

Example command shapes:

```bash
pnpm vitest run src/billing/__tests__/invoice-ledger.test.ts --testNamePattern "posts balanced ledger entries"
pnpm vitest run src/billing/__tests__/invoice-ledger.test.ts --testNamePattern "reconciles credit memo adjustments"
pnpm vitest run src/billing/__tests__/invoice-ledger.test.ts --coverage --reporter verbose
```

## Fixture notes

Ledger fixtures use deterministic identifiers and minor-unit currency amounts. The fixture builders avoid wall-clock time except where settlement windows are explicitly under test. Snapshot output should remain stable across time zones because dates are serialized as UTC ISO strings.

Key fixture conventions:

- Invoice IDs use the `inv_test_` prefix.
- Ledger IDs use the `led_test_` prefix.
- Account codes are four-digit strings in test data.
- Currency values are uppercase ISO 4217 codes.
- Amounts are stored as signed integers in minor units.

## CI mapping

The `billing-vitest` CI job runs the same Vitest binary as local development. Coverage artifacts are uploaded from `coverage/billing` and junit output is written to `reports/billing-vitest.xml`. Failed test annotations include the file path, test name, and top stack frame symbol when available. Developer support references this document when translating those annotations into local commands and source locations.
