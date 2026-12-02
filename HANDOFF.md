# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `4fff091216a0a3ce19ce516c2867ea1523290400` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `bfe5fa32ad4d11b66e2647aeafddfe31fb51883fb5e9e91c3da1fb0b0e46b5f4`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make a hard note this is how the method works put it in team building

### Implemented scope

- Document the Blind Tartarus two-ZIP attachment relay in [TeamBuilding](docs/TEAMBUILDING.md#blind-tartarus-across-separate-sessions), from the frozen subject packet through return custody, blind judging, score lock and authorized reveal.
- Link the prior score lock and Al Note 0068. Keep the current study, frozen materials, and runtime outside this documentation change.

### Validation recorded

- The documentation audit checked 1,504 documents across 72 evaluation families. All 19 focused documentation, handoff and Gremlin tests passed locally.

### Limitations and blocked checks

- The subject reported completing its first return. Betty awaits the attachment bytes for verification and sealing. Judge scoring and reveal remain pending.

### Next steps

- Read back this documentation revision and run the applicable pull request checks.
- Verify the returned subject ZIP and its original JSON against their separately relayed digests before sealing the first return and assembling the judge packet.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
