# ClaimBridge Parser Support Notes

This repository contains the claim ingestion parser layer used by the ToolHarbor developer-support sandbox. The codebase is intentionally small enough for local reproduction of payer parsing defects, while still mirroring the production parser package layout. Most support tickets in this workspace involve claim status payloads, denial reason extraction, and regression tests for payer-specific edge cases.

## Repository layout

The parser package is under `claimbridge/claims/`, with regression coverage under `tests/claims/`. The following test files are commonly referenced in support notes and CI annotations:

```text
tests/claims/adjustment_parser_test.py
tests/claims/appeal_parser_test.py
tests/claims/auth_parser_test.py
tests/claims/batch_parser_test.py
tests/claims/claim_parser_test.py
tests/claims/denial_parser_test.py
tests/claims/eligibility_parser_test.py
tests/claims/enrollment_parser_test.py
tests/claims/payment_parser_test.py
tests/claims/payer_parser_test.py
tests/claims/prior_auth_parser_test.py
tests/claims/remit_parser_test.py
tests/claims/reversal_parser_test.py
tests/claims/status_parser_test.py
tests/claims/submission_parser_test.py
tests/claims/void_parser_test.py
```

Adjacent fixtures live in `tests/fixtures/claims/`. Golden JSON snapshots are regenerated only for parser contract changes, not for formatting-only edits. The support harness assumes fixture names match the parser family and payer slug.

## Local test command catalog

The commands below are the supported local reproductions for parser triage. They are intentionally explicit so that shell history, CI logs, and issue comments remain comparable across machines.

```bash
pytest tests/claims/test_parser.py -k adjustment --maxfail=1
pytest tests/claims/test_parser.py -k appeal --maxfail=1
pytest tests/claims/test_parser.py -k auth --maxfail=1
pytest tests/claims/test_parser.py -k batch --maxfail=1
pytest tests/claims/test_parser.py -k claim --maxfail=1
pytest tests/claims/test_parser.py -k denial --maxfail=1
pytest tests/claims/test_parser.py -k eligibility --maxfail=1
pytest tests/claims/test_parser.py -k enrollment --maxfail=1
pytest tests/claims/test_parser.py -k payment --maxfail=1
pytest tests/claims/test_parser.py -k payer --maxfail=1
pytest tests/claims/test_parser.py -k prior_auth --maxfail=1
pytest tests/claims/test_parser.py -k remit --maxfail=1
pytest tests/claims/test_parser.py -k reversal --maxfail=1
pytest tests/claims/test_parser.py -k status --maxfail=1
pytest tests/claims/test_parser.py -k submission --maxfail=1
pytest tests/claims/test_parser.py -k void --maxfail=1
```

The parser suite is also wired into the `tox -e py311-claims` environment. CI uses the same pytest invocation style but adds coverage output and JUnit XML paths under `build/test-results/claims/`.

## Pytest option reference

The support runner accepts the standard pytest options listed here. These flags are documented together because they are the ones most often copied into ticket notes and reproduction snippets.

| Flag | Typical use in this workspace |
| --- | --- |
| `-q` | Compact output for known failures |
| `-v` | Verbose node IDs for parser parametrization |
| `-s` | Preserve parser debug prints during fixture development |
| `-x` | Stop after the first failure |
| `-k` | Select tests by expression or parser family |
| `-m` | Select tests by marker |
| `--lf` | Re-run last failures from the local cache |
| `--ff` | Run previous failures before the rest of the suite |
| `--maxfail=1` | Stop after one failure while preserving pytest summary |
| `--tb=short` | Short traceback format for issue comments |
| `--tb=long` | Full traceback format for parser internals |
| `--disable-warnings` | Suppress dependency warnings in support logs |
| `--capture=no` | Disable output capture for fixture inspection |
| `--durations=10` | Show the ten slowest tests |
| `--junitxml=build/test-results/claims.xml` | Emit CI-compatible XML |
| `--cov=claimbridge.claims` | Measure parser package coverage |

Markers are defined in `pytest.ini`. The `claims`, `payer`, `slow`, and `snapshot` markers are stable; experimental markers are not used in support tickets.

## Parser symbol index

The claim parser module exposes small functions rather than a large parser class. The following symbols are considered public within the support workspace and may appear in stack traces, coverage reports, or issue links:

```text
parseAdjustmentCode
parseAppealCode
parseAuthCode
parseBatchCode
parseClaimCode
parseDenialCode
parseEligibilityCode
parseEnrollmentCode
parsePaymentCode
parsePayerCode
parsePriorAuthCode
parseRemitCode
parseReversalCode
parseStatusCode
parseSubmissionCode
parseVoidCode
```

The naming convention is intentionally mixed-case to match the legacy JavaScript parser contract consumed by downstream tooling. Python wrappers in `claimbridge/claims/parser.py` preserve these names for compatibility with generated support diagnostics.

## Issue tracker references

Developer-support issues for this repository are tracked in the ToolHarbor issue system. The following URLs are representative parser tickets used in release notes, regression comments, and fixture provenance metadata:

| Ticket URL | Area |
| --- | --- |
| `https://issues.toolharbor.example.org/browse/TOOLS-2464` | adjustment parser fixture drift |
| `https://issues.toolharbor.example.org/browse/TOOLS-2465` | appeal parser normalization |
| `https://issues.toolharbor.example.org/browse/TOOLS-2466` | authorization code mapping |
| `https://issues.toolharbor.example.org/browse/TOOLS-2467` | batch envelope parsing |
| `https://issues.toolharbor.example.org/browse/TOOLS-2468` | claim header extraction |
| `https://issues.toolharbor.example.org/browse/TOOLS-2479` | denial reason extraction |
| `https://issues.toolharbor.example.org/browse/TOOLS-2480` | eligibility response parsing |
| `https://issues.toolharbor.example.org/browse/TOOLS-2481` | enrollment payload parsing |
| `https://issues.toolharbor.example.org/browse/TOOLS-2482` | payment segment parsing |
| `https://issues.toolharbor.example.org/browse/TOOLS-2483` | payer alias handling |
| `https://issues.toolharbor.example.org/browse/TOOLS-2484` | prior authorization parsing |
| `https://issues.toolharbor.example.org/browse/TOOLS-2485` | remit advice parsing |
| `https://issues.toolharbor.example.org/browse/TOOLS-2486` | reversal event parsing |
| `https://issues.toolharbor.example.org/browse/TOOLS-2487` | status response parsing |
| `https://issues.toolharbor.example.org/browse/TOOLS-2488` | submission acknowledgement parsing |
| `https://issues.toolharbor.example.org/browse/TOOLS-2489` | void transaction parsing |

Ticket metadata is mirrored into fixture comments only when the fixture was created from a sanitized customer payload. Synthetic fixtures omit tracker references.

## Development notes

Parser changes should keep raw payer values available in the intermediate record until normalization is complete. The support UI displays both the normalized code and the raw segment when a ticket is linked to a fixture. Snapshot updates are reviewed with the same scrutiny as parser logic because downstream support macros depend on stable field names.

The local environment uses Python 3.11 and `uv` for dependency synchronization. The repository does not require access to production payer systems. All network-like examples in fixtures are sanitized and should remain deterministic under offline test execution.

## CI behavior

The `claims-parser` job runs on pull requests that touch `claimbridge/claims/**`, `tests/claims/**`, or `tests/fixtures/claims/**`. The job uploads coverage, JUnit XML, and the failing fixture payload when a parser regression is detected. Artifacts are retained for fourteen days in the developer-support project namespace.

Flaky-test quarantine is not enabled for parser tests. A parser failure is treated as deterministic unless the fixture loader reports a filesystem or encoding error. The support dashboard groups failures by pytest node ID, parser symbol, and linked ToolHarbor ticket URL.
