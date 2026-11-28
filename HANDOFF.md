# Repository handoff

Last reviewed: 2026-11-28.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `0c688d9e36f70a82489f7d60fe367deac4171775` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `f947ec0e97d74ca65a223530031ba69f362360c8f274cf8984e56d44f3efb70a`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Finish runnable God-line and Cryptid tests under Al Note 0017 and publish a verified checkpoint before the first run.

### Implemented scope

- [Current Betty Note](evaluation/god-cryptid-closure/BETTY_NOTE.md) pins the continuation and reconciliation for both lines.

### Validation recorded

- Clean checkpoint f7012f6b verified all 14 public pins without an evaluator or reader. Original Round 4 comparator ran all eight original arms and confirmed the later F05 miss.

### Limitations and blocked checks

- Private evaluator custody is separate. Production dispatch stays inactive.

### Next steps

- Verify the synthetic reader and three distinct effect freezes, then run their original and separate scorers.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
