# Track work and evidence

Last reviewed: 2026-12-01.

**Gremlin** shows components, dependencies, tests, and open work. Open the [component map] or check changes locally. **Chronos** shows project changes and source-reported events in two linked timelines. The [Test Index], [results inventory] and [open work register] keep their own responsibilities. Start in a Git checkout with the pinned history available.

```sh
python -m test_tools.gremlin check
python -m test_tools.chronos check
```

## Shamash product milestone

The first verified Shamash sorter candidate links document review, explicit
import and cited answers. Gremlin connects Shamash to the browser runtime,
sorter and reader. Chronos pins the tested candidate and tracks its local
verification separately from the pending GitHub Pages deployment.
[Shamash user guide](MPLPB.md#how-to-add-documents) · [Gremlin map](gremlin/MAP.md) · [Chronos catalog](chronos/catalog.json)

```sh
python -m test_tools.chronos context SHAMASH-SORTER-CANDIDATE
```

When changing tracked inputs, refresh Gremlin first and Chronos second, then rebuild the repository handoff. Queries read the current snapshots. Refresh explicitly regenerates an index.

```sh
python -m test_tools.gremlin refresh
python -m test_tools.chronos refresh
python -m test_tools.chronos check
```

## From the reader component to the blocked instruction and its successors

```sh
python -m test_tools.chronos component reader --timeline project
python -m test_tools.chronos event IR130-BLOCKED --depth 2
python -m test_tools.chronos context IR132-INTEGRATION
```

Follow the examined events and pinned evidence for [#130's original blocker], [#131's native repair], and [#132's disposable Git integration]. The reverse query returns the canonical `reader` component, its declared relationships and its open work. The first report keeps its two `NOT_RUN` stages when later results are added.

## From an FRUS observation to the experiment and back

Make a temporary example ledger from the seven pinned public projections using the existing ledger writer.

```sh
ledger=$(mktemp -d)
python -c 'import sys; from pathlib import Path; from test_tools.chronos import Chronos; Chronos(Path.cwd()).example_ledger(sys.argv[1])' "$ledger"
python -m test_tools.chronos event FRUS-D157-WRITTEN --depth 1 --ledger "$ledger"
python -m test_tools.chronos context FRUS01-BASELINE --depth 1 --ledger "$ledger"
python -m test_tools.chronos component reference-data --timeline source --ledger "$ledger"
```

The first query returns the printed dateline, its pinned coordinates and FRUS01-BASELINE. The second returns the same appearance and the `reference-data` component, whose source timeline returns the appearance again. Open the [FRUS baseline and source mapping]. If the source becomes unavailable under the declared profile and question, the direct and nested queries suppress its quote, derived date and evidence details. Candidate cross-references do not establish a historical relationship.

The [Chronos lab guide] gives coverage, bounds and reproducible checks. The [Gremlin guide] describes the dependency map.

[component map]: gremlin/MAP.md
[Gremlin guide]: gremlin/README.md
[Chronos lab guide]: chronos/README.md
[Test Index]: TEST_INDEX.md
[results inventory]: results.json
[open work register]: OPEN_WORK.md
[#130's original blocker]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/130
[#131's native repair]: ../evaluation/egyptian-gods/instruction-date-01/README.md
[#132's disposable Git integration]: ../evaluation/egyptian-gods/instruction-record-01/README.md
[FRUS baseline and source mapping]: ../evaluation/archival-inspection/frus-correspondence-01/RESULTS.md
