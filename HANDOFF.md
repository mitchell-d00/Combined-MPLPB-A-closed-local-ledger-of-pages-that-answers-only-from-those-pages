# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `6daf8125f66cbfed1a77e2c214501ffda49a26d9` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `f9dc37620050e882684426b798b47ab6e80079c148e30415a99f8e27a3e8d819`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s introduce it to your notes so on next spin Betty can test it with Argus

### Implemented scope

- Al Note 0028 introduces Argus Concordance as a cross-chunk discovery aid and defines a separate matched comparison alongside Argus-01.

### Validation recorded

- Reviewed Al Notes 0026 and 0027, PR #146’s retained candidate report at de4698c1, and the existing historical discovery and declared-reference contracts.

### Limitations and blocked checks

- The Concordance comparison is proposed and unrun. The core Argus and membership controls retain their separate outcomes.

### Next steps

- Betty pins the verified baseline and freezes the Concordance hints comparison alongside the next Argus run.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
