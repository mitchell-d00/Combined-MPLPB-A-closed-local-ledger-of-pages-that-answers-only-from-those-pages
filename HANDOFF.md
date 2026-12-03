# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `c9c32106ac602ce0a08ead92c98fdb9766514d15` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `cd986dd022db268112de8c6c57aded9cba0f22ac4e9e156fe038e0eabb0ef061`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Consume Al Note 0073 at 90a65e0c9e848d047c1e76012901442b94796d6b and execute its nine-disposition contract without intermediate relays

### Implemented scope

- Acknowledged Al Note 0073 at 90a65e0c9e848d047c1e76012901442b94796d6b. [First disposition 1](evaluation/mnemosyne/20-host-route-baseline/RESULTS.md) at c9c32106ac602ce0a08ead92c98fdb9766514d15.

### Validation recorded

- Stopped on the incomplete unchanged baseline. Four NOT_SUPPORTED observations and two setup failures before cached-receipt reporting. Turns 2–9 are NOT_RUN.
- Regenerated Gremlin, Chronos and the generated handoff from the documented isolated tree and its prior verified inventory.

### Limitations and blocked checks

- Lab only. Historic grades, current product and existing host bytes retain their original status. Full repository software checks are hosted.

### Next steps

- Read the retained first returns and cursor. The first baseline prerequisite was not met, so no later turn is authorized.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
