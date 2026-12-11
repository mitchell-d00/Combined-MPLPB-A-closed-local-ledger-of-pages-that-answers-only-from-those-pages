# Standalone Combined MPLPB / Nabu native acceptance: 34 contracts

This is a separately runnable native-code acceptance set based on the 34 B-Tests
families. Each native contract links to its original family, exact executable
controls, pinned native receipt and remaining original requirements in
`CROSSWALK.md` and `native34-crosswalk.json`. Native evidence stands on its own.
It neither closes nor fails a human, device, judge or other original research
protocol. No comparative trial or model call is executed by this set.

## Final native result

Tested source: `f39325c8d17b487c9648e9d82673cb8a938e315d`.
Frozen matrix SHA-256:
`280fd0dd43eed1fc97ba7a5219f7e1297a01560bd5b69c387689c70f294c82d0`.

| Interpreter | Native contracts | Test invocations | Source unchanged after run |
|---|---:|---:|---|
| Python 3.8.20 | 34/34 | 127 | Yes |
| Python 3.10.22 | 34/34 | 127 | Yes |
| Python 3.12.14 | 34/34 | 127 | Yes |

Controls overlap between families; these are not 127 independent examples or
studies. All three final native matrices have zero skips. The runner separately
records original requirements as unrun. Zero tests, a skip, an error, timeout,
or a source/matrix/runner change cannot become a qualifying 34/34 result.

The extracted corrected runtime/test bundle passes **138 checks**: the 127
native invocations plus 11 strict-pairing, runner and transport-integrity controls.
The corrected wheel passes isolated installed-package smokes on all three
interpreters: supported citation, withdrawal refusal and local artifact bytes.
The B-Tests repository suite passes **156 tests**. These are authored controls,
not independent assessment of general usefulness or semantic accuracy.

Per-family native receipts are pinned in B-Tests commit
`b5393e18b72bd137ca155dbd7cebdc56e88b2b34`. The original catalogue is unchanged
at commit `015997ba412b8799c71f91f959f6a34727b4bebb`, SHA-256
`cd8873631280dd5c81043e75bbb761b902a2c1a8e7e7be64aa80c51fa180fc2c`.
Every T-number has its own original JSON pointer and source link in the crosswalk.

## First failures and separate repairs

- The supplied eight-check archive is retained byte-for-byte. It was not already
  34 executed contracts. Its Python 3.10 suite recorded 2,045 tests, one failure,
  three errors and two skips.
- The first frozen native matrix passed **29/34**. T03/T04/T22/T34 lacked the
  new bounded byte/cost audit; T30 reproduced hashing and artifact-stability
  failures. The exact first harness, frozen tests, source inventories and logs
  are retained. The recovered harness matches its original SHA-256.
- Streaming SHA-256 removes a Python 3.11 API dependency. Two bounded descriptor
  reads plus no-follow path identity reject the tested coarse-timestamp rewrite
  and replaced-file races. Admitted files remain at most 8 MiB, with up to
  16 MiB read I/O. This is sampled stability, not a lock or permanent guarantee.
  No receipt is promoted to delivery, human reading, completion or world truth.
- The first repaired 3.8 matrix passed **33/34**; graph dictionary union required
  a newer Python. An intermediate matrix is retained but not qualifying because
  its source changed during execution. Later runner controls explicitly reject
  that condition rather than letting a passing transcript qualify.
- The broader 3.8 run exposed newer path/prefix APIs, dictionary union, sequence
  matcher defaults and strict zip syntax. Equivalent compatibility replacements
  retain input bytes, source bounds and strict witness counts. Two test-fixture
  expressions and a test dictionary expression use equivalent older syntax;
  questions, labels, budgets and scoring rules are unchanged.
- A later 3.8 full run at `35dbad48086710d885dbb91421ca8be66ce85115`
  ran 2,060 tests with one failure and three skips: a new helper imported outside
  the core's allowed import list. A builtin iterator implementation fixes this
  without changing that list. The corrected strict/dependency controls pass
  **29 tests** on both 3.8 and 3.12. Required final full regression is recorded
  by exact-head CI, rather than silently relabelling the failed local run.
- The first extracted bundle omitted a synthetic fixture. It is retained
  losslessly beside the corrected bundle. First installed-smoke mistakes
  (profile-string and HTML/plain-text argument mix-ups), invalid focused-test
  selectors and their corrections remain visible as harness failures.
- The first hosted 3.8 job never reached tests: the moving runner image lacked
  that interpreter. The matrix now pins Ubuntu 22.04 and includes a full
  minimum-interpreter regression. No required check is weakened or bypassed.

The initial broad development runs under restricted loopback access are also
retained as diagnostics, not final qualification. A successful repair sits
beside its first failure; it does not overwrite the earlier result.

## Explore and replay

`CROSSWALK.md` is the human entry; `native34-crosswalk.json` is the machine entry.
Open a T-number to inspect exactly what its native pass establishes and what
its original protocol still requires.

After checking the packet against the complete outer hash published in the
repository handoff, extract it and run:

```sh
python verify_evidence.py /path/to/mplpb-nabu-native-34-evidence.zip --sha256 PUBLISHED_SHA256
python replay_bundle.py --output /tmp/new-native34-replay
```

Use a new output directory, Python 3.8+ and Linux. The packet includes a tracked
native runtime/test-fixture subset, not a full repository distribution. Its
replay checks CRC, complete member inventory, every member SHA-256 and exact
source pin before running controls. It needs no model, source-hosting account,
learner recruitment, independent judge or device study. Integrity verification
alone does not establish behavior; the replay is a separate step.

For the per-family source/command/resource receipts, check out the exact runtime
pin in a full Combined MPLPB clone and run:

```sh
python tools/native_contracts_34.py --source . --output /tmp/new-native34-run
```

The B-Tests entry is `python -m research_lab.mplpb_native_34` with `--source`
pointing to that checkout. Both runners and matrices are byte-identical. Output
must be new and outside source. The original first-failure replay uses the
original source main `6f6589562f72b5ac28252cae60603d944a0ee121`, the frozen test
file copied to `tests/test_native_acceptance.py`, `frozen-first-runner.py`, and
the unchanged matrix passed with `--contracts`. Run that baseline with Python
3.12; its expected 29/34 is retained, not a shipped success claim.

Earlier runtime subsets are retained losslessly as the final bundle plus the
three named delta files. `tools.cryptid_zip_delta.restore` in the extracted
runtime reconstructs them, verifying the exact earlier outer hashes. Storage
receipts explicitly identify these as subsets, not full-repository archives.

## Limits and integration

T33 accepts existing inspection-graph snapshot/concurrency/fresh-source controls;
it does not implement canonical typed edges synchronized across three independent
views. Learning, device, prediction and role-effectiveness families test native
calibration/permission boundaries, not those empirical outcomes. The crosswalk
keeps all wider original requirements explicit and open. No original protocol,
held study or private subject packet was released or scored by this work.

Byte/cost helpers use bounded local data and include declared decoder/dictionary/
initialization/lookup/maintenance bytes. They do not prove universal minimality,
source authenticity or global absence. Unknown human time, money and model tokens
remain null. Peak RSS is a process high-water observation with its declared
scope, not invented incremental per-family memory.

Mitchell authorized merging this separate set into both repositories once its
native acceptance and required CI pass. Combined PR #287 and the linked B-Tests
PR carry live exact-head CI and integration receipts. The pinned local evidence
does not substitute for those checks or assert deployment. First failures,
original research requirements and all existing holds remain preserved.
