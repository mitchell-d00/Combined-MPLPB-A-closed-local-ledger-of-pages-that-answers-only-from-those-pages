# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `30f81da1c4defc4c2bb3878cb91cdd3d12c30d3a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `59528fa0a06fece082088c71f26ccd505c9f588684ecffd00493f59f57b8cc79`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s merge what’s finished note what’s open call it a day

Note in Al notes I used yiu to merge and make sure Betty is in loop I’ll start with her tomarrow so give4 her her next couple spins too for the morning

### Implemented scope

- Record Mitchell’s authorization for Al to merge completed Tartarus work on PR #169.
- Record the open work and provide Betty’s two morning spins.

### Validation recorded

- Verified the exact Tartarus candidate at 3a92c74b3e273b37fecc918468d80506ecd5ce13 passed 12 hosted checks and the merge was recorded at 859eed3b903ce1a2012a3216128b2e23277a92a8.

### Limitations and blocked checks

- Codex-to-Codex recovery, private custody, independent judging and live footnote transfer remain NOT_RUN.

### Next steps

- Use [Al Note 0045](handoff/al-notes/0045-tartarus-closeout-and-morning-handoff.md) to resume Tartarus from the merged checkpoint.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
