# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `06f56c8b2d2e2b6bdebad62620c9eb28bd54657d` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c182e10c6975889dff425d3fd304e0ed161eccb69c96927c91e6a6270f2080e0`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty — Casting / casting-batch-01 / Note 0081. Verify and follow the packet. Start from the pinned Charon checkpoint specified in PINS.json. Complete the ten members in order without intermediate M relay. Preserve first outcomes and separate retests. Advance only after each member’s acceptance, regressions, verified ZIP handoff and required exact-head CI pass. Stop the chain on a required failure or unresolved blocker. Return one consolidated report to Al/M. Preserve all holds; no merge, release, deployment or further batch.

### Implemented scope

- Casting batch checkpoint 3 for public Nabu navigation and dated source contrast. No product or site change.

### Validation recorded

- Shamash and Enki cleared their required exact-head gates.
- Nabu resolved the project route to pinned requirements and original evidence. Separate retest passed 2/2 trace/contrast observations and 6/6 compatibility checks.

### Limitations and blocked checks

- Nabu read-only static evidence; no browser, native query, site edit or deployment. Remaining seven members NOT_RUN. All prior holds remain.

### Next steps

- Verify the remotely published Nabu checkpoint and required exact-head checks before Nisaba.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
