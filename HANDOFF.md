# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `506de860617986896242b0086dab81d68cdb674f` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `3e7c27dd4ff241d8425bb48742592af660dabb7d798ccb40ed3c8756973a22bb`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

I agree note path for our sweeps and the two new gods

### Implemented scope

- [Al Note 0057](handoff/al-notes/0057-sweeps-xaman-ek-wepwawet.md) records the Sweeps sequence and the proposed Xaman Ek and Wepwawet handoffs to native proof.

### Validation recorded

- Checked the new path against Al Notes 0055 and 0056, Billy’s preserved score, and the recorded qualifier controls.

### Limitations and blocked checks

- The note records the proposed path. The Wepwawet and Eye comparisons and fresh transfer remain NOT_RUN at publication.

### Next steps

- Start with Sweeps-01 and the existing admission verifier. Freeze the separate Wepwawet comparison before running it, then test an Eye link after stable traces are available.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
