# Repository handoff

Last reviewed: 2026-12-09.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `edc78e578b2b81d598a8f4e8fa506645b746c290` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `2a42e18fb7d6c86f115fb0810f8d14de44833d92e58eadf62b3ec84bade26887`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Set it up give me prompt

### Implemented scope

- Publish Note 0088 wording-coverage-01 assignment for Betty in one draft, with pinned native base and documentation dependency.
- Freeze a checksum-sealed assignment packet with full note, starter, shared contract, return format and sixteen native entry-point source pins.
- Update Al Notes and open coordination; no runtime implementation or new feature outcome.

### Validation recorded

- Reviewed current finite question forms, source/role/price binding, profile boundaries and prior Sunday/session preservation points.
- New wording baseline, execution and qualification remain NOT_RUN by this assignment; publication validation is separate.
- Assignment ZIP CRC/exact inventory/all five member hashes and sixteen source pins verified; documentation audit, infrastructure linkage and whitespace checks passed before index/handoff refresh.

### Limitations and blocked checks

- #275 has separate exact-head CI/merge status; require it green/merged before Betty runtime edits.
- Visible prior examples are exposed development motivation, not independent or blind tests. All existing holds remain.

### Next steps

- Betty verifies exact note/packet/source pins and dependency, then freezes policy/baseline/fresh batch before scoped implementation.
- Publish original outcomes and separate corrections in the assigned draft, qualify tracked source and return exact-head CI/evidence to Al. No merge/release/deployment or next feature.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
