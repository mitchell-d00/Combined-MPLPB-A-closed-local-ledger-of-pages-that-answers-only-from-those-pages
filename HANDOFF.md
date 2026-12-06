# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ab862d65ee87eba6adb3fe857173bfb2110e47b4` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `2c50d3cdce830c3e92571067431ba6e524aab0eed44759652878e3e47867e793`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make it explicit that ai when reviewing it must evaluate full system and the 4 paths before reviewing ie no knee jerk make it explicit in all apis  so ai review fully

### Implemented scope

- Add one canonical full-system/four-path review procedure across Combined MPLPB / Nabu AI discovery and API help/status/handshake surfaces.
- Publish matching Nabu API/AI guide metadata as version 43 under its existing audience; keep component/evidence and permission boundaries explicit.
- Preserve Betty Note 0083 pins, original sources/results, historical records and all study holds on a separate repository branch.

### Validation recorded

- 42 existing Python compatibility tests, JavaScript API parity, browser transport, static UI and infrastructure checks passed.
- Nabu 14 Python tests and ticker positive/negative controls passed; source/receipt preservation and eleven live API entry points verified.
- First import-placement error and pre-existing stale ticker-test count failure retained; scoped corrections passed. Final staged handoff/maps/docs checks and published ZIP readback follow.

### Limitations and blocked checks

- Review procedure is advertised client guidance; external AI compliance was not measured or mechanically enforced.
- No main merge or MPLPB deployment. Full exact-head CI and browser/WASM deployment checks are observed separately; no browser layout QA claimed.

### Next steps

- Finish staged repository checks, publish a separate review draft and verify its outbound packet.
- M/reviewer assesses exact-head CI and decides subsequent integration. No new study, next batch, held release or change to Betty’s frozen sprint.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
