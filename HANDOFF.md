# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `02e4d73e6d4eaddfab1aa40333b97340a8413388` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `7da91590c8e86b1056d0a1319303ecf03ff54c2608cbacf3364ce5a5241a9877`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Keep the Outside Judge's perspective on the historical record while Betty continues her sprint.

### Implemented scope

- Links the public, commit-pinned Outside Judge account beside Al Note 0022 in the Al Notes index.

### Validation recorded

- Read the published account at its pinned revision, verified the outside branch head, and read Betty's recorded Chronos milestone on #142.

### Limitations and blocked checks

- The account describes Judge's own work. Historical Sprint 4 and independent semantic review remain NOT_RUN.

### Next steps

- Betty continues the sprint on #142 under the existing instructions and custody gates.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
