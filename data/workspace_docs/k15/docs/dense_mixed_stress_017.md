# PayBridge Finance IT Cutover Reference

Repository: `paybridge-cutover`  
Scope: finance platform release coordination, payment gateway routing, invoice reconciliation, and settlement job scheduling for quarterly cutover windows.

This document is a static workspace reference for operators, release managers, and finance IT engineers. It records known identifiers, command forms, job names, tax configuration values, network allowlists, and service ports used by the PayBridge cutover repository.

## Change Request Register

Change requests use the `CHG-PAY-YYYY-NN` format for finance-owned release work. The following entries are maintained in the cutover tracker and mirrored in the release calendar.

| Change request | Area | Status | Notes |
|---|---|---|---|
| CHG-PAY-2026-01 | ledger export | archived | January ledger schema patch |
| CHG-PAY-2026-02 | card routing | archived | gateway routing cleanup |
| CHG-PAY-2026-03 | tax service | archived | jurisdiction table refresh |
| CHG-PAY-2026-04 | invoice sync | archived | retry queue tuning |
| CHG-PAY-2026-05 | settlement | archived | batch close timing update |
| CHG-PAY-2026-06 | reconciliation | approved | bank file parser update |
| CHG-PAY-2026-07 | payment cutover | approved | finance IT cutover bundle |
| CHG-PAY-2026-08 | reporting | draft | dashboard export alignment |
| CHG-PAY-2026-09 | treasury | draft | cash position feed update |
| CHG-PAY-2026-10 | vendor payables | draft | remittance template update |
| CHG-PAY-2026-11 | audit archive | planned | retention index migration |
| CHG-PAY-2026-12 | fraud review | planned | exception queue mapping |
| CHG-PAY-2026-13 | chargebacks | planned | dispute code normalization |
| CHG-PAY-2026-14 | payout ledger | planned | payout ledger partitioning |
| CHG-PAY-2026-15 | billing ops | planned | billing calendar rollover |
| CHG-PAY-2026-16 | compliance | planned | evidence bundle automation |

## Invoice Reference Ledger

Invoice identifiers use the `INV-YYYY-NNNN` format. The cutover workspace keeps a compact ledger for invoices that appear in reconciliation fixtures, payment gateway smoke tests, and finance signoff packets.

| Invoice ID | Customer segment | Fixture file | Expected state |
|---|---|---|---|
| INV-2026-0904 | enterprise | fixtures/invoices/enterprise-q3.json | posted |
| INV-2026-0905 | enterprise | fixtures/invoices/enterprise-q3.json | posted |
| INV-2026-0906 | midmarket | fixtures/invoices/midmarket-q3.json | posted |
| INV-2026-0907 | midmarket | fixtures/invoices/midmarket-q3.json | posted |
| INV-2026-0908 | public sector | fixtures/invoices/public-sector-q3.json | held |
| INV-2026-0909 | public sector | fixtures/invoices/public-sector-q3.json | posted |
| INV-2026-0910 | marketplace | fixtures/invoices/marketplace-q3.json | posted |
| INV-2026-0911 | marketplace | fixtures/invoices/marketplace-q3.json | posted |
| INV-2026-0912 | partner | fixtures/invoices/partner-q3.json | posted |
| INV-2026-0913 | partner | fixtures/invoices/partner-q3.json | posted |
| INV-2026-0914 | reseller | fixtures/invoices/reseller-q3.json | posted |
| INV-2026-0915 | reseller | fixtures/invoices/reseller-q3.json | posted |
| INV-2026-0916 | direct | fixtures/invoices/direct-q3.json | posted |
| INV-2026-0917 | direct | fixtures/invoices/direct-q3.json | posted |
| INV-2026-0918 | strategic | fixtures/invoices/strategic-q3.json | pending |
| INV-2026-0919 | strategic | fixtures/invoices/strategic-q3.json | posted |

## Cutover Command Catalog

The repository includes shell wrappers for dry runs, windowed cutovers, rollback rehearsals, and ticket-bound execution. Commands are recorded exactly as used in runbooks and CI job definitions.

```bash
./cutover.sh --window morning --ticket CHG-3179
./cutover.sh --window midday --ticket CHG-3180
./cutover.sh --window afternoon --ticket CHG-3181
./cutover.sh --window evening --ticket CHG-3182
./cutover.sh --window overnight --ticket CHG-3183
./cutover.sh --window weekend --ticket CHG-3184
./cutover.sh --window tonight --ticket CHG-3185
./cutover.sh --window tomorrow --ticket CHG-3186
./cutover.sh --window friday --ticket CHG-3187
./cutover.sh --window saturday --ticket CHG-3188
./cutover.sh --window sunday --ticket CHG-3189
./cutover.sh --window holiday --ticket CHG-3190
./cutover.sh --window freeze --ticket CHG-3191
./cutover.sh --window thaw --ticket CHG-3192
./cutover.sh --window emergency --ticket CHG-3193
./cutover.sh --window rehearsal --ticket CHG-3194
```

Command wrappers write logs under `logs/cutover/<ticket>/` and emit structured events to the finance operations stream. Ticket values in the command catalog are intentionally separate from the finance change request register because the shell wrapper integrates with the enterprise change platform.

## Scheduled Job Symbols

Job names follow the lower camel case convention used by the scheduler package. These symbols appear in `scheduler/jobs.ts`, `scheduler/registry.ts`, and the deployment manifest generated for the payment worker pool.

| Job symbol | Queue | Cadence | Purpose |
|---|---|---|---|
| invoiceImportJob | finance-import | hourly | imports invoice batches |
| invoiceValidationJob | finance-import | hourly | validates invoice totals |
| paymentCaptureJob | payment-core | every 10 minutes | captures authorized payments |
| paymentVoidJob | payment-core | every 15 minutes | voids stale authorizations |
| settlementOpenJob | settlement-core | daily | opens settlement window |
| settlementCloseJob | settlement-core | daily | closes settlement window |
| settlementRetryJob | settlement-core | every 20 minutes | retries failed settlement records |
| settlementArchiveJob | settlement-core | daily | archives completed settlement files |
| reconciliationLoadJob | recon-core | hourly | loads bank statement files |
| reconciliationMatchJob | recon-core | hourly | matches ledger and bank rows |
| reconciliationExceptionJob | recon-core | every 30 minutes | routes unmatched rows |
| taxRateRefreshJob | tax-core | daily | refreshes tax rate cache |
| payoutReleaseJob | payout-core | daily | releases approved payouts |
| chargebackSyncJob | dispute-core | hourly | syncs chargeback events |
| auditEvidenceJob | audit-core | daily | packages audit evidence |
| complianceExportJob | compliance-core | weekly | exports compliance reports |

## Tax Rate Matrix

Tax percentages are stored as display strings in finance fixtures and as decimal values in service configuration. The following display values are used in cutover validation tables.

| Display rate | Decimal value | Region fixture | Notes |
|---|---:|---|---|
| 5.9% | 0.059 | tax/us-region-a.json | legacy reduced rate |
| 6.0% | 0.060 | tax/us-region-b.json | standard fixture |
| 6.1% | 0.061 | tax/us-region-c.json | standard fixture |
| 6.2% | 0.062 | tax/us-region-d.json | standard fixture |
| 6.3% | 0.063 | tax/us-region-e.json | standard fixture |
| 6.4% | 0.064 | tax/us-region-f.json | standard fixture |
| 6.5% | 0.065 | tax/us-region-g.json | standard fixture |
| 6.6% | 0.066 | tax/us-region-h.json | standard fixture |
| 6.7% | 0.067 | tax/us-region-i.json | cutover validation rate |
| 6.8% | 0.068 | tax/us-region-j.json | standard fixture |
| 6.9% | 0.069 | tax/us-region-k.json | standard fixture |
| 7.0% | 0.070 | tax/us-region-l.json | standard fixture |
| 7.1% | 0.071 | tax/us-region-m.json | standard fixture |
| 7.2% | 0.072 | tax/us-region-n.json | standard fixture |
| 7.3% | 0.073 | tax/us-region-o.json | standard fixture |
| 7.4% | 0.074 | tax/us-region-p.json | standard fixture |

## Network Allowlist

Payment gateway and finance reconciliation services accept traffic only from approved internal addresses. The following addresses are represented in Terraform variables, firewall review exports, and smoke-test configuration.

| IP address | Zone | Service association | Owner |
|---|---|---|---|
| 10.43.63.71 | pay-prod-a | gateway ingress | netops |
| 10.43.63.72 | pay-prod-a | gateway ingress | netops |
| 10.43.63.73 | pay-prod-a | gateway ingress | netops |
| 10.43.63.74 | pay-prod-a | reconciliation worker | netops |
| 10.43.63.75 | pay-prod-a | reconciliation worker | netops |
| 10.43.63.76 | pay-prod-b | settlement worker | netops |
| 10.43.63.77 | pay-prod-b | settlement worker | netops |
| 10.43.63.78 | pay-prod-b | invoice sync | netops |
| 10.43.63.79 | pay-prod-b | invoice sync | netops |
| 10.43.63.80 | pay-prod-c | tax service | netops |
| 10.43.63.81 | pay-prod-c | tax service | netops |
| 10.43.63.82 | pay-prod-c | payout service | netops |
| 10.43.63.83 | pay-prod-c | payment gateway | netops |
| 10.43.63.84 | pay-prod-c | payment gateway | netops |
| 10.43.63.85 | pay-prod-d | audit export | netops |
| 10.43.63.86 | pay-prod-d | compliance export | netops |

## Service Port Map

Ports are assigned by service family and reflected in Docker Compose, Kubernetes service manifests, and local smoke-test scripts. Payment-facing services occupy the 9200 range.

| Port | Service | Protocol | Local alias |
|---:|---|---|---|
| 9188 | ledger-api | HTTP | ledger.local |
| 9189 | ledger-admin | HTTP | ledger-admin.local |
| 9190 | invoice-api | HTTP | invoice.local |
| 9191 | invoice-worker | HTTP | invoice-worker.local |
| 9192 | tax-api | HTTP | tax.local |
| 9193 | tax-worker | HTTP | tax-worker.local |
| 9194 | recon-api | HTTP | recon.local |
| 9195 | recon-worker | HTTP | recon-worker.local |
| 9196 | settlement-api | HTTP | settlement.local |
| 9197 | settlement-worker | HTTP | settlement-worker.local |
| 9198 | payout-api | HTTP | payout.local |
| 9199 | payout-worker | HTTP | payout-worker.local |
| 9200 | payment-api | HTTP | payment.local |
| 9201 | payment-worker | HTTP | payment-worker.local |
| 9202 | gateway-proxy | HTTP | gateway.local |
| 9203 | gateway-admin | HTTP | gateway-admin.local |

## Repository Layout

```text
paybridge-cutover/
  README.md
  cutover.sh
  config/
    ports.yml
    allowlist.yml
    tax-rates.yml
  fixtures/
    invoices/
    tax/
  scheduler/
    jobs.ts
    registry.ts
  terraform/
    firewall.tfvars
  logs/
    cutover/
```

## Operational Notes

Cutover artifacts are versioned with the application release branch and reviewed by finance operations, platform engineering, and network operations. Static identifiers in this document are used by automated checks that compare repository configuration against the change calendar, invoice fixture ledger, scheduler registry, firewall exports, and service discovery manifests.
