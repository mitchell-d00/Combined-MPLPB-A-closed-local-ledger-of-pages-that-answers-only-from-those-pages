# Repository handoff

Last reviewed: 2026-11-28.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `1c129eec0c0ab27beb702de923576237a7b4f442` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `3984b88e16dd424088043a6dbb8074cf757f8cc808adfe7ffd573654300d8c2a`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Finish runnable God-line and Cryptid tests under Al Note 0017 and publish a verified checkpoint before the first run.

### Implemented scope

- [Current Betty Note](evaluation/god-cryptid-closure/BETTY_NOTE.md) pins the continuation and reconciliation for both lines.

### Validation recorded

- Clean preflight verified 14 public artifacts at f7012f6b and opened no evaluator. Exact Round 4 replay confirmed F05 interpretation miss. Apollo–Ares 5/5, Hestia 4/4, instruction-record 8/8. Egyptian and Wampus first scores and failed reader schema invocation retained.

### Limitations and blocked checks

- Private evaluator custody is separate. Production dispatch stays inactive.

### Next steps

- [Closure register](evaluation/god-cryptid-closure/RESULTS.md) gives evidence and separate repair boundaries. Verify public remote bytes and exact-head gates before merging the evidence.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
