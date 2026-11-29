# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `fd83d74d02673b8607c7ac0136cf3891477a5be0` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `01ec219ae0bb92728f2086304a591f33f000a65a79442bd3c8e5b057ac01834c`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Note the 44-answer Pantheon engineering target as Al in goals.

### Implemented scope

- Adds the open Pantheon proof-preservation goal to the Al Notes index.

### Validation recorded

- Linked the pinned Pantheon-01 report and the Pantheon-02 diagnostic in Al Note 0024.

### Limitations and blocked checks

- The 1,000-page proof-preservation goal remains open. The 515-page external ranking result retains its own scope.

### Next steps

- Betty measures the first proof losses under the existing Pantheon-02 assignment.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
