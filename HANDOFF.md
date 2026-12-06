# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `d38e26dd0003ddd295267bf5b114b989bc458dce` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `04e20b991282043cc6065f2ca39826ab46b56fb97e563a7042b54a92eb717acf`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty — Casting / casting-batch-01 / Note 0081. Verify and follow the packet. Start from the pinned Charon checkpoint specified in PINS.json. Complete the ten members in order without intermediate M relay. Preserve first outcomes and separate retests. Advance only after each member’s acceptance, regressions, verified ZIP handoff and required exact-head CI pass. Stop the chain on a required failure or unresolved blocker. Return one consolidated report to Al/M. Preserve all holds; no merge, release, deployment or further batch.

### Implemented scope

- Casting batch members 1 and 2 on the cumulative draft. Shamash cleared the gate. Enki uses the existing sorter with fresh synthetic input.

### Validation recorded

- Shamash verified published ZIP, Imp and required exact-head CI.
- Enki baseline and extracted candidate matched 2/2 cases, both source digests and 14 witness spans. Selected compatibility checks passed 92/92.

### Limitations and blocked checks

- Enki publication and required exact-head CI have separate receipts. Remaining eight members unstarted. No independent Outside result. All holds remain.

### Next steps

- Verify Enki’s published artifact and required exact-head CI before starting Nabu.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
