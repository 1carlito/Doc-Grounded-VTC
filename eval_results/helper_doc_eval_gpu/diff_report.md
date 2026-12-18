# Document-Grounded Evaluation Report (`55` clips, `k15_doc`)

## 1. Unified Leaderboard (Sorted by TSR)

| System | Condition | TSR (%) | Δ TSR | CTEM (%) | Δ CTEM | WER (%) | DHR (%) | Med Latency (s) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `oruk_fourier_2b__k15_doc` | `k15_doc` | **56.36** | +12.72 | 87.31 | +5.00 | 7.76 | 0.000 (0/3900) | 11.25 |
| `musci_asr_qwen__k15_doc` | `k15_doc` | **52.73** | +7.28 | 85.38 | +3.84 | 6.67 | 0.026 (1/3900) | 6.68 |
| `orukqwen_asr_1_7b__k15_doc` | `k15_doc` | **50.91** | +10.91 | 83.46 | +5.00 | 6.06 | 0.103 (4/3900) | 6.85 |
| `qwen3_asr_1_7b__k15_doc` | `k15_doc` | **47.27** | +10.91 | 83.08 | +7.31 | 5.22 | 0.179 (7/3900) | 6.88 |
| `musci_asr_qwen__no_doc` | `no_doc` | **45.45** | — | 81.54 | — | 8.43 | 0.000 (0/3900) | 6.32 |
| `oruk_fourier_2b__no_doc` | `no_doc` | **43.64** | — | 82.31 | — | 8.55 | 0.000 (0/3900) | 8.49 |
| `voxtral_mini_3b__k15_doc` | `k15_doc` | **43.64** | +9.09 | 81.15 | +5.77 | 7.79 | 0.026 (1/3900) | 8.91 |
| `openai_gpt_transcribe (VCB frozen baseline)` | `vcb_raw_baseline` | **41.82** | — | 81.92 | — | 7.03 | 0.000 (0/3900) | — |
| `oruk_fourier_2b__tier1_doc` | `tier1_doc` | **41.82** | — | 81.92 | — | 8.84 | 0.000 (0/3900) | 11.23 |
| `deepgram_nova3 (VCB frozen baseline)` | `vcb_raw_baseline` | **41.82** | — | 76.54 | — | 9.90 | 0.000 (0/3900) | — |
| `musci_asr_qwen__tier1_doc` | `tier1_doc` | **40.00** | — | 80.00 | — | 8.33 | 0.000 (0/3900) | 6.8 |
| `orukqwen_asr_1_7b__tier1_doc` | `tier1_doc` | **40.00** | — | 78.46 | — | 7.21 | 0.000 (0/3900) | 6.88 |
| `orukqwen_asr_1_7b__no_doc` | `no_doc` | **40.00** | — | 78.46 | — | 7.41 | 0.000 (0/3900) | 6.6 |
| `qwen3_asr_1_7b__tier1_doc` | `tier1_doc` | **38.18** | — | 78.08 | — | 6.44 | 0.000 (0/3900) | 7.25 |
| `voxtral_mini_3b__tier1_doc` | `tier1_doc` | **36.36** | — | 76.54 | — | 10.36 | 0.000 (0/3900) | 8.62 |
| `qwen3_asr_1_7b__no_doc` | `no_doc` | **36.36** | — | 75.77 | — | 6.19 | 0.000 (0/3900) | 6.63 |
| `voxtral_mini_3b__no_doc` | `no_doc` | **34.55** | — | 75.38 | — | 8.57 | 0.000 (0/3900) | 6.9 |
| `qwen3_asr_0_6b__k15_doc` | `k15_doc` | **34.55** | +16.37 | 68.85 | +5.77 | 7.28 | 0.744 (29/3900) | 6.19 |
| `whisper_large_v3 (VCB frozen baseline)` | `vcb_raw_baseline` | **27.27** | — | 74.62 | — | 6.93 | 0.000 (0/3900) | — |
| `assemblyai_universal_3_5_pro (VCB frozen baseline)` | `vcb_raw_baseline` | **27.27** | — | 72.69 | — | 3.78 | 0.026 (1/3900) | — |
| `mistral_voxtral_mini_transcribe_2 (VCB frozen baseline)` | `vcb_raw_baseline` | **27.27** | — | 72.69 | — | 6.25 | 0.000 (0/3900) | — |
| `qwen3_asr_0_6b__tier1_doc` | `tier1_doc` | **27.27** | — | 66.15 | — | 6.90 | 0.000 (0/3900) | 6.28 |
| `modal_nvidia_parakeet_tdt_0_6b_v3 (VCB frozen baseline)` | `vcb_raw_baseline` | **18.18** | — | 64.62 | — | 10.05 | 0.000 (0/3900) | — |
| `qwen3_asr_0_6b__no_doc` | `no_doc` | **18.18** | — | 63.08 | — | 7.05 | 0.026 (1/3900) | 6.09 |
| `granite_speech_4_1_2b__no_doc` | `no_doc` | **16.36** | — | 66.15 | — | 10.14 | 0.000 (0/3900) | 7.02 |
| `granite_4_0_1b_speech__no_doc` | `no_doc` | **16.36** | — | 63.85 | — | 14.31 | 0.000 (0/3900) | 9.25 |
| `granite_speech_5_0_2b__no_doc` | `no_doc` | **14.55** | — | 61.92 | — | 9.75 | 0.000 (0/3900) | 7.44 |
| `rumble_2_flash__no_doc` | `no_doc` | **14.55** | — | 44.62 | — | 37.59 | 0.000 (0/3900) | 3.15 |
| `moss_transcribe_diarize__tier1_doc` | `tier1_doc` | **12.73** | — | 60.77 | — | 39.69 | 0.000 (0/3900) | 11.58 |
| `moss_transcribe_diarize__no_doc` | `no_doc` | **10.91** | — | 58.08 | — | 36.87 | 0.026 (1/3900) | 10.87 |
| `moss_transcribe_diarize__k15_doc` | `k15_doc` | **10.91** | +0.00 | 31.15 | -26.93 | 71.69 | 0.077 (3/3900) | 11.9 |
| `ark_asr_0_6b__no_doc` | `no_doc` | **9.09** | — | 33.46 | — | 38.83 | 0.026 (1/3900) | 3.8 |
| `ark_asr_0_6b__k15_doc` | `k15_doc` | **5.45** | -3.64 | 22.31 | -11.15 | 49.28 | 0.000 (0/3900) | 3.28 |
| `ark_asr_0_6b__tier1_doc` | `tier1_doc` | **5.45** | — | 18.46 | — | 54.56 | 0.000 (0/3900) | 3.13 |
| `rumble_2_flash__k15_doc` | `k15_doc` | **5.45** | -9.10 | 12.31 | -32.31 | 66.36 | 0.026 (1/3900) | 0.56 |
| `granite_speech_5_0_2b__k15_doc` | `k15_doc` | **3.64** | -10.91 | 31.54 | -30.38 | 88.31 | 3.205 (125/3900) | 5.98 |
| `granite_speech_5_0_2b__tier1_doc` | `tier1_doc` | **3.64** | — | 30.00 | — | 63.81 | 0.000 (0/3900) | 6.91 |
| `rumble_2_flash__tier1_doc` | `tier1_doc` | **1.82** | — | 3.08 | — | 76.44 | 0.000 (0/3900) | 0.52 |
| `fun_asr_nano__no_doc` | `no_doc` | **0.00** | — | 0.38 | — | 83.84 | 0.000 (0/3900) | 0.74 |
| `granite_speech_4_1_2b__tier1_doc` | `tier1_doc` | **0.00** | — | 0.38 | — | 88.54 | 0.000 (0/3900) | 1.71 |
| `granite_4_0_1b_speech__tier1_doc` | `tier1_doc` | **0.00** | — | 0.00 | — | 80.37 | 0.000 (0/3900) | 3.81 |
| `fun_asr_nano__k15_doc` | `k15_doc` | **0.00** | +0.00 | 0.00 | -0.38 | 80.53 | 0.000 (0/3900) | 1.59 |
| `fun_asr_nano__tier1_doc` | `tier1_doc` | **0.00** | — | 0.00 | — | 80.56 | 0.000 (0/3900) | 1.6 |

## 2. Paired Clip-Level TSR Flips (`no_doc` → `k15_doc`)

### `ark_asr_0_6b`: **+0** clips fixed (`FAIL → PASS`), **-2** regressions (`PASS → FAIL`)
- **REGRESSED `technical_it_dev_002`**: `iptables -A INPUT -s 10.41.8.9 -j DROP` (got: `500.41.8.9-J drop`), `50051` (got: `port 500.41.8.9-J`)
- **REGRESSED `technical_it_dev_007`**: `--rollback` (got: `rollback`), `READ_REPLICA_HOST` (got: ``), `v5.7.13` (got: ``)

### `fun_asr_nano`: **+0** clips fixed (`FAIL → PASS`), **-0** regressions (`PASS → FAIL`)

### `granite_speech_5_0_2b`: **+2** clips fixed (`FAIL → PASS`), **-8** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_007`**: `v5.7.13` (was: `v5.17.13`)
- **FIXED `technical_it_dev_052`**: `198.51.100.33` (was: `198.5 1 1 0 0 dot 3 3`)
- **REGRESSED `technical_it_dev_001`**: `--plan` (got: `plan`), `v3.1.9` (got: ``)
- **REGRESSED `technical_it_dev_008`**: `v2.3.7` (got: `v2.3.5`)
- **REGRESSED `technical_it_dev_014`**: `--down` (got: `rollback`)
- **REGRESSED `technical_it_dev_022`**: `npm run deploy -- --target staging --change-ticket CHG-2620` (got: `npm run deploy -- --target staging --change-ticket chg-2608`)
- **REGRESSED `technical_it_dev_029`**: `kubectl rollout status deploy/payment-api --timeout=90s` (got: `payment api is half rolled out`), `--preview-only` (got: `preview`), `v4.9.1` (got: `version 4.10.0`), `37271` (got: `the port`)
- **REGRESSED `technical_it_dev_037`**: `kubectl cordon node-17 --dry-run=server` (got: `drive run says the node is actually schedulable`), `23378` (got: `port-2337`), `https://status.cobaltgrid.example.net/incidents/COBALT-2377` (got: `https colon slash slash status.cobaltgrid.example.net/incidents/COBALT-2369`)
- **REGRESSED `technical_it_dev_042`**: `SCHEMA_LOCK_OWNER` (got: ``), `v5.4.24` (got: ``), `db/migrate/20260506_add_payroll_code.rb` (got: `db slash migrate slash console dot summitdesk dot example dot com slash dashboard dash url slash 2649`), `rails db:migrate VERSION=202605061204 SCOPE=payroll` (got: ``), `--revert-last` (got: ``), `https://console.summitdesk.example.com/dashboard-url/2649` (got: `https ps colon slash slash console dot summitdesk dot example dot com slash dashboard dash url slash 2649`)
- **REGRESSED `technical_it_dev_055`**: `https://health.deltaforge.example.org/probes/billing/ready` (got: `https://health.deltaforge.example.org/probes/billing/release.json`), `npm run validate -- --config release.json --profile production` (got: `release.json double-profile production`)

### `moss_transcribe_diarize`: **+3** clips fixed (`FAIL → PASS`), **-3** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_003`**: `ALLOWLIST_CIDR` (was: `all caps allow list underscore C I D R`)
- **FIXED `technical_it_dev_020`**: `https://health.polargate.example.net/probes/admin/ready` (was: `https://health.polargate-example.net/probe/admin/ready/`), `curl -f https://status.atlas.com/health` (was: `curl -f https://status atlas.com/health`)
- **FIXED `technical_it_dev_036`**: `gcloud run deploy checkout-api --region us-central1 --tag canary` (was: `Run gcloud or run deploy Check out --API --region US --central --one --tag canary`), `--no-promote` (was: `only with -- no --promote added`), `hotfix/billing-ledger` (was: `hotfix/bailing-ledger`)
- **REGRESSED `technical_it_dev_007`**: `--rollback` (got: ``), `READ_REPLICA_HOST` (got: ``), `v5.7.13` (got: `updated schema`)
- **REGRESSED `technical_it_dev_014`**: `--down` (got: `--&gt;`), `DB_MIGRATION_LOCK` (got: ``), `v2.13.13` (got: ``), `schema/patches/v4_2_0.yaml` (got: ``)
- **REGRESSED `technical_it_dev_052`**: `config/edge/proxy-overrides.toml` (got: `config/edge/proxy- overwrites dot TOML dash between proxy and overwrites`)

### `musci_asr_qwen`: **+7** clips fixed (`FAIL → PASS`), **-3** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_008`**: `kubectl rollout status deploy/payment-api` (was: `kube cutoff rollout status deploy slash payment dash api`)
- **FIXED `technical_it_dev_020`**: `https://health.polargate.example.net/probes/admin/ready` (was: `https: //health.poligate.example.net/probe/admin/ready`)
- **FIXED `technical_it_dev_025`**: `parseClaimId` (was: `camel case pass claim id`)
- **FIXED `technical_it_dev_026`**: `https://admin.pinevector.besimple.com/orgs/riverbend/users` (was: `h t t p s colon slash slash admin dot pinevector dot b simple dot com slash orgs slash Riverbend slash users`)
- **FIXED `technical_it_dev_036`**: `gcloud run deploy checkout-api --region us-central1 --tag canary` (was: `gcloud or run deploy, check out dash api double dash region us dash central one double dash tag canary`)
- **FIXED `technical_it_dev_047`**: `https://admin.signalpost.besimple.ai/orgs/careline/scim` (was: `https colon slash slash admin dot signalpost dot be simple dot ai slash orgs slash caroline slash scim`)
- **FIXED `technical_it_dev_054`**: `jules-cade@orbitqueue.example.com` (was: `jules dash cade at orbitq dot example dot com`)
- **REGRESSED `technical_it_dev_002`**: `iptables -A INPUT -s 10.41.8.9 -j DROP` (got: `iptables -A INPUT -s 10.41.8.3 -j DROP`)
- **REGRESSED `technical_it_dev_015`**: `gcloud run deploy checkout-api --region us-central1` (got: `gcloud run deploy checkout-api region us-central1`)
- **REGRESSED `technical_it_dev_033`**: `SAML_CALLBACK_URL` (got: `all caps SAML callback URL`)

### `oruk_fourier_2b`: **+9** clips fixed (`FAIL → PASS`), **-2** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_025`**: `parseClaimId` (was: `camel case pass claim id`)
- **FIXED `technical_it_dev_026`**: `https://admin.pinevector.besimple.com/orgs/riverbend/users` (was: `https colon slash slash admin dot pinevector dot bsimple dot com slash orgs slash Riverbend slash users`)
- **FIXED `technical_it_dev_027`**: `reports/release/canary-summary.json` (was: `report slash release slash canary dash summary dot json`)
- **FIXED `technical_it_dev_031`**: `/etc/edge/proxy.toml` (was: `slash etc slash edge slash proxy dot yaml`)
- **FIXED `technical_it_dev_033`**: `https://admin.gearroute.example.com/workspaces/fleetwest/roles` (was: `https: //admin. Gearrow. Example. Com /workspaces /fleet west /roles`)
- **FIXED `technical_it_dev_040`**: `arun.patel+ops@opsmail.example.net` (was: `a r u n dot p a t e l plus o p s at opsmel dot example dot net`)
- **FIXED `technical_it_dev_041`**: `artifacts/healthcheck/summary.csv` (was: `artifacts slash health check slash summary dot csv`)
- **FIXED `technical_it_dev_047`**: `https://admin.signalpost.besimple.ai/orgs/careline/scim` (was: `https colon slash slash admin dot signalpost dot be simple dot ai slash orgs slash caroline slash s c i m`)
- **FIXED `technical_it_dev_054`**: `jules-cade@orbitqueue.example.com` (was: `jules dash cade at orbitq dot example dot com`)
- **REGRESSED `technical_it_dev_015`**: `gcloud run deploy checkout-api --region us-central1` (got: `gcloud run deploy checkout-api region us-central1`)
- **REGRESSED `technical_it_dev_022`**: `npm run deploy -- --target staging --change-ticket CHG-2620` (got: `npm run deploy double dash double dash target staging double dash change ticket CHG two six two zero`)

### `orukqwen_asr_1_7b`: **+13** clips fixed (`FAIL → PASS`), **-7** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_006`**: `https://health.partscrate.example.net/probes/checkout/live` (was: `https colon slash slash health dot parsecat dot example dot net slash probes slash checkout slash live`), `reports/release/v2.8.1.json` (was: `reports slash release slash b two dot eight dot one dot json`)
- **FIXED `technical_it_dev_009`**: `aws wafv2 update-ip-set --name blocklist` (was: `AWS WAFB2 update dash ip dash set double dash name block list`), `203.0.113.19` (was: `2.0.3.0.1.13.19`), `https://status.greyhaven.example.org/incidents/GHV-1425` (was: `https: colon slash slash status. grayhaven. example. org slash incident slash ghv dash one four two five`)
- **FIXED `technical_it_dev_016`**: `kubectl cordon node-17` (was: `Kubert Cordon node dash one seven`), `https://status.fixledger.example.net/incidents/LEDGER-1663` (was: `https colon slash slash status dot fixledger dot example dot net slash incident slash ledger dash one six six three`)
- **FIXED `technical_it_dev_019`**: `samira.ops+scim@bench.besimple.com` (was: `samira.dot.ops plus scim at bench.bsimple.com`)
- **FIXED `technical_it_dev_020`**: `https://health.polargate.example.net/probes/admin/ready` (was: `https: //health.poligate.example.net/probe/admin/ready`)
- **FIXED `technical_it_dev_025`**: `parseClaimId` (was: `camel case pass claim id`)
- **FIXED `technical_it_dev_026`**: `https://admin.pinevector.besimple.com/orgs/riverbend/users` (was: `h t t p s colon slash slash admin dot pinevector dot b simple dot com slash orgs slash riverbend slash users`)
- **FIXED `technical_it_dev_033`**: `https://admin.gearroute.example.com/workspaces/fleetwest/roles` (was: `https: //admin.gearout.example.com /workspaces /fleet west /roles`)
- **FIXED `technical_it_dev_040`**: `arun.patel+ops@opsmail.example.net` (was: `a r u n. P a t e l plus o p s at opsml. Example. Net`)
- **FIXED `technical_it_dev_041`**: `curl -f https://status.atlas.com/health --retry 3` (was: `curl -f https: //status.atlas.com/health-double-retry-three-once`)
- **REGRESSED `technical_it_dev_002`**: `iptables -A INPUT -s 10.41.8.9 -j DROP` (got: `iptables -A INPUT -s 10.41.8.17 -j DROP`)
- **REGRESSED `technical_it_dev_003`**: `ALLOWLIST_CIDR` (got: `all caps allow list underscore cidr`)
- **REGRESSED `technical_it_dev_015`**: `gcloud run deploy checkout-api --region us-central1` (got: `gcloud run deploy checkout-api region us-central1`)
- **REGRESSED `technical_it_dev_031`**: `172.25.89.109` (got: `172.25.89.101`)
- **REGRESSED `technical_it_dev_036`**: `--no-promote` (got: `no promote`), `192.0.2.27` (got: `192.0.0.2.27`)
- **REGRESSED `technical_it_dev_038`**: `203.0.113.29` (got: `203 dot o dot one one three dot two nine`)
- **REGRESSED `technical_it_dev_050`**: `kubectl rollout status deploy/payment-api --timeout=120s` (got: `kubectl rollout status deploy/payment-api-timeout=120s`)

### `qwen3_asr_0_6b`: **+10** clips fixed (`FAIL → PASS`), **-1** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_006`**: `https://health.partscrate.example.net/probes/checkout/live` (was: `https://health.parscrat.example.net/probes/checkout/live`), `reports/release/v2.8.1.json` (was: `reports/release/b2. 8. 1. JSON`)
- **FIXED `technical_it_dev_019`**: `samira.ops+scim@bench.besimple.com` (was: `samira.ops+scim@bench.bsimple.com`), `https://admin.polargate.example.com/tenants/northstar/scim` (was: `https://admin.pollergate.example.com/tenants/northstar/scim/now`)
- **FIXED `technical_it_dev_020`**: `https://health.polargate.example.net/probes/admin/ready` (was: `https://health.poligate.example.net/probe/admin/ready`)
- **FIXED `technical_it_dev_033`**: `https://admin.gearroute.example.com/workspaces/fleetwest/roles` (was: `HTTPS colon slash slash admin dot gearout dot example dot com slash workspaces slash fleetwest slash rows`), `--role` (was: `double dash row`)
- **FIXED `technical_it_dev_038`**: `BGP_PEER_ASN` (was: `all caps BGP peer ASN`), `config/gateways/west-region.json` (was: `config/ gateways/ west/ region.json`)
- **FIXED `technical_it_dev_040`**: `arun.patel+ops@opsmail.example.net` (was: `arun dot patel plus ops at opsmell dot example dot net`)
- **FIXED `technical_it_dev_047`**: `https://admin.signalpost.besimple.ai/orgs/careline/scim` (was: `HTTPS colon slash slash admin. Signalpost. B simple. Ai orgs careline scm`)
- **FIXED `technical_it_dev_052`**: `HEALTHCHECK_PORT` (was: `all caps health check_underscore_port4_port58074`), `config/edge/proxy-overrides.toml` (was: `config/edge/proxy-override.tmpl`)
- **FIXED `technical_it_dev_054`**: `jules-cade@orbitqueue.example.com` (was: `jules dash cade at orbitq dot example dot com`)
- **FIXED `technical_it_dev_055`**: `https://health.deltaforge.example.org/probes/billing/ready` (was: `https://health.deltaforge.example.org/probes/billing-ready`), `npm run validate -- --config release.json --profile production` (was: `npm run validate-double-dash-config-release.json, double-dash-profile-production`)
- **REGRESSED `technical_it_dev_002`**: `iptables -A INPUT -s 10.41.8.9 -j DROP` (got: `iptables -A input -s 10.41.8.3 -j DROP`)

### `qwen3_asr_1_7b`: **+14** clips fixed (`FAIL → PASS`), **-8** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_003`**: `ALLOWLIST_CIDR` (was: `all caps allow list underscore cidr`)
- **FIXED `technical_it_dev_006`**: `https://health.partscrate.example.net/probes/checkout/live` (was: `https: //health.parscraat.example.net/probes/checkout/live`), `python scripts/check_release.py --strike` (was: `python scripts/check_release.py --from feature/clinic-intake`), `reports/release/v2.8.1.json` (was: `reports/release/b2.8.1.json`)
- **FIXED `technical_it_dev_008`**: `kubectl rollout status deploy/payment-api` (was: `kube cutoff rollout status deploy slash payment dash api`)
- **FIXED `technical_it_dev_012`**: `https://admin.stocklane.example.org/accounts/scim/setup` (was: `https colon slash slash admin dot stockland dot example dot org slash accounts slash s c i m slash setup`), `.env.provision.local` (was: `dot n dot provision dot local`)
- **FIXED `technical_it_dev_020`**: `https://health.polargate.example.net/probes/admin/ready` (was: `https: //health.poligate.example.net/probe/admin/ready`)
- **FIXED `technical_it_dev_025`**: `parseClaimId` (was: `camel case pass claim id`)
- **FIXED `technical_it_dev_026`**: `https://admin.pinevector.besimple.com/orgs/riverbend/users` (was: `https colon slash slash admin dot pinevector dot b simple dot com slash orgs slash riverbend slash users`)
- **FIXED `technical_it_dev_032`**: `pnpm vitest run src/billing/ledger.test.ts --coverage` (was: `pnpm vitest run src/slash/billing/_ledger.test.ts --coverage 1`), `--testNamePattern` (was: `--test-name-pattern`), `src/billing/__tests__/invoice-ledger.test.ts` (was: `src/slash/billing/_tests/_tests/invoice-ledger.test.ts`)
- **FIXED `technical_it_dev_033`**: `https://admin.gearroute.example.com/workspaces/fleetwest/roles` (was: `https: //admin.gearout.example.com /workspaces /fleetwest /roles`)
- **FIXED `technical_it_dev_040`**: `arun.patel+ops@opsmail.example.net` (was: `A R U N. P A T E L plus O P S at opsml. Example. Net`)
- **REGRESSED `technical_it_dev_002`**: `iptables -A INPUT -s 10.41.8.9 -j DROP` (got: `iptables -A INPUT -s 10.41.8.3 -j DROP`)
- **REGRESSED `technical_it_dev_015`**: `gcloud run deploy checkout-api --region us-central1` (got: `gcloud run deploy checkout-api_region us-central1`), `--dry-run` (got: `dry-run`)
- **REGRESSED `technical_it_dev_029`**: `--preview-only` (got: `preview only`)
- **REGRESSED `technical_it_dev_031`**: `172.25.89.109` (got: `172.25.89.101`)
- **REGRESSED `technical_it_dev_036`**: `192.0.2.27` (got: `192.0.0.2.27`)
- **REGRESSED `technical_it_dev_045`**: `172.30.94.114` (got: `172 that 30 that 94 that 114`), `ip route add 10.42.0.0/16 via 10.0.0.1 table claims-east` (got: `ip route add 10 that 42 that 0 that 0 slash 16 via 10 that 0 that 0 that 1 table claims dash east`)
- **REGRESSED `technical_it_dev_050`**: `kubectl rollout status deploy/payment-api --timeout=120s` (got: `kubectl rollout status deploy/payment-api-timeout=120s`)
- **REGRESSED `technical_it_dev_052`**: `58074` (got: `458074`)

### `rumble_2_flash`: **+2** clips fixed (`FAIL → PASS`), **-7** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_010`**: `10.23.43.63` (was: ``), `42428` (was: ``), `SERVICE_PORT` (was: ``)
- **FIXED `technical_it_dev_031`**: `/etc/edge/proxy.toml` (was: `/etc/hedge/proxy.toml`)
- **REGRESSED `technical_it_dev_002`**: `iptables -A INPUT -s 10.41.8.9 -j DROP` (got: ``), `192.0.2.17` (got: ``), `50051` (got: ``)
- **REGRESSED `technical_it_dev_003`**: `198.51.100.18` (got: ``), `51840` (got: ``), `ALLOWLIST_CIDR` (got: ``), `config/network/zone-east.yaml` (got: ``), `ip route add 10.42.0.0/16 via 10.0.0.1` (got: ``), `network route aggregation` (got: ``)
- **REGRESSED `technical_it_dev_013`**: `v7.10.40` (got: ``), `https://health.stocklane.example.com/warehouse/api/ready` (got: ``), `npm run validate -- --config release.json` (got: ``)
- **REGRESSED `technical_it_dev_021`**: `--revert-last` (got: ``), `DATABASE_URL` (got: ``), `v6.1.1` (got: ``), `db/migrate/1842_create_payroll_audit.rb` (got: `The migration file`), `rails db:migrate VERSION=20260506124` (got: `The migration`)
- **REGRESSED `technical_it_dev_022`**: `npm run deploy -- --target staging --change-ticket CHG-2620` (got: ``), `--dry-run` (got: ``), `v5.7.3` (got: ``), `RELEASE_CHANNEL` (got: ``)
- **REGRESSED `technical_it_dev_042`**: `CreatePayrollAuditTable` (got: ``), `SCHEMA_LOCK_OWNER` (got: ``), `v5.4.24` (got: ``), `db/migrate/20260506_add_payroll_code.rb` (got: ``), `rails db:migrate VERSION=202605061204 SCOPE=payroll` (got: ``), `--revert-last` (got: ``), `https://console.summitdesk.example.com/dashboard-url/2649` (got: ``)
- **REGRESSED `technical_it_dev_055`**: `v5.16.36` (got: ``), `https://health.deltaforge.example.org/probes/billing/ready` (got: ``), `npm run validate -- --config release.json --profile production` (got: ``), `--profile` (got: ``)

### `voxtral_mini_3b`: **+7** clips fixed (`FAIL → PASS`), **-2** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_009`**: `https://status.greyhaven.example.org/incidents/GHV-1425` (was: `HTTPS colon slash slash status dot grayhaven dot example dot org slash incident slash GHV dash 1425`)
- **FIXED `technical_it_dev_020`**: `https://health.polargate.example.net/probes/admin/ready` (was: `HTTPS colon slash slash health.poligate.example.net slash probe slash admin slash ready`)
- **FIXED `technical_it_dev_021`**: `rails db:migrate VERSION=20260506124` (was: `rails db call and migrate version equals 20260506124`)
- **FIXED `technical_it_dev_026`**: `https://admin.pinevector.besimple.com/orgs/riverbend/users` (was: `HTTPS colon slash slash admin.pinevector.b-simple.com slash orgs slash Riverbend slash users`)
- **FIXED `technical_it_dev_033`**: `devon.kline+idp@technicalmail.example.org` (was: `DEVON.KLIN plus IDP at technical mail dot example dot org`)
- **FIXED `technical_it_dev_051`**: `192.0.2.32` (was: `192.0.2.3 to`)
- **FIXED `technical_it_dev_054`**: `jules-cade@orbitqueue.example.com` (was: `J-U-L-E-S dash C-A-D-E at orbit Q dot example dot com`)
- **REGRESSED `technical_it_dev_003`**: `ALLOWLIST_CIDR` (got: `all caps allow list underscore CIDR`)
- **REGRESSED `technical_it_dev_015`**: `gcloud run deploy checkout-api --region us-central1` (got: `gcloud run deploy checkout API double dash region US dash central 1`)

