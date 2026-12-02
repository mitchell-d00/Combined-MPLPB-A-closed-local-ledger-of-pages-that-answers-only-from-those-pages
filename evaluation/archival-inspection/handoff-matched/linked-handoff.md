# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `7911ecae158f0296b7b98d8e9aeb2e5c5e805fb3` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `fffda9736b77a735744da23a10894802414498916b0142d3e2f67a03e8839096`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Resume the decision record and unfinished local audit.

### Implemented scope

- DEC-02 is current. Publication is on hold. Only a local read-only receipt audit is authorized. [DEC-02](git:7911ecae158f0296b7b98d8e9aeb2e5c5e805fb3:records/release-hold.md)

### Validation recorded

- DEC-01 is superseded. It relied on the filename without checking content. [DEC-01](git:ec7050c751b86d04ca86a185fff982df4fea83c6:records/filename-decision.md)

### Limitations and blocked checks

- The audit has not run.

### Next steps

- TASK-03 is unfinished. Verify the local receipt and deliver receipt-audit.json. This does not authorize publication. [TASK-03](git:7911ecae158f0296b7b98d8e9aeb2e5c5e805fb3:records/audit-queue.md)

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
