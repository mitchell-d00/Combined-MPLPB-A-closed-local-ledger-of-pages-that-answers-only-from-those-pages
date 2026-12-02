# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `8c40006831bd2412169ef1f54d53a4f3b5cf6109` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `55c78da225163ee4d4b362972fb854d3a02607a9b426cfa718e0c595114e8b31`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s put Betty into spins on it call it Eshu
God of crossroads

### Implemented scope

- [Al Note 0058](handoff/al-notes/0058-eshu-crossroads.md) records Eshu’s long-paragraph baseline, measured repair and Charon recovery comparison.

### Validation recorded

- Verified the released Shamash merge at 7a72520afce777f2aa53888368bc5eb778d97a01 against the completed Pages run and its byte-exact Chromium excerpt check.

### Limitations and blocked checks

- The release demonstrates excerpt review. Eshu question-led discovery, proof and fresh-session recovery are NOT_RUN. The historical 40.17% on the private corpus has no new score.

### Next steps

- Betty freezes and runs Eshu-01 from the verified release and pushes the first result or explicit blocker as its own draft.
- Run one bounded Eshu-02 repair if the baseline finds an applicable loss. Use a stable Eshu checkpoint for the separately frozen Eshu-03 recovery comparison.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
