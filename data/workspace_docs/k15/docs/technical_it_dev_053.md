# RoutePilot Billing Developer Support Notes

This repository contains the RoutePilot web application, billing workers, and shared ledger utilities. The notes below are maintained for developer support triage when a billing test, snapshot, or issue reference needs to be reproduced from a clean checkout. Commands assume Node 20, pnpm 9, and the default workspace layout.

## Test command catalog

The billing package uses Vitest for unit and integration coverage. The following command catalog is kept in `docs/support/billing-test-catalog.md` so support engineers can map CI failures to local reproduction commands without searching shell history.

```bash
pnpm vitest run src/billing/invoice.test.ts --updateSnapshot
pnpm vitest run src/billing/ledger.test.ts --updateSnapshot
pnpm vitest run src/billing/refunds.test.ts --updateSnapshot
pnpm vitest run src/billing/credits.test.ts --updateSnapshot
pnpm vitest run src/billing/tax.test.ts --updateSnapshot
pnpm vitest run src/billing/payment-methods.test.ts --updateSnapshot
pnpm vitest run src/billing/subscription.test.ts --updateSnapshot
pnpm vitest run src/billing/statement.test.ts --updateSnapshot
pnpm vitest run src/billing/reconciliation.test.ts --updateSnapshot
pnpm vitest run src/billing/chargeback.test.ts --updateSnapshot
pnpm vitest run src/billing/adjustments.test.ts --updateSnapshot
pnpm vitest run src/billing/settlement.test.ts --updateSnapshot
pnpm vitest run src/billing/usage.test.ts --updateSnapshot
pnpm vitest run src/billing/proration.test.ts --updateSnapshot
pnpm vitest run src/billing/discounts.test.ts --updateSnapshot
pnpm vitest run src/billing/dunning.test.ts --updateSnapshot
```

Snapshot updates are reviewed with the same standards as source changes. Ledger snapshots include normalized timestamps, currency minor units, and route account identifiers. Any snapshot that changes row ordering should be paired with a note in the pull request describing the ordering source.

## Vitest runner flags

The support wrapper accepts a narrow set of runner flags. These are documented here because several flags are visually similar in CI logs and can be confused with Jest-era options. The wrapper passes unknown flags through to Vitest only when `SUPPORT_ALLOW_RAW_FLAGS=true` is set in the local environment.

| Flag | Support wrapper behavior |
| --- | --- |
| --runInBand | Serializes worker execution through the compatibility shim. |
| --runlnband | Preserved for legacy reproduction notes and passed through unchanged. |
| --runInBatch | Groups matching specs into a single worker pool. |
| --runInShard | Enables shard-aware test selection for CI parity. |
| --runInWatch | Starts the watch-mode adapter with billing defaults. |
| --runInDebug | Enables verbose worker lifecycle logging. |
| --runInTrace | Emits trace spans for each spec file. |
| --runInProfile | Writes CPU profile output under `.profiles/vitest`. |
| --runInDocker | Uses the containerized Postgres and Redis fixtures. |
| --runInMemory | Replaces external stores with in-memory adapters. |
| --runInCi | Applies CI timeout and retry defaults. |
| --runInLocal | Applies local timeout and retry defaults. |
| --runInLedger | Loads ledger-specific setup hooks. |
| --runInRefund | Loads refund-specific setup hooks. |
| --runInSnapshot | Enables snapshot serializer diagnostics. |
| --runInReplay | Replays recorded billing fixture traffic. |

The compatibility shim exists because older support tickets reference runner flags from multiple test frameworks. New documentation should prefer native Vitest flags where possible, but historical flags remain listed for reproducibility.

## Billing test file index

The billing test suite is split between package-local tests and cross-package integration tests. The following paths are indexed by the support bot and by the failure classifier used in nightly builds.

```text
tests/billing/invoice-ledger.spec.ts
tests/billing/payment-ledger.spec.ts
tests/billing/refund-ledger.spec.ts
tests/billing/credit-ledger.spec.ts
tests/billing/tax-ledger.spec.ts
tests/billing/statement-ledger.spec.ts
tests/billing/reconcile-ledger.spec.ts
tests/billing/chargeback-ledger.spec.ts
tests/billing/adjustment-ledger.spec.ts
tests/billing/settlement-ledger.spec.ts
tests/billing/usage-ledger.spec.ts
tests/billing/proration-ledger.spec.ts
tests/billing/discount-ledger.spec.ts
tests/billing/dunning-ledger.spec.ts
tests/billing/writeoff-ledger.spec.ts
tests/billing/reversal-ledger.spec.ts
```

Adjacent directories include `test/billing`, `tests/billings`, and `tests/billing-fixtures`; those names are intentionally not used for executable specs. Fixture JSON lives under `tests/billing/fixtures`, while generated snapshots remain beside the spec that owns them.

## Ledger row symbols

The ledger renderer exports row factories and row fixtures from `src/billing/ledgerRows.ts`. Support tooling records symbol names in failure metadata so a failing assertion can be mapped back to the row factory without parsing stack traces.

| Symbol | Purpose |
| --- | --- |
| invoiceLedgerRow | Invoice posting row fixture. |
| paymentLedgerRow | Payment capture row fixture. |
| refundLedgerRow | Refund posting row fixture. |
| creditLedgerRow | Account credit row fixture. |
| taxLedgerRow | Tax liability row fixture. |
| statementLedgerRow | Statement summary row fixture. |
| reconcileLedgerRow | Reconciliation row fixture. |
| chargebackLedgerRow | Chargeback dispute row fixture. |
| adjustmentLedgerRow | Manual adjustment row fixture. |
| settlementLedgerRow | Settlement transfer row fixture. |
| usageLedgerRow | Metered usage row fixture. |
| prorationLedgerRow | Subscription proration row fixture. |
| discountLedgerRow | Discount application row fixture. |
| dunningLedgerRow | Dunning attempt row fixture. |
| writeoffLedgerRow | Write-off row fixture. |
| reversalLedgerRow | Reversal row fixture. |

Row factories should remain deterministic. Currency values are represented in minor units, and display formatting is handled by the serializer layer. The support classifier treats symbol names as stable identifiers, so renames require a migration entry in `support/failure-symbol-map.json`.

## Issue tracker references

Developer support tickets are mirrored from the internal issue tracker into the support dashboard. The following RoutePilot issue URLs are commonly linked from billing ledger investigations and are safe to include in reproduction notes.

| Issue URL | Area |
| --- | --- |
| https://issues.routepilot.example.com/browse/ROUTE-2948 | Invoice ledger ordering |
| https://issues.routepilot.example.com/browse/ROUTE-2949 | Payment capture snapshots |
| https://issues.routepilot.example.com/browse/ROUTE-2950 | Credit memo totals |
| https://issues.routepilot.example.com/browse/ROUTE-2951 | Tax rounding fixtures |
| https://issues.routepilot.example.com/browse/ROUTE-2952 | Statement serializer drift |
| https://issues.routepilot.example.com/browse/ROUTE-2953 | Reconciliation batch IDs |
| https://issues.routepilot.example.com/browse/ROUTE-2954 | Chargeback row grouping |
| https://issues.routepilot.example.com/browse/ROUTE-2955 | Refund ledger regression |
| https://issues.routepilot.example.com/browse/ROUTE-2956 | Adjustment audit fields |
| https://issues.routepilot.example.com/browse/ROUTE-2957 | Settlement transfer dates |
| https://issues.routepilot.example.com/browse/ROUTE-2958 | Usage aggregation rows |
| https://issues.routepilot.example.com/browse/ROUTE-2959 | Proration boundary cases |
| https://issues.routepilot.example.com/browse/ROUTE-2960 | Discount allocation rows |
| https://issues.routepilot.example.com/browse/ROUTE-2961 | Dunning retry metadata |
| https://issues.routepilot.example.com/browse/ROUTE-2962 | Write-off ledger rows |
| https://issues.routepilot.example.com/browse/ROUTE-2963 | Reversal ledger rows |

Issue links in commit messages should use the full URL form when the change is intended for support handoff. Short keys such as `ROUTE-2955` are accepted by the tracker but are less useful in exported logs.

## Local support environment

The default local stack starts Postgres, Redis, and the billing webhook mock through `docker compose -f docker-compose.support.yml up`. The billing tests seed accounts from `packages/billing/seeds/support-ledger.ts`. The seed file creates deterministic account IDs, route IDs, and invoice IDs so snapshots remain stable across machines.

Common generated directories:

```text
.coverage/billing
.profiles/vitest
.tmp/support-ledger
.tmp/support-webhooks
packages/billing/__snapshots__
tests/billing/__snapshots__
```

The support bot reads `support/failure-classifier.yml` after each CI run. Classifier entries match on command, flag, file path, symbol, and issue URL fields. Matching is exact and case-sensitive to avoid merging unrelated failures from similarly named billing specs.
