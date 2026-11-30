# Chronos timeline lab

Last reviewed: 2026-11-30.

Start with [Track work and evidence](../TRACK_WORK_AND_EVIDENCE.md).
The first slice covers five project events and two public FRUS source
appearances. The project and source timelines have separate date roles.
A present-day review date does not change the printed source date. Git
ancestry reads use revision edges, while reported merge, author or committer
dates retain their own basis.

The [catalog](catalog.json) records pinned evidence and typed links.
The generated [metadata index](index.json) gives coverage, freshness inputs
and IDs. `component`, `event`, and `context` accept `--cursor`, `--limit`
and `--depth`, with at most 64 queued event inspections, depth two and one
shallow Gremlin context. Missing or stale inputs return explicit states.
`refresh` writes only the metadata index. Gremlin excludes its generated
bytes from content hashes. Run the handoff builder last.

An event can point to a documented project examination or an unresolved
source candidate. A printed witness is checked through the native reader
under the recorded scope, exact coordinates and currently eligible source
revision. Both direct and nested reads recheck the ledger before returning
details. The browsable index carries metadata without source quotes. Read-only
Chronos does not run components or dispatch production work. Independent
historical accuracy, semantic review, native OOCC and human onboarding
remain NOT_RUN.

## Janus project history

Follow [JANUS-001](../JANUS.md#janus-001--argus-at-a-different-scale)
from the recorded Argus outcome to the 30 November proposal. These
events describe project decisions. Future experiments receive their
own dated events and result pins.

```sh
python -m test_tools.chronos event ARGUS01-EFFICIENCY-HELD --depth 1
python -m test_tools.chronos context JANUS-001-PROPOSED --depth 1
```

The [freeze](ACCEPTANCE.json) and [first acceptance transcript](first-test.log)
retain the original grid. Run it from the repository root with
`python -m docs.chronos.check_experiment -v`. The tests create temporary
ledgers or repositories for state changes, parent-clock reversals and
contrasts. Use the program with complete Git history for the pinned study;
a source archive without its commits cannot resolve all pinned evidence.

The baseline is main `647b96fdbf6a0b0780403c8d909ca1d66ce189f3`.
The [Ariadne deployment](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/actions/runs/46183008303)
was verified separately. The exact notes guiding this lab are
[0013](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/08e2d72d53c73d3dfde94f07424f718dd9d35d2b/handoff/al-notes/0013-chronos-timeline-companion.md)
and [0016](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/commit/da23c94af348dd1ea207640fad7bca134b3e3883).

## Clean checkout receipt

The clean checkout of `f7dad372bc8e1c9a11a65130e8e90b3f6690e8b5` followed both walkthroughs from README and HANDOFF, including reciprocal reader and FRUS commands. [Evidence checksums](readback/SHA256SUMS) link the full local outputs. Gremlin, handoff, documentation and 49 focused preservation tests passed. The first preservation command referenced a nonexistent test module; its setup error is retained beside the corrected receipt. The clean acceptance run passed all twelve controls again.

The second checked snapshot changes when indexed file membership changes. The [committed index](index.json) records its own current snapshot. Exact-head publication checks are tracked on [PR #137](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/137).
