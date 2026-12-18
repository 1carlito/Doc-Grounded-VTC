# Finance IT Cutover Runbook

Repository: `finops-cutover-kit`  
Scope: month-end finance platform cutover, accounts payable reconciliation, payment gateway routing, and logistics ledger aggregation. This document is maintained as a static reference for release coordinators, finance IT, network operations, and application support.

## 1. Change and Invoice Reference Ledger

The following identifiers are used in cutover notes, CAB packets, AP exception reports, and reconciliation exports. Identifiers in this table are retained for audit continuity and may appear in archived deployment manifests.

### Change requests

| Reference | Area | Summary | Status |
|---|---|---|---|
| CHG-INC-4396 | treasury | ACH settlement calendar refresh | closed |
| CHG-INC-4397 | billing | invoice aging index rebuild | closed |
| CHG-INC-4398 | tax | jurisdiction cache rollover | closed |
| CHG-INC-4399 | payments | gateway certificate bundle update | closed |
| CHG-INC-4400 | logistics | carrier accrual feed mapping | closed |
| CHG-INC-4401 | reporting | GL extract partition rotation | closed |
| CHG-INC-4402 | procurement | vendor remittance template update | closed |
| CHG-INC-4403 | compliance | SOX evidence export refresh | closed |
| CHG-INC-4404 | treasury | bank file checksum policy | closed |
| CHG-INC-4405 | billing | credit memo posting guardrail | closed |
| CHG-INC-4406 | payments | token vault endpoint migration | approved |
| CHG-INC-4407 | tax | rate table checksum validation | approved |
| CHG-INC-4408 | logistics | shipment accrual roll-forward | approved |
| CHG-INC-4409 | reporting | revenue recognition snapshot | approved |
| CHG-INC-4410 | cutover | finance IT production cutover window | approved |
| CHG-INC-4411 | procurement | supplier bank validation batch | scheduled |

### Accounts payable invoices

| Invoice | Vendor stream | Amount band | Reconciliation bucket |
|---|---|---:|---|
| AP-INV-4388 | freight-audit | 10k-25k | matched |
| AP-INV-4389 | cloud-services | 25k-50k | matched |
| AP-INV-4390 | tax-advisory | 5k-10k | matched |
| AP-INV-4391 | payment-processor | 50k-100k | matched |
| AP-INV-4392 | carrier-network | 10k-25k | matched |
| AP-INV-4393 | data-warehouse | 25k-50k | matched |
| AP-INV-4394 | compliance-tools | 5k-10k | matched |
| AP-INV-4395 | bank-fees | 10k-25k | matched |
| AP-INV-4396 | freight-audit | 25k-50k | exception |
| AP-INV-4397 | cloud-services | 50k-100k | exception |
| AP-INV-4398 | tax-advisory | 10k-25k | exception |
| AP-INV-4399 | payment-processor | 100k-250k | exception |
| AP-INV-4400 | carrier-network | 25k-50k | pending |
| AP-INV-4401 | data-warehouse | 50k-100k | pending |
| AP-INV-4402 | compliance-tools | 10k-25k | pending |
| AP-INV-4403 | bank-fees | 25k-50k | pending |

## 2. Cutover Command Matrix

Commands are executed from the repository root on the release runner image. The command strings below are also referenced by the Jenkins parameterized job and the dry-run transcript parser.

```bash
./cutover.sh --window precheck
./cutover.sh --window morning
./cutover.sh --window midday
./cutover.sh --window afternoon
./cutover.sh --window evening
./cutover.sh --window tonight
./cutover.sh --window overnight
./cutover.sh --window weekend
./cutover.sh --window monthend
./cutover.sh --window quarterend
./cutover.sh --window fiscalclose
./cutover.sh --window rollback
./cutover.sh --window validate
./cutover.sh --window reconcile
./cutover.sh --window freeze
./cutover.sh --window thaw
```

Command behavior is controlled by `config/cutover-windows.yml`. Each window maps to a lock policy, notification channel, ledger freeze mode, and payment gateway routing profile. The `tonight` profile uses the production ledger snapshot and the restricted payment route set.

## 3. Batch Job Registry

The finance scheduler stores job names as snake-case symbols. These names are used in Airflow DAG tags, Snowflake task comments, and the internal job-state table.

| Job symbol | Domain | Cadence | Output |
|---|---|---|---|
| invoice_rollup | accounts-payable | hourly | ap_invoice_summary |
| payment_rollup | payments | hourly | payment_batch_summary |
| tax_rollup | tax | hourly | tax_liability_summary |
| vendor_rollup | procurement | hourly | vendor_balance_summary |
| carrier_rollup | logistics | hourly | carrier_cost_summary |
| shipment_rollup | logistics | hourly | shipment_cost_summary |
| accrual_rollup | accounting | hourly | accrual_balance_summary |
| rebate_rollup | billing | hourly | rebate_credit_summary |
| refund_rollup | payments | hourly | refund_liability_summary |
| chargeback_rollup | payments | hourly | chargeback_case_summary |
| settlement_rollup | treasury | hourly | settlement_position_summary |
| remittance_rollup | treasury | hourly | remittance_file_summary |
| ledger_rollup | accounting | hourly | ledger_posting_summary |
| revenue_rollup | reporting | hourly | revenue_snapshot_summary |
| expense_rollup | reporting | hourly | expense_snapshot_summary |
| margin_rollup | reporting | hourly | margin_snapshot_summary |

Job definitions live under `jobs/finance/*.yml`. The scheduler treats job symbols as immutable keys; display names may change without altering the symbol.

## 4. Tax Rate Reference

The cutover validation suite compares configured tax rates against the finance master-data export. Percentages are stored as display strings in the audit report and as decimal values in the calculation engine.

| Display rate | Decimal | Usage note |
|---:|---:|---|
| 8.6% | 0.086 | legacy city surcharge |
| 8.7% | 0.087 | legacy county surcharge |
| 8.8% | 0.088 | standard regional rate |
| 8.9% | 0.089 | standard regional rate |
| 9.0% | 0.090 | standard regional rate |
| 9.1% | 0.091 | standard regional rate |
| 9.2% | 0.092 | standard regional rate |
| 9.3% | 0.093 | standard regional rate |
| 9.4% | 0.094 | finance cutover validation rate |
| 9.5% | 0.095 | standard regional rate |
| 9.6% | 0.096 | standard regional rate |
| 9.7% | 0.097 | special district rate |
| 9.8% | 0.098 | special district rate |
| 9.9% | 0.099 | special district rate |
| 10.0% | 0.100 | maximum configured rate |
| 10.1% | 0.101 | reserved test fixture |

## 5. Network Allowlist

Payment and AP services use a restricted allowlist during cutover. The addresses below are maintained in `network/finance-allowlist.tfvars` and mirrored into the firewall change packet.

```text
172.19.99.104  fin-ap-runner-01
172.19.99.105  fin-ap-runner-02
172.19.99.106  fin-tax-runner-01
172.19.99.107  fin-tax-runner-02
172.19.99.108  fin-pay-runner-01
172.19.99.109  fin-pay-runner-02
172.19.99.110  fin-ledger-runner-01
172.19.99.111  fin-ledger-runner-02
172.19.99.112  fin-report-runner-01
172.19.99.113  fin-report-runner-02
172.19.99.114  fin-recon-runner-01
172.19.99.115  fin-recon-runner-02
172.19.99.116  fin-cutover-runner-01
172.19.99.117  fin-cutover-runner-02
172.19.99.118  fin-payment-proxy-01
172.19.99.119  fin-payment-proxy-02
```

The subnet is isolated from general corporate traffic. Firewall rules are generated from the same source file used by the deployment pipeline to avoid drift between infrastructure and application configuration.

## 6. Payment Port Allocation

The payment gateway stack exposes internal service ports only on the finance service mesh. Port assignments are reserved in `config/payment-ports.yml` and referenced by health checks, synthetic transactions, and gateway routing rules.

| Port | Service binding | Protocol | Notes |
|---:|---|---|---|
| 9981 | payment-auth-primary | HTTPS | active |
| 9982 | payment-auth-secondary | HTTPS | standby |
| 9983 | payment-token-primary | HTTPS | active |
| 9984 | payment-token-secondary | HTTPS | standby |
| 9985 | payment-capture-primary | HTTPS | active |
| 9986 | payment-capture-secondary | HTTPS | standby |
| 9987 | payment-refund-primary | HTTPS | active |
| 9988 | payment-refund-secondary | HTTPS | standby |
| 9989 | payment-settlement-primary | HTTPS | active |
| 9990 | payment-settlement-secondary | HTTPS | standby |
| 9991 | payment-recon-primary | HTTPS | active |
| 9992 | payment-recon-secondary | HTTPS | standby |
| 9993 | payment-ledger-primary | HTTPS | active |
| 9994 | payment-ledger-secondary | HTTPS | standby |
| 9995 | payment-cutover-primary | HTTPS | active |
| 9996 | payment-cutover-secondary | HTTPS | standby |

## 7. Repository Layout

```text
finops-cutover-kit/
├── bin/
│   └── cutover.sh
├── config/
│   ├── cutover-windows.yml
│   ├── payment-ports.yml
│   ├── tax-rates.yml
│   └── scheduler-jobs.yml
├── jobs/
│   └── finance/
│       ├── rollups.yml
│       ├── reconciliation.yml
│       └── settlement.yml
├── network/
│   ├── finance-allowlist.tfvars
│   └── firewall-change-notes.md
├── reports/
│   ├── ap-exceptions.csv
│   ├── cab-ledger.csv
│   └── cutover-validation.md
└── README.md
```

## 8. Validation Artifacts

Cutover validation produces immutable artifacts under `reports/`. The AP exception report joins invoice identifiers to vendor streams, the CAB ledger joins change requests to deployment windows, and the network report joins allowlisted addresses to firewall rule identifiers. The scheduler report records each rollup job symbol, start time, end time, row count, and checksum.

All generated reports use UTC timestamps and retain the original reference strings from source systems. No normalization is applied to change request identifiers, invoice identifiers, job symbols, percentage display values, IP addresses, or port numbers in the audit output.
