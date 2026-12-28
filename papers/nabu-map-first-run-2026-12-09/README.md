# Nabu Is a Map, Not a Courtroom — worked use case

Last reviewed: 2026-12-28.

Mitchell D. McPhetridge · empirical revision 1.1 ·9 December 2026.

[Revised paper (PDF)](Nabu_Is_a_Map_Not_a_Courtroom_v1.1.pdf) ·
[Editable manuscript](Nabu_Is_a_Map_Not_a_Courtroom.md) ·
[Original six-page paper](Nabu_Is_a_Map_Not_a_Courtroom_original.pdf) ·
[Historical bundle withdrawn; read scope](https://github.com/mitchell-d00/B-Tests/blob/main/docs/research/native-growth-20261228/HOSTING_SCOPE.md).

This worked example follows the human-directed system from a separate model
conversation's public discovery through recovery, reader use, a remaining
wording miss, guided diagnosis, a frozen sandbox repair, preservation tests,
integrated CI and the recorded shipping decision. Nabu is the catalog/guide;
MPLPB is a project within it; the ledger and reader are components.

The first response recovered decision/failure/scope for 3/3 selected tasks with
resolving pins. The guided continuation retained the first response, reproduced
known reader coverage, and found a fresh Current Status wording miss. The
sandbox candidate passed 20/20 contrasts, 103 focused checks after a retained
setup error, 900/900 positives, 200/200 expected withholds and 900 exact field/value
checks. This is one model case plus author-directed continuations, not a human
pilot, causal comparison or unseen language evaluation.

The original ZIPs are unchanged in [history/](history/). The exact initial
prompt is [operator-prompt.txt](operator-prompt.txt). The guided diagnostic,
aggregate benchmark output and six raw CLI contracts remain separate.
[Setup and screenshot provenance](SETUP.md), [log counts](log-summary.json),
[Al's later source check](SOURCE-CHECKS.json) and [shipping receipt](SHIPPING.json)
identify which stage supplied each result. Original screenshots were observed
in conversation; their image bytes were not part of the supplied ZIPs.

## Verify saved evidence

```sh
python verify.py
```

This checks payload hashes, original-report preservation, raw diagnostic
contracts, sandbox inventory, frozen inputs and saved outcomes. It does not
rerun the native engine. `manifest.json` identifies every payload; `SHA256SUMS`
also covers the manifest.

## Reproduce the sandbox experiment offline

Extract [Historical bundle withdrawn; read scope](https://github.com/mitchell-d00/B-Tests/blob/main/docs/research/native-growth-20261228/HOSTING_SCOPE.md), then
use Python 3.10 or later:

```sh
python replay.py --output /tmp/new-t3-replay
```

The output directory must not exist. The packet supplies the baseline source,
public benchmark input, supplemental public fixture, frozen cases, exact patch
and preservation runner. It keeps baseline/candidate outputs separate. No model
or network is used. Fresh fixture timestamps/hashes may differ; compare declared
outcomes and citation witnesses within each replay, not whole output-file hashes.

## Repeat the guided operator's original wheel experiment

The later public readback of the native ZIP matches the operator's reported ZIP
and wheel hashes exactly, and is preserved in history/. To repeat the known
benchmark and six original CLI questions using those wheel contents, run:

```sh
python replay_operator.py --output /tmp/new-original-wheel-replay
```

This extracts the preserved wheel into an isolated source directory and runs
its native modules without installing anything or accessing the network.
It keeps that baseline separate from the repaired source replay above.

## Rebuild the PDF

Install the pinned ReportLab version in requirements-render.txt and DejaVu
fonts at `/usr/share/fonts/truetype/dejavu`, then run:

```sh
python render_pdf.py
```

The build uses a fixed9 December 2026 metadata epoch for reproducible bytes.
The source and every result retain their own actual stage timestamps. No
external upload to PhilArchive or Academia.edu is implied by this repository
archive; the PDF is prepared for the author to submit there.

The published cues are now known. The original six-operator budgeted protocol
and separate human onboarding remain NOT_RUN. All existing held experiments,
original failures and study custody boundaries remain unchanged.

Current download scope, 28 December 2026: bundles containing excluded standalone external materials were withdrawn whole. The original hashes and results remain; complete original replay is blocked where a withdrawn input is required. This notice does not regrade or rewrite a frozen source bundle.
