# Argus effort setting — engineering comparison

The candidate adds an opt-in larger investigation budget, independent of Strict answer authority. The comparison ran on 19 December 2026 against unchanged local ledgers, using four authored development fixtures. It is not an independent, held or cross-platform efficacy study, and it does not regrade frozen v3 trials.

| Fixture | Standard records / declared dates | Argus records / declared dates | Standard seconds | Argus seconds |
| --- | --- | --- | --- | --- |
| Linked chain, 18 records | 4 / 4 | 15 / 15 | 2.219 | 7.938 |
| Branching records, 11 records | 4 / 4 | 11 / 11 | 1.332 | 3.843 |
| Small ledger, 3 records | 3 / 3 | 3 / 3 | 0.318 | 0.270 |
| Already-supported question | No extra inspection | No extra inspection | 0.012 | 0.004 |

One timed observation per condition/fixture, same worker and Standard first. These elapsed times are illustrative observations, not speed estimates or distributions. There is no artificial delay. Argus is allowed to finish quickly when extra inspection is unnecessary. Both unresolved comparisons explicitly selected `follow_up='investigate'` so the measured contrast is investigation budget; the browser's default Standard query does not run that extra inspection.

All four Strict decisions were identical between candidate Standard and Argus. Every returned observation matched the independent native verifier's accepted list, all expert receipts passed, and source bytes were unchanged. These are additional verified documentary observations, not additional supported answers. The deep chain still stopped before visiting all 18 records: finite budgets remain visible.

The same ledgers also ran through original Standard at main `252ccc5f636ea17b994d4c429dc9b89db44f712d`. Every selected decision, source, observation, declared date and stop matched candidate Standard. The implementation identity pins in `strict.code_sha256` correctly differ for the changed coordinator and CLI; both maps remain in [the full machine record](comparison.json). The comparison excludes only those identity pins and elapsed time when asserting original/candidate behavior equality.

## Executed checks

- **81 focused native tests passed**, including seven new methods covering default behavior, more verified coverage, unchanged Strict decisions, actual source caps, invalid settings, ambiguity, external exclusions, retired sources, source changes, CLI and local API.
- Existing frontend script checks passed. The public JavaScript facade passed its real native Python bridge harness, including Argus, invalid combinations and unchanged supported decisions.
- The generated standalone HTML passed the existing real Pyodide WebAssembly suite, including a newly added Argus inspection with `evidence_report` and unchanged Strict authority. This check alone is not a browser rendering or IndexedDB test.

[First development errors and corrections](NOTES.txt), original logs and separate retests are retained. These are implementation-development corrections, not discarded experimental target results. The original sparse-checkout environment and sandbox launch blockers are distinguished from functional failures.

- After correcting a visually detected dropdown overflow and the first layout oracle, fresh Chromium touch emulation passed at 820- and 390-pixel widths: Standard default, mode constraints, Argus progress, 15 inspected records, declared-date display, unchanged Strict label, no horizontal overflow and no page errors. This is not a physical iPad/Safari check. [Machine result](touch-ui.json). The original misleading machine pass and first screenshots are retained as `*-first`; they are not accepted as the final layout result.

## Reproduce

```sh
python -m unittest tests.test_argus_effort tests.test_advanced tests.test_experience_graph tests.test_historical_investigation tests.test_historical_verifier tests.test_general_answers -q
python tools/compare_argus_effort.py --output /tmp/argus-effort.json
# Optionally add --baseline-runtime /path/to/original/pinned/source
node tests/javascript-api.cjs
python tools/check_ui_script.py
python tools/build_browser_runtime.py --core-archive /path/to/pyodide-core-314.0.7.tar.bz2 --output /tmp/argus-browser/MPLPB_Browser.html
node tools/check_browser_wasm.mjs /path/to/extracted/pyodide /tmp/argus-browser/MPLPB_Browser.html
python tools/browser_argus_effort.py --browser-executable /path/to/chromium --output /tmp/argus-touch
```

The machine record pins the three implementation/runner files used for its comparison. Local checks use the working source and generated runtime. A separately frozen scoped source ZIP is tested before delivery; the full-repository archive/release workflow remains a hosted exact-head gate. Physical iPad/Safari use, merge and deployed-site verification have separate statuses. The older Argus index timing failure remains unchanged. No provider call or private benchmark was used here.
