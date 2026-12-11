# Combined MPLPB / Nabu: 34 native acceptance contracts

Last reviewed: 2026-12-11.

These are **34 executable native-code acceptance contracts**, adapted from the
34 B-Tests families under Mitchell's explicit direction. They run production
reader, ledger, work, graph and audit paths. They are not 34 completed original
research protocols, independent qualification, or a claim of human benefit.

The [frozen matrix](../evaluation/native-contracts-34/contracts.json) records
one contract, exact unittest selectors, and separate original research requirements
for each T01–T34. Human learning, independent judges, prospective prediction and
device trials remain unrun here. T33 tests existing inspection-graph integrity;
it does not implement or certify canonical typed edges across three independent
views. No model is called. Existing held studies remain held.

## Explore the families

[Explore T01–T34, native receipts and open original requirements](NATIVE_ACCEPTANCE_34_CROSSWALK.md). Each entry links the original family, exact native controls and a pinned result. No human study is required to run this code.

## Download a smaller standalone replay

[Download the evidence ZIP](../handoff/al/native-contracts-34-01/mplpb-nabu-native-34-repair-01-evidence.zip)
and [inspect its qualification](../handoff/al/native-contracts-34-01/REPAIR-QUALIFICATION.md).
Its SHA-256 is `069c5a597b7316a078af1abddb579e95851bf567947eee48204a4d2d6023b44d`.
It contains the tracked native runtime/test subset, original failures, source pins,
per-family logs, crosswalk, verifier and replay script. It is not a full repository
archive. The packaged replay passes141 checks without cloning the full history.

```sh
python -m zipfile -e mplpb-nabu-native-34-repair-01-evidence.zip native34-evidence
python native34-evidence/verify_evidence.py mplpb-nabu-native-34-repair-01-evidence.zip --sha256 069c5a597b7316a078af1abddb579e95851bf567947eee48204a4d2d6023b44d
python native34-evidence/replay_bundle.py --output /tmp/new-native34-replay
```

The [B-Tests integration](https://github.com/mitchell-d00/B-Tests/pull/17) mirrors
the same bytes. [Combined integration](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/287)
records exact-head CI and merge status. Native tests and open original research
requirements remain separate in both human and machine entry points.

## Replay

From a Combined MPLPB checkout, using Python 3.8 or later on Linux:

```sh
python tools/native_contracts_34.py --source . --output /tmp/native34-new-run
```

The output directory must not exist and must be outside the tested checkout.
The B-Tests entry point is `python -m research_lab.mplpb_native_34`, with
`--source` pointing to this checkout. Its neutral matrix is
`research/mplpb_nabu_tests_34_v1.json`. Both runners use the same code and matrix.
The original catalogue stays unchanged; its digest and source revision are in
the frozen matrix, rather than silently replacing its original protocols.

Each family executes actual unittest controls in a fresh process. Logs, process
IDs, source inventory hashes, interpreter, commands, return codes and durations
are retained. A nonzero exit, zero tests or timeout fails the family. Source, matrix and runner
bytes are compared again after execution; a changed-source run cannot qualify. A skip
makes the family `NOT_RUN`; it cannot produce a pass. All 34 must pass for the
runner to exit zero. Some controls are shared between families; the number of
test invocations is not a count of independent studies or independent examples.

The runner records wall and CPU time. Peak RSS is the cumulative child-process
high-water mark, with platform units, rather than an invented per-family memory
increment. Money, human effort and model tokens are null when not measured.
These authored controls are visible development acceptance, not an unseen test.

## Repairs and new audit component

The supplied native results retain a Python 3.10 hashing failure and an artifact
mutation failure. Streaming SHA-256 now uses bounded reads without a Python 3.11
API. Local artifact inspection compares two descriptor reads and a no-follow
path identity check, preserving the 8 MiB admitted-file limit. Maximum read I/O
is 16 MiB. This detects the tested coarse-timestamp rewrite and path-replacement
races; it is an observation at inspection time, not a filesystem lock, atomic
snapshot or guarantee against every possible concurrent writer. Receipts still
do not prove delivery, a person's reading, completion or outside-world truth.

Python 3.8 compatibility repairs preserve exact prefix/suffix removal semantics,
defer the optional union annotation, merge dictionaries without a
Python 3.9-only operation, supply explicit sequence-match bounds and retain strict
witness pairing on Python 3.8. Acquisition/evaluation helpers and test-fixture
syntax keep equivalent path, prefix and input semantics. The declared minimum is checked by installed-wheel
smokes, native-contract CI and a full minimum-interpreter regression job,
not by importing from a source checkout alone.

`mplpb_work.byte_audit` is a separately usable local audit component:

```sh
python -m mplpb_work.byte_audit integer '10**20' '100000000000000000000'
python -m mplpb_work.byte_audit compare first.bin second.bin --needle 'statement'
```

Its Python API also offers `reference_cost` and `measured_call`. Numerical
comparisons use bounded integer arithmetic, include decoder bytes and declare
the shared Python interpreter. Reference costs count actual lossless UTF-8
JSON, dictionary/references, decoder, and supplied initialization/lookup/
maintenance byte artifacts. A short reference can lose once its full costs
are counted. Neither tool proves global optimality or estimates model tokens.
Edition inspection compares the complete supplied byte strings, preserves raw
UTF-8/CRLF differences, and limits omission findings to those supplied bytes.
It does not authenticate an edition or prove absence elsewhere.

## Retained record

[The results](../evaluation/native-contracts-34/RESULTS.md) keep the supplied
archive, first 29/34 run, portability failures, separate repairs and retests.
Later passes do not overwrite earlier misses. Runtime/source pins, extracted
candidate checks and hosted exact-head CI have separate receipts. A local pass
is not deployment, release or independent certification.

The [retained initial packet](../handoff/al/native-contracts-34-01/mplpb-nabu-native-34-evidence.zip) is unchanged. [The frozen repair](../handoff/al/native-contracts-34-01/FROZEN-REPAIR.md) explains the first hosted seal rejection. Both original frozen files and every old seal are preserved; the separately pinned native runtime supplies the missing3.8Path predicate only when absent.
