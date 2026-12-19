# Repository handoff

Last reviewed: 2026-12-19.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `8f34233796ac12650acc003fffa426571bd84108` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `53edb867c08b4122d650844eae4f4c71a344e7be7de3912b793c1db0f59b778d`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make sure mplpb combine repo readme explains strict and Argus modes

### Implemented scope

- Al clarified the README near the browser quick start: Strict is the answer standard; Standard and Argus are investigation effort settings within it.
- Added a comparison table, exact browser selection, both CLI effort examples, larger Argus ceilings and links to the retained guide and comparison report.
- Documented unchanged Strict authority, separately labelled observations, possible extra cost and no guaranteed answer improvement. Runtime implementation and frozen research records are unchanged.
- Condensed repeated pruning/navigation text to preserve the existing under-180-line quick-start requirement; retained the recovery routes and explicit historical Argus failure links. Refreshed the Gremlin registry/map.

### Validation recorded

- Reviewed the README against docs/ARGUS_EFFORT.md, native EFFORTS/route code and the browser Ask controls at merged source 39831b7aeb607b30d54db45b370da558864696c2.
- python -m mplpb_answers advanced --help passed and exposes --effort {standard,argus}. The three local links in the new section resolve in the committed source tree.
- The already-merged Argus release passed browser publication workflow 50517501644, including live Chromium checks. A separate HTTP readback matched its embedded advanced.py to the source retained with V4; this is prior implementation evidence, not a new README candidate release test.
- Prepared the handoff from the exact already-validated base manifest and hashes of present files in this sparse checkout; unmodified full-checkout handoff and archive-first checks remain required in CI.
- First README candidate 8f34233796ac12650acc003fffa426571bd84108 passed the full-checkout handoff check but failed infrastructure run 50520153001 on the README line cap and Gremlin run 50520152852 on a stale map. Those failures remain at that revision; the correction has 179 README lines and regenerates the map separately.
- Gremlin and handoff inventories were regenerated with native builders using already-validated base hashes for omitted unchanged sparse files; the actual unmodified full-checkout checks must confirm this corrected head in CI.

### Limitations and blocked checks

- The local whole-repository documentation audit stopped on an omitted historical report in the sparse checkout; this is recorded as a checkout coverage limit, not a passing audit or an engine failure. Exact-head full-checkout CI must validate the candidate.
- This is a documentation update. No new experimental participants, timings, independent review or general accuracy gain are claimed. The existing V4 paper/package and first results retain their published bytes.
- Candidate release and postdeployment checks are pending at this premerge handoff snapshot; the PR and actual workflow runs record subsequent state.

### Next steps

- Merge this README clarification only after its exact-head archive-first validation succeeds, then observe the ordinary Pages release checks.
- Leave new comparative and Argus experiments for Mitchell’s next session; preserve all earlier protocols, grades and limits.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
