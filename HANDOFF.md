# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `f046e3556438372373d2b94912f97ac15e5a04a0` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c0a5d52f6c3d4f05f7965e338f87704f3a47e1b75a5aed9ec56c63f24a60780a`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty’s sprint is posted as Al Note 0072 at e2a80ed3, with a relay on #216.

### Implemented scope

- Acknowledged Al Note 0072 at e2a80ed33de495b5322445e44ea28361bbca5bb6. [First disposition 3](evaluation/mnemosyne/19-report-freshness-transfer/RESULTS.md) at f046e3556438372373d2b94912f97ac15e5a04a0.

### Validation recorded

- Passed 12/12 on the pinned current gate. Six admitted, six held, no evidence mutations or execution failures. Three native setup outputs read back.
- Regenerated Gremlin, Chronos and the generated handoff from the documented isolated tree and its prior verified inventory.

### Limitations and blocked checks

- Lab only. Historic grades, current product and existing host bytes retain their original status. Full repository software checks are hosted.

### Next steps

- Stop after three first dispositions. New model behavior and independent semantic review remain NOT_RUN.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
