# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `83a50b8b19112c56ba24665d56d68963b71a0e4a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `5bfc5f0b31b7b293a354a69d5889fd7c52fa7a1582825160ba136ce7d17f64fb`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s get that cooking

### Implemented scope

- Al Note 0030 scopes the Concordance original-byte readback control and keeps its measurements separate from navigation.

### Validation recorded

- Verified the existing projection and original-byte roundtrip code and test-module bytes against Pantheon-03. All eight focused source-mapping and documentary-original tests passed locally. Inspected the FRUS projector and existing fragment map.

### Limitations and blocked checks

- The Concordance companion cases are proposed and unrun. FRUS fragment pins do not imply raw coordinates for every projected passage.

### Next steps

- Betty freezes the original-byte companion cases and reuses the pinned source mapping and native checks.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
