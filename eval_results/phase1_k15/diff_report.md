# Document-Grounded Evaluation Report (`55` clips, `k15_doc`)

## 1. Unified Leaderboard (Sorted by TSR)

| System | Condition | TSR (%) | Δ TSR | CTEM (%) | Δ CTEM | WER (%) | DHR (%) | Med Latency (s) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `gemini_3_5_flash__k15_doc` | `k15_doc` | **96.36** | +50.91 | 99.23 | +17.69 | 1.82 | 0.000 (0/3900) | 7.8 |
| `openai_gpt_audio_1_5__k15_doc` | `k15_doc` | **96.36** | +49.09 | 99.23 | +18.46 | 2.10 | 0.026 (1/3900) | 5.23 |
| `openai_gpt_audio_mini__k15_doc` | `k15_doc` | **81.82** | +45.46 | 95.77 | +18.85 | 5.42 | 0.000 (0/3900) | 3.89 |
| `gemini_transcribe_1__no_doc` | `no_doc` | **47.27** | — | 82.69 | — | 2.77 | 0.051 (2/3900) | 1.91 |
| `gemini_transcribe_1__k15_doc` | `k15_doc` | **47.27** | +0.00 | 82.69 | +0.00 | 2.77 | 0.051 (2/3900) | 1.56 |
| `openai_gpt_audio_1_5__no_doc` | `no_doc` | **47.27** | — | 80.77 | — | 2.77 | 0.103 (4/3900) | 4.62 |
| `gemini_3_5_flash__no_doc` | `no_doc` | **45.45** | — | 81.54 | — | 2.47 | 0.103 (4/3900) | 7.92 |
| `openai_gpt_transcribe (VCB frozen baseline)` | `vcb_raw_baseline` | **41.82** | — | 81.92 | — | 7.03 | 0.000 (0/3900) | — |
| `deepgram_nova3 (VCB frozen baseline)` | `vcb_raw_baseline` | **41.82** | — | 76.54 | — | 9.90 | 0.000 (0/3900) | — |
| `openai_gpt_audio_mini__no_doc` | `no_doc` | **36.36** | — | 76.92 | — | 8.46 | 0.000 (0/3900) | 3.86 |
| `whisper_large_v3 (VCB frozen baseline)` | `vcb_raw_baseline` | **27.27** | — | 74.62 | — | 6.93 | 0.000 (0/3900) | — |
| `assemblyai_universal_3_5_pro (VCB frozen baseline)` | `vcb_raw_baseline` | **27.27** | — | 72.69 | — | 3.78 | 0.026 (1/3900) | — |
| `mistral_voxtral_mini_transcribe_2 (VCB frozen baseline)` | `vcb_raw_baseline` | **27.27** | — | 72.69 | — | 6.25 | 0.000 (0/3900) | — |
| `modal_nvidia_parakeet_tdt_0_6b_v3 (VCB frozen baseline)` | `vcb_raw_baseline` | **18.18** | — | 64.62 | — | 10.05 | 0.000 (0/3900) | — |

## 2. Paired Clip-Level TSR Flips (`no_doc` → `k15_doc`)

### `gemini_3_5_flash`: **+28** clips fixed (`FAIL → PASS`), **-0** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_003`**: `51840` (was: `port 5140`)
- **FIXED `technical_it_dev_005`**: `lio.quill@access-mail.example.org` (was: `lio.kyrill@access-mail.example.org`), `https://admin.partscrate.besimple.ai/users/invite/batch-7` (was: `https://admin.pathcreate.bsimple.ai/users/invite/batch-7`)
- **FIXED `technical_it_dev_006`**: `https://health.partscrate.example.net/probes/checkout/live` (was: `https://health.parscrat.example.net/probe/checkout/live`), `python scripts/check_release.py --strike` (was: `python scripts/check_release.py --strike-from`)
- **FIXED `technical_it_dev_009`**: `https://status.greyhaven.example.org/incidents/GHV-1425` (was: `https://status.grayhaven.example.org/incidents/ghv-1425`)
- **FIXED `technical_it_dev_011`**: `tests/auth/login.spec.ts` (was: `test/auth/login.spec.ts`)
- **FIXED `technical_it_dev_012`**: `.env.provision.local` (was: `dev.provision.local`)
- **FIXED `technical_it_dev_014`**: `schema/patches/v4_2_0.yaml` (was: `schema/patches/v4_2_0.yml`)
- **FIXED `technical_it_dev_017`**: `EDGE_GATEWAY_IP` (was: `H_GATEWAY_IP`), `ops/router.d/tenant-7.json` (was: `etc/router.d/tenant-7.json`), `dig edge.internal.atlas +short` (was: `dig h.internal.atlas +short`)
- **FIXED `technical_it_dev_018`**: `pytest tests/claims/test_parser.py -k denial` (was: `pytest test/claims/test_parser.py -k denial`), `test/clinic/referral_test.py` (was: `test/cleaning/referral_test.py`), `https://issues.freightforge.example.org/tickets/FF-1765` (was: `https://issues.brightfort.org/tickets/ff-1765`)
- **FIXED `technical_it_dev_019`**: `SCRIM_BASE_URL` (was: `SCIM_BASE_URL`)

### `gemini_transcribe_1`: **+0** clips fixed (`FAIL → PASS`), **-0** regressions (`PASS → FAIL`)

### `openai_gpt_audio_1_5`: **+27** clips fixed (`FAIL → PASS`), **-0** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_005`**: `lio.quill@access-mail.example.org` (was: `lio.quril@access-mail.example.org`), `ACCOUNT_REGION` (was: `ALLCAPS ACCOUNTS_REGION`), `https://admin.partscrate.besimple.ai/users/invite/batch-7` (was: `https://admin.passcreate.bsimple.ai/users/invite/badge-7`)
- **FIXED `technical_it_dev_006`**: `https://health.partscrate.example.net/probes/checkout/live` (was: `https://health.parscrat.example.net/probes/checkout/live`), `python scripts/check_release.py --strike` (was: `python scripts/check_release.py --strike-from`), `feature/clinic-intake` (was: `features/clinic-intake`)
- **FIXED `technical_it_dev_009`**: `https://status.greyhaven.example.org/incidents/GHV-1425` (was: `https://status.greyhaven.example.org/incident/GHV-1425`)
- **FIXED `technical_it_dev_011`**: `https://issues.fixledger.example.com/browse/LEDGER-1527` (was: `https://issues.ledger.example.com/browse/LEDGER-1527`)
- **FIXED `technical_it_dev_013`**: `npm run validate -- --config release.json` (was: `npm run validate --config release.json`)
- **FIXED `technical_it_dev_015`**: `DEPLOY_REGION` (was: `APP_DEPLOY_REGION`)
- **FIXED `technical_it_dev_016`**: `https://status.fixledger.example.net/incidents/LEDGER-1663` (was: `https://status.fixedledger.example.net/incidents/ledger-1663`)
- **FIXED `technical_it_dev_017`**: `EDGE_GATEWAY_IP` (was: `APP_GATEWAY_IP`)
- **FIXED `technical_it_dev_018`**: `pytest tests/claims/test_parser.py -k denial` (was: `pytest tests/claim/test_parser.py -k denial`), `test/clinic/referral_test.py` (was: `tests/claiming/referral_test.py`), `https://issues.freightforge.example.org/tickets/FF-1765` (was: `https://issues.frightforge.example.org/tickets/FF-1765`)
- **FIXED `technical_it_dev_019`**: `samira.ops+scim@bench.besimple.com` (was: `samira.ops+scim@bench.bsimple.com`), `SCRIM_BASE_URL` (was: `SCIM_BASE_URL`), `https://admin.polargate.example.com/tenants/northstar/scim` (was: `https://admin.polar-gate.example.com/tenants/northstar/scim`)

### `openai_gpt_audio_mini`: **+26** clips fixed (`FAIL → PASS`), **-1** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_006`**: `https://health.partscrate.example.net/probes/checkout/live` (was: `https colon slash slash health dot parsegrad dot example dot net slash probes slash checkout slash live`), `feature/clinic-intake` (was: `features slash clinic dash intake`)
- **FIXED `technical_it_dev_009`**: `https://status.greyhaven.example.org/incidents/GHV-1425` (was: `https colon slash slash status dot greyhaven dot example dot org slash incident slash GHV dash 1425`)
- **FIXED `technical_it_dev_010`**: `10.23.43.63` (was: `1 0 dot C 3 dot 4 3 dot 6 3`)
- **FIXED `technical_it_dev_011`**: `pnpm vitest run src/billing/ledger.test.ts` (was: `pm slash pm slash vitest run src slash billing slash ledger dot test dot ts`), `tests/auth/login.spec.ts` (was: `test slash auth slash login dot spec dot ts`)
- **FIXED `technical_it_dev_013`**: `npm run validate -- --config release.json` (was: `npm run validate --config release.json`)
- **FIXED `technical_it_dev_016`**: `https://status.fixledger.example.net/incidents/LEDGER-1663` (was: `https colon slash slash status dot fixedledger dot example dot net slash incidents slash ledger dash one six six three`)
- **FIXED `technical_it_dev_017`**: `EDGE_GATEWAY_IP` (was: `all caps AGE underscore GATEWAY underscore IP`), `dig edge.internal.atlas +short` (was: `dig AGE dot internal dot atlas plus short`)
- **FIXED `technical_it_dev_018`**: `test/clinic/referral_test.py` (was: `tests slash cleaning slash referral underscore test dot py`), `https://issues.freightforge.example.org/tickets/FF-1765` (was: `https colon slash slash issues dot brightforge dot example dot org slash tickets slash FF dash 1765`)
- **FIXED `technical_it_dev_019`**: `samira.ops+scim@bench.besimple.com` (was: `samir.a.ops+scim@bench.besimple.com`)
- **FIXED `technical_it_dev_020`**: `https://health.polargate.example.net/probes/admin/ready` (was: `https colon slash slash health dot polargate dot example dot net slash probe slash admin slash ready`)
- **REGRESSED `technical_it_dev_055`**: `npm run validate -- --config release.json --profile production` (got: `npm run validate dash dash config release dot json dash dash profile production`)

