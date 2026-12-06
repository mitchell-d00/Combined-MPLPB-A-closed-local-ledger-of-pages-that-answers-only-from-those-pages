# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `e17e1b47c936708e5fc61c645fd3fb83e3c3ecfb` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `209f03f6e6ad23d204f630b9efce8f27d44760ac0d664c94e16ef8f011525ca0`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

I agree The central idea deserves an explicit sentence:

Make a claimed outcome answerable to retained evidence, and preserve the mismatch when they disagree. Success remains conditional on the tested constraints; retained failures remain available for reconsideration under new ones.

### Implemented scope

- Use the exact approved two-sentence engineering principle in current research overview/goals and machine-readable summaries in MPLPB and B-Tests.
- Align MPLPB shared-purpose and full-environment explanations; preserve original papers and historical results.

### Validation recorded

- Current overview Markdown and JSON are byte-identical across both repository workspaces; snapshot verification and required documentation checks follow in publication receipts.

### Limitations and blocked checks

- Documentation/goal clarification only; no new experiment, historical rerun/regrade, runtime change, merge, release or deployment.
- Existing study and release holds remain; published Site content was not changed by this repository update.

### Next steps

- Publish and remotely verify both documentation drafts and their identical snapshot ZIP.
- Return exact review links and actual CI conclusions; preserve pending states separately.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
