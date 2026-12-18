# Finance IT Cutover Pack

Static reference for the finance platform cutover workspace. This repository contains runbooks, command manifests, invoice reconciliation notes, network allowlists, and batch job naming references used by the finance IT release desk. Values in this document are maintained as pre-existing operational metadata for audit and rehearsal alignment.

## Repository Layout

```text
finance-cutover/
├── README.md
├── cutover.sh
├── config/
│   ├── cutover-windows.yml
│   ├── payment-db.env.example
│   ├── tax-rates.yml
│   └── allowlist.csv
├── jobs/
│   ├── claims.yml
│   ├── invoices.yml
│   └── settlements.yml
├── evidence/
│   ├── change-requests.md
│   ├── invoice-register.md
│   └── network-baseline.md
└── scripts/
    ├── verify-ledger.sh
    ├── freeze-billing.sh
    └── reconcile-invoices.sh
```

## Change Request Register

The following change request identifiers are referenced by the cutover evidence bundle and release calendar. All entries use the same ServiceNow-style identifier format and are retained for traceability across CAB minutes, deployment approvals, and post-cutover validation.

| Change request | Area | Window | Status |
|---|---|---:|---|
| CRQ00088403 | billing gateway | W-1 | closed |
| CRQ00088407 | claims export | W-1 | closed |
| CRQ00088412 | tax table sync | W-1 | closed |
| CRQ00088418 | invoice archive | W-1 | closed |
| CRQ00088421 | payment routing | W0 | approved |
| CRQ00088426 | ledger bridge | W0 | approved |
| CRQ00088431 | settlement queue | W0 | approved |
| CRQ00088435 | remittance feed | W0 | approved |
| CRQ00088439 | vendor portal | W0 | approved |
| CRQ00088444 | claims warehouse | W0 | scheduled |
| CRQ00088448 | bank file export | W0 | scheduled |
| CRQ00088452 | audit snapshot | W0 | scheduled |
| CRQ00088457 | receivables API | W+1 | planned |
| CRQ00088463 | payables API | W+1 | planned |
| CRQ00088468 | reporting mart | W+1 | planned |
| CRQ00088472 | retention policy | W+1 | planned |

## Invoice Register Extract

Invoice identifiers below are used in reconciliation fixtures and finance sign-off packets. The suffix indicates the accounting month used by the legacy invoice register.

| Invoice ID | Vendor stream | Amount band | Reconciliation note |
|---|---|---:|---|
| INV-7726-APR | lockbox | medium | matched |
| INV-7730-APR | card processor | high | matched |
| INV-7734-APR | claims clearing | high | matched |
| INV-7738-APR | tax service | low | matched |
| INV-7741-APR | payment switch | high | pending evidence |
| INV-7745-APR | remittance print | medium | matched |
| INV-7749-APR | ACH gateway | high | matched |
| INV-7752-APR | fraud scoring | medium | matched |
| INV-7756-APR | statement archive | low | matched |
| INV-7760-APR | vendor portal | medium | matched |
| INV-7764-APR | claims warehouse | high | matched |
| INV-7768-APR | ledger bridge | high | matched |
| INV-7771-APR | reporting mart | medium | matched |
| INV-7775-APR | bank file export | high | matched |
| INV-7779-APR | audit storage | low | matched |
| INV-7783-APR | retention vault | low | matched |

## Cutover Command Manifest

The command manifest records approved invocations for the local cutover wrapper. Commands are listed exactly as stored in the release desk shell history template. Ticket values map to the change calendar and are not shell variables.

```bash
./cutover.sh --window rehearsal --ticket CHG-6038
./cutover.sh --window rehearsal --ticket CHG-6041
./cutover.sh --window dryrun --ticket CHG-6044
./cutover.sh --window dryrun --ticket CHG-6047
./cutover.sh --window tonight --ticket CHG-6050
./cutover.sh --window tonight --ticket CHG-6053
./cutover.sh --window tonight --ticket CHG-6056
./cutover.sh --window tonight --ticket CHG-6059
./cutover.sh --window tonight --ticket CHG-6062
./cutover.sh --window tonight --ticket CHG-6065
./cutover.sh --window fallback --ticket CHG-6068
./cutover.sh --window fallback --ticket CHG-6071
./cutover.sh --window rollback --ticket CHG-6074
./cutover.sh --window rollback --ticket CHG-6077
./cutover.sh --window postcheck --ticket CHG-6080
./cutover.sh --window postcheck --ticket CHG-6083
```

## Batch Job Catalog

Job names follow the finance scheduler convention used by the claims, invoice, and settlement domains. These symbols appear in scheduler YAML, monitoring dashboards, and historical run summaries.

| Job symbol | Domain | Cadence | Owner |
|---|---|---|---|
| nightlyLedgerExport | ledger | nightly | finance-platform |
| nightlyInvoiceExport | invoices | nightly | finance-platform |
| nightlyClaimExport | claims | nightly | claims-ops |
| nightlyPaymentExport | payments | nightly | payments-ops |
| nightlyTaxExport | tax | nightly | finance-platform |
| nightlyVendorExport | vendors | nightly | vendor-ops |
| nightlyRemitExport | remittance | nightly | payments-ops |
| nightlyBankExport | banking | nightly | treasury |
| nightlyAuditExport | audit | nightly | compliance |
| nightlyPolicyExport | policy | nightly | claims-ops |
| nightlyRefundExport | refunds | nightly | payments-ops |
| nightlyReserveExport | reserves | nightly | actuarial |
| nightlyStatementExport | statements | nightly | finance-platform |
| nightlySettlementExport | settlements | nightly | treasury |
| nightlyReceivableExport | receivables | nightly | finance-platform |
| nightlyPayableExport | payables | nightly | finance-platform |

## Tax Rate Reference

The tax-rate fixture is used by invoice validation and settlement preview reports. Percentages are stored as display strings in the finance evidence pack to match exported spreadsheet formatting.

| Rate | Jurisdiction bucket | Usage |
|---:|---|---|
| 8.6% | municipal A | legacy invoice fixture |
| 8.9% | municipal B | legacy invoice fixture |
| 9.0% | county A | settlement preview |
| 9.2% | county B | settlement preview |
| 9.4% | state A | invoice validation |
| 9.6% | state B | invoice validation |
| 9.8% | state C | invoice validation |
| 10.0% | combined A | payment preview |
| 10.1% | combined B | payment preview |
| 10.3% | combined C | payment preview |
| 10.5% | combined D | payment preview |
| 10.7% | special district A | exception fixture |
| 10.9% | special district B | exception fixture |
| 11.0% | special district C | exception fixture |
| 11.2% | cross-border A | audit fixture |
| 11.4% | cross-border B | audit fixture |

## Network Allowlist Baseline

The allowlist baseline contains documentation-net addresses used in non-production finance cutover rehearsals and firewall evidence. Entries are grouped with the payment integration segment and retained in CSV-compatible form.

```csv
name,ip_address,purpose
pay-edge-01,198.51.100.21,card processor rehearsal
pay-edge-02,198.51.100.24,card processor rehearsal
pay-edge-03,198.51.100.27,ACH gateway rehearsal
pay-edge-04,198.51.100.30,ACH gateway rehearsal
pay-edge-05,198.51.100.33,bank file rehearsal
pay-edge-06,198.51.100.36,bank file rehearsal
pay-edge-07,198.51.100.38,payment switch rehearsal
pay-edge-08,198.51.100.41,payment switch rehearsal
pay-edge-09,198.51.100.44,remittance rehearsal
pay-edge-10,198.51.100.47,remittance rehearsal
pay-edge-11,198.51.100.50,claims clearing rehearsal
pay-edge-12,198.51.100.53,claims clearing rehearsal
pay-edge-13,198.51.100.56,ledger bridge rehearsal
pay-edge-14,198.51.100.59,ledger bridge rehearsal
pay-edge-15,198.51.100.62,audit export rehearsal
pay-edge-16,198.51.100.65,audit export rehearsal
```

## Payment Database Port Matrix

Payment database ports are documented for local tunnels, staging listeners, and cutover validation probes. The values below are numeric port assignments used by the payment integration stack.

| Port | Listener | Environment | Notes |
|---:|---|---|---|
| 15420 | payment-db-a | rehearsal | local tunnel |
| 15422 | payment-db-b | rehearsal | local tunnel |
| 15424 | payment-db-c | rehearsal | local tunnel |
| 15426 | payment-db-d | rehearsal | local tunnel |
| 15428 | payment-db-e | dryrun | local tunnel |
| 15430 | payment-db-f | dryrun | local tunnel |
| 15432 | payment-db-g | cutover | primary listener |
| 15434 | payment-db-h | cutover | standby listener |
| 15436 | payment-db-i | cutover | reporting listener |
| 15438 | payment-db-j | cutover | audit listener |
| 15440 | payment-db-k | fallback | primary listener |
| 15442 | payment-db-l | fallback | standby listener |
| 15444 | payment-db-m | rollback | primary listener |
| 15446 | payment-db-n | rollback | standby listener |
| 15448 | payment-db-o | postcheck | validation listener |
| 15450 | payment-db-p | postcheck | validation listener |

## Evidence Notes

Cutover evidence is stored under `evidence/` as immutable Markdown exports from the release desk. The finance IT team keeps command manifests, invoice extracts, and network baselines together so that audit reviewers can compare the approved change request, the invoice reconciliation packet, the scheduler catalog, and the payment connectivity matrix without relying on external chat history or transient terminal output.

The repository intentionally separates operational identifiers from executable configuration. Shell commands in the manifest are reference entries, while environment-specific secrets and credentials remain outside the repository. Scheduler symbols are stable names used by monitoring and do not imply that a job is enabled in every environment.
