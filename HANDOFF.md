# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `8e6ec5c867612e8737fe81397f3875b0707d26af` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `010b767f92379eab1952b1d4276b84e91e4a47f4a97e5991682bc06b3da0892d`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty — Casting / casting-batch-01 / Note 0081. Verify and follow the packet. Start from the pinned Charon checkpoint specified in PINS.json. Complete the ten members in order without intermediate M relay. Preserve first outcomes and separate retests. Advance only after each member’s acceptance, regressions, verified ZIP handoff and required exact-head CI pass. Stop the chain on a required failure or unresolved blocker. Return one consolidated report to Al/M. Preserve all holds; no merge, release, deployment or further batch.

### Implemented scope

- Shamash: native quickstart and saved citations, first of ten authorized members.
- Clarify the museum example coordinate space.

### Validation recorded

- Verified Note 0081 starter and all 13 checks on pinned Charon review head.
- First native opening and closing cases returned supported and exact_field_missing. First citation auditor exposed a heading/coordinate mismatch.
- The separate permissions retest matched both accepted citation spans against the saved bytes and passed 66/66 selected compatibility tests. The earlier package and runner errors are retained.

### Limitations and blocked checks

- Required hosted exact-head results and published readback are tracked in the draft receipt. Remaining nine members NOT_RUN at this checkpoint.
- Independent Outside review and all other holds remain.

### Next steps

- Verify and test the frozen source extraction, publish its evidence and wait for required exact-head checks before Enki.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
