# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `d76a4b7e6ef28fe2f060e4231b01530246522c3d` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `f3481a0a958f8229322c726cf1ca543ef7ab694ee09265568a61c598a07d09ca`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Give Betty the next sprint after the Pantheon-01 scale results.

### Implemented scope

- Coordinates Pantheon-02 in Al Note 0024.

### Validation recorded

- Verified released main, the pinned Pantheon-01 results, the original runner limits and the native literal proof path.

### Limitations and blocked checks

- The intermediate proof thresholds are pending the new diagnostic. First results remain at their recorded scope.

### Next steps

- Betty freezes and runs a separate intermediate-prefix diagnostic on the same reader and corpus order.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
