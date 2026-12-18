# Document-Grounded Evaluation Report (`55` clips, `k15_doc`)

## 1. Unified Leaderboard (Sorted by TSR)

| System | Condition | TSR (%) | Δ TSR | CTEM (%) | Δ CTEM | WER (%) | DHR (%) | Med Latency (s) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `openai_gpt_audio__k15_doc` | `k15_doc` | **96.36** | +52.72 | 99.23 | +18.46 | 2.91 | 0.000 (0/3900) | 6.17 |
| `gemini_3_5_flash_lite__k15_doc` | `k15_doc` | **45.45** | +21.81 | 83.85 | +12.31 | 4.26 | 0.026 (1/3900) | 1.94 |
| `openai_gpt_audio__no_doc` | `no_doc` | **43.64** | — | 80.77 | — | 3.94 | 0.000 (0/3900) | 5.49 |
| `openai_gpt_transcribe (VCB frozen baseline)` | `vcb_raw_baseline` | **41.82** | — | 81.92 | — | 7.03 | 0.000 (0/3900) | — |
| `deepgram_nova3 (VCB frozen baseline)` | `vcb_raw_baseline` | **41.82** | — | 76.54 | — | 9.90 | 0.000 (0/3900) | — |
| `whisper_large_v3 (VCB frozen baseline)` | `vcb_raw_baseline` | **27.27** | — | 74.62 | — | 6.93 | 0.000 (0/3900) | — |
| `assemblyai_universal_3_5_pro (VCB frozen baseline)` | `vcb_raw_baseline` | **27.27** | — | 72.69 | — | 3.78 | 0.026 (1/3900) | — |
| `mistral_voxtral_mini_transcribe_2 (VCB frozen baseline)` | `vcb_raw_baseline` | **27.27** | — | 72.69 | — | 6.25 | 0.000 (0/3900) | — |
| `gemini_3_5_flash_lite__no_doc` | `no_doc` | **23.64** | — | 71.54 | — | 5.32 | 0.000 (0/3900) | 2.33 |
| `modal_nvidia_parakeet_tdt_0_6b_v3 (VCB frozen baseline)` | `vcb_raw_baseline` | **18.18** | — | 64.62 | — | 10.05 | 0.000 (0/3900) | — |

## 2. Paired Clip-Level TSR Flips (`no_doc` → `k15_doc`)

### `gemini_3_5_flash_lite`: **+16** clips fixed (`FAIL → PASS`), **-4** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_001`**: `v3.1.9` (was: `v3.1.91`)
- **FIXED `technical_it_dev_005`**: `lio.quill@access-mail.example.org` (was: `lio.kyouill@access-mail.example.org`), `ACCOUNT_REGION` (was: `All Caps accounts_region`), `https://admin.partscrate.besimple.ai/users/invite/batch-7` (was: `https://admin.patreat.decimple.ai/users/invite/batch-7`)
- **FIXED `technical_it_dev_009`**: `aws wafv2 update-ip-set --name blocklist` (was: `AWSWAFB2 update-ip-set--double-name blocklist`), `https://status.greyhaven.example.org/incidents/GHV-1425` (was: `https://status.greyhaven.example.org/incident/ghv-1425`)
- **FIXED `technical_it_dev_013`**: `npm run validate -- --config release.json` (was: `npm run validate double-config release.json`)
- **FIXED `technical_it_dev_025`**: `npm test -- --grep auth --runInBand` (was: `NPM test -- --grep auth --running band`)
- **FIXED `technical_it_dev_029`**: `kubectl rollout status deploy/payment-api --timeout=90s` (was: `cube control roll out status deploy/payment-api--timeout=90s`), `--preview-only` (was: `--preview--only`), `v4.9.1` (was: `d4.9.1`)
- **FIXED `technical_it_dev_031`**: `EDGE_PROXY_TARGET` (was: `CAPS_EDGE_PROXY_TARGET`)
- **FIXED `technical_it_dev_032`**: `pnpm vitest run src/billing/ledger.test.ts --coverage` (was: `PNP VTest run SRC/billing/ledger.test.ts -- coverage`), `src/billing/__tests__/invoice-ledger.test.ts` (was: `SRC/billing/___tests__/invoice-ledger.test.ts`)
- **FIXED `technical_it_dev_036`**: `27859` (was: `427859`), `hotfix/billing-ledger` (was: `high fix/billing-ledger`)
- **FIXED `technical_it_dev_038`**: `BGP_PEER_ASN` (was: `all coredb_peer_asn`)
- **REGRESSED `technical_it_dev_003`**: `ALLOWLIST_CIDR` (got: `allow_list_cidr`)
- **REGRESSED `technical_it_dev_008`**: `kubectl rollout status deploy/payment-api` (got: `kube-cuttle roll out status deploy / payment - api`)
- **REGRESSED `technical_it_dev_021`**: `rails db:migrate VERSION=20260506124` (got: `rails, db colon migrate version equals 2026050606124`)
- **REGRESSED `technical_it_dev_037`**: `kubectl cordon node-17 --dry-run=server` (got: `cube control cordon node-17 --dry-run=server`)

### `openai_gpt_audio`: **+29** clips fixed (`FAIL → PASS`), **-0** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_005`**: `lio.quill@access-mail.example.org` (was: `lio.q.u.i.l.l@access-mail.example.org`), `https://admin.partscrate.besimple.ai/users/invite/batch-7` (was: `https://admin.passcreate.example.eu/users/invite/badge-7`)
- **FIXED `technical_it_dev_006`**: `https://health.partscrate.example.net/probes/checkout/live` (was: `https://health.parsegrad.example.net/probe/checkout/live`), `python scripts/check_release.py --strike` (was: `python scripts/check_release.py --strike-from`), `reports/release/v2.8.1.json` (was: `reports/release/b2.8.1.json`), `feature/clinic-intake` (was: `features/clinic-intake`)
- **FIXED `technical_it_dev_009`**: `https://status.greyhaven.example.org/incidents/GHV-1425` (was: `https://status.greyhaven.example.org/incident/ghv-1425`)
- **FIXED `technical_it_dev_010`**: `10.23.43.63` (was: `10.3.43.63`)
- **FIXED `technical_it_dev_011`**: `https://issues.fixledger.example.com/browse/LEDGER-1527` (was: `https://issues.ledger.example.com/browse/LEDGER-1527`)
- **FIXED `technical_it_dev_016`**: `https://status.fixledger.example.net/incidents/LEDGER-1663` (was: `https colon slash slash status dot fixedledger dot example dot net slash incident slash ledger dash one six six three`)
- **FIXED `technical_it_dev_017`**: `EDGE_GATEWAY_IP` (was: `all caps H underscore GATEWAY underscore IP`), `dig edge.internal.atlas +short` (was: `Run dig h.internal.atlas plus short`)
- **FIXED `technical_it_dev_018`**: `pytest tests/claims/test_parser.py -k denial` (was: `pytest tests/claims/test_parser.py -k denial_from_a_clean_checkout`), `test/clinic/referral_test.py` (was: `tests/cleaning/referral_test.py`), `https://issues.freightforge.example.org/tickets/FF-1765` (was: `https://issues.frightforge.example.org/tickets/FF-1765`)
- **FIXED `technical_it_dev_019`**: `samira.ops+scim@bench.besimple.com` (was: `samira.ops+scim@bench.bsimple.com`), `https://admin.polargate.example.com/tenants/northstar/scim` (was: `https://admin.polar-gate.example.com/tenants/northstar/scim`)
- **FIXED `technical_it_dev_020`**: `https://health.polargate.example.net/probes/admin/ready` (was: `https://health.pologate.example.net/probe/admin/ready`)

