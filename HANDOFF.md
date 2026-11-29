# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `f524ef104e79fddcf7f57b8d00936b61febc7a77` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `9909c26422dd1baef5ae63adcf79c2670e7813c8f1d14951f2d231df29503937`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Write Betty's next Pantheon run and check how Mitchell's historical 22 can help.

### Implemented scope

- Coordinates Pantheon-03 direct-reference routing and historical 22 preservation through Al Note 0025.

### Validation recorded

- Verified the released baseline, Pantheon-02 boundary, shared native memorandum parser and historical source-witness replay.

### Limitations and blocked checks

- The candidate index and larger-tier recovery remain to be tested. Historical 22 is consumed preservation evidence.

### Next steps

- Betty freezes and tests one conservative candidate index with exact proof and separate historical preservation.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
