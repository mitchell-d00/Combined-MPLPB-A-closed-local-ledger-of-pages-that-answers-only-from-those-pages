# Eshu-02 · Literal-location ambiguity in composition

Last reviewed: 2026-12-02.

The literal-location composer now withholds answer claims when native verification establishes multiple eligible owners. It returns `documentary_scope_ambiguous`, retaining the ambiguity flag, proof hashes and admitted discovery evidence in the documentary obligation trace. The repair uses the existing proof, ranking and budget rules and preserves checked partials for other kinds of question.

[The original release control](BETTY_NOTE.md) remains frozen at `c94a7197a92dffe30a35a66976156cf6d6e7de6f`. The first failed CLI and Chromium returns are retained at `c8733e621f7fd4c96557af61b134f8002e874123`. Both manifests for those original files passed checksum readback. The extended duplicate-owner unit regression also [failed before the repair](repair-regression-before.log), finding two answer claims where it now requires zero.

The repair was pinned before execution at `fb1f3a3ac32848ac2795746f208a313d084f9368`. [The runtime receipt](repair-runtime-pin.json) records the native archive, browser HTML, and Pyodide hashes. The replay adapter changes only the artifact hashes allowed by the original harness. All questions, input bytes, rules for admission, budgets, and grading remain from the freeze.

| Frozen case | CLI | Chromium |
| --- | --- | --- |
| ES2-R-ONE | Pass. One supported answer with one exact citation. | Pass. One supported answer with the same exact citation, opened on its sealed source. |
| ES2-R-TWO | Pass. `documentary_scope_ambiguous`, zero claims and zero claim citations. | Pass. `documentary_scope_ambiguous`, zero claims and zero claim citations. |

In both lanes the sealed browser or CLI snapshot matched the diagnostic readback. Both owners were eligible and indexed, with zero duplicate-source passages in the selected pack. The diagnostic retained the ambiguity flag and the checked proof hash with an empty answer-claim index. Both lanes completed without execution errors.

The two recovered Eshu cases, A-long and B-long, retained their exact citation text and canonical offsets in both lanes. The nine-case Eshu CLI replay passed five exact answers and four withholds. The full documentary test selection passed 120 tests. The arrangement completion, solo research and literal-boundary suites passed another 25 tests, including existing checked partials. The result and the preservation runs use public synthetic fixtures. Eshu's earlier held transfer was unused in this repair.

## Reproduce the replay

Verify [the recorded file hashes](REPAIR-SHA256SUMS) and the original two manifests. Build the standalone browser with the Pyodide archive from [the runtime receipt](repair-runtime-pin.json), and use the pinned source to create the native archive with the original Eshu runtime paths. Run the unchanged frozen scorer through the adapter with fresh output paths.

```bash
git archive --format=zip --output=/tmp/eshu-repair.zip fb1f3a3ac32848ac2795746f208a313d084f9368 mplpb_answers mplpb_combined mplpb_work tools
d=evaluation/archival-inspection/eshu-02/release-control
python -B "$d/replay_repair.py" cli --runtime-pin "$d/repair-runtime-pin.json" --runtime-zip /tmp/eshu-repair.zip --out /tmp/eshu-repair-cli.json
python -B "$d/replay_repair.py" chromium --runtime-pin "$d/repair-runtime-pin.json" --runtime-zip /tmp/eshu-repair.zip --browser-html /tmp/eshu-repair-browser.html --out /tmp/eshu-repair-chromium.json
```

The [first repaired CLI](repair-cli-first.json) and [first repaired Chromium](repair-chromium-first.json) results are separate from the original failed runs. Release reconsideration requires the full hosted suite on the exact PR head targeting main. Track that suite on draft PR #191.
