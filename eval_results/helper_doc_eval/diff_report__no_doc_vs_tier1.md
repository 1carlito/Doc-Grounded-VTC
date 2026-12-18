# Document-Grounded Evaluation Report (`55` clips, `tier1_doc`)

## 1. Unified Leaderboard (Sorted by TSR)

| System | Condition | TSR (%) | Δ TSR | CTEM (%) | Δ CTEM | WER (%) | DHR (%) | Med Latency (s) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `openai_gpt_audio_1_5__no_doc` | `no_doc` | **50.91** | — | 83.08 | — | 3.00 | n/a | 10.19 |
| `openai_gpt_audio_1_5__tier1_doc` | `tier1_doc` | **50.91** | +0.00 | 83.08 | +0.00 | 3.58 | n/a | 11.06 |
| `gemini_transcribe_1__no_doc` | `no_doc` | **47.27** | — | 82.69 | — | 2.77 | n/a | 1.75 |
| `gemini_transcribe_1__tier1_doc` | `tier1_doc` | **47.27** | +0.00 | 82.69 | +0.00 | 2.77 | n/a | 1.59 |
| `gemini_3_5_flash__tier1_doc` | `tier1_doc` | **45.45** | +3.63 | 82.31 | +1.16 | 2.22 | n/a | 8.77 |
| `openai_gpt_transcribe (VCB frozen baseline)` | `vcb_raw_baseline` | **41.82** | — | 81.92 | — | 7.03 | n/a | — |
| `gemini_3_5_flash__no_doc` | `no_doc` | **41.82** | — | 81.15 | — | 3.02 | n/a | 10.08 |
| `deepgram_nova3 (VCB frozen baseline)` | `vcb_raw_baseline` | **41.82** | — | 76.54 | — | 9.90 | n/a | — |
| `openai_gpt_audio_mini__no_doc` | `no_doc` | **38.18** | — | 75.77 | — | 8.33 | n/a | 7.22 |
| `openai_gpt_audio_mini__tier1_doc` | `tier1_doc` | **36.36** | -1.82 | 78.08 | +2.31 | 9.11 | n/a | 6.83 |
| `whisper_large_v3 (VCB frozen baseline)` | `vcb_raw_baseline` | **27.27** | — | 74.62 | — | 6.93 | n/a | — |
| `assemblyai_universal_3_5_pro (VCB frozen baseline)` | `vcb_raw_baseline` | **27.27** | — | 72.69 | — | 3.78 | n/a | — |
| `mistral_voxtral_mini_transcribe_2 (VCB frozen baseline)` | `vcb_raw_baseline` | **27.27** | — | 72.69 | — | 6.25 | n/a | — |
| `modal_nvidia_parakeet_tdt_0_6b_v3 (VCB frozen baseline)` | `vcb_raw_baseline` | **18.18** | — | 64.62 | — | 10.05 | n/a | — |

## 2. Paired Clip-Level TSR Flips (`no_doc` → `tier1_doc`)

### `gemini_3_5_flash`: **+6** clips fixed (`FAIL → PASS`), **-4** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_003`**: `51840` (was: `port 5140`)
- **FIXED `technical_it_dev_010`**: `SERVICE_PORT` (was: `ALLCAPS_SERVICE_PORT`)
- **FIXED `technical_it_dev_012`**: `.env.provision.local` (was: `dev.provision.local`)
- **FIXED `technical_it_dev_014`**: `schema/patches/v4_2_0.yaml` (was: `schema/patches/v4_2_0.yml`)
- **FIXED `technical_it_dev_027`**: `reports/release/canary-summary.json` (was: `report/release/canary-summary.json`)
- **FIXED `technical_it_dev_028`**: `migrations/20260506_add_claim_index.sql` (was: `migration/20260506_add_claim_index.sql`)
- **REGRESSED `technical_it_dev_025`**: `parseClaimId` (got: `claimId`)
- **REGRESSED `technical_it_dev_032`**: `pnpm vitest run src/billing/ledger.test.ts --coverage` (got: `pnpm vitest run src/billing/ledger.test.ts --coverage 1`)
- **REGRESSED `technical_it_dev_040`**: `--sync-groups` (got: `--sync-groups-only`)
- **REGRESSED `technical_it_dev_051`**: `192.0.2.32` (got: `192.0.2.3`)

### `gemini_transcribe_1`: **+0** clips fixed (`FAIL → PASS`), **-0** regressions (`PASS → FAIL`)

### `openai_gpt_audio_1_5`: **+3** clips fixed (`FAIL → PASS`), **-3** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_025`**: `parseClaimId` (was: `camelCaseParseClaimId`)
- **FIXED `technical_it_dev_028`**: `migrations/20260506_add_claim_index.sql` (was: `migration/20260506_add_claim_index.sql`)
- **FIXED `technical_it_dev_039`**: `parseDenialCode` (was: `camelCaseParsnalCode`)
- **REGRESSED `technical_it_dev_003`**: `ALLOWLIST_CIDR` (got: `ALL_CAPS_ALLOWLIST_CIDR`)
- **REGRESSED `technical_it_dev_017`**: `EDGE_GATEWAY_IP` (got: `ALL CAPS H_GATEWAY_IP`), `dig edge.internal.atlas +short` (got: `dig h.internal.atlas +short`)
- **REGRESSED `technical_it_dev_049`**: `--rollback-to` (got: `double dash rollback dash two`)

### `openai_gpt_audio_mini`: **+2** clips fixed (`FAIL → PASS`), **-3** regressions (`PASS → FAIL`)
- **FIXED `technical_it_dev_004`**: `npm test -- --grep auth` (was: `npm test double dash double dash grep "auth once"`)
- **FIXED `technical_it_dev_022`**: `npm run deploy -- --target staging --change-ticket CHG-2620` (was: `npm run deploy --target staging --change-ticket CHG-2620`)
- **REGRESSED `technical_it_dev_007`**: `READ_REPLICA_HOST` (got: `ALL_CAPS_READ_REPLICA_HOST`)
- **REGRESSED `technical_it_dev_042`**: `db/migrate/20260506_add_payroll_code.rb` (got: `db slash migrate slash 20220605 underscore add underscore payroll underscore code dot rb`), `rails db:migrate VERSION=202605061204 SCOPE=payroll` (got: `rails db colon migrate version equals 20220605 061204 scope equals payroll`)
- **REGRESSED `technical_it_dev_052`**: `58074` (got: `port four five eight zero seven four`)

