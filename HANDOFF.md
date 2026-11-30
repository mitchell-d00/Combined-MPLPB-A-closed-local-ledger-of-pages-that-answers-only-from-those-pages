# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `da422d98820d825d6cccd8f44eb6b4d80a177568` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `0481927b880e0588888abee1ac6a049e1e5dc4620ba47d21414dad0504e8b39f`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s give Betty her next spin

Note in Al notes experiment of paper 158

### Implemented scope

- Al Note 0037 scopes a lab-only verified original-footnote mapping after the #158 diagnosis.
- Al Note 0038 pins the author-supplied Continuous Empirical Development v1.0 PDF by SHA-256 and records #158 as a separate example of stopping at a diagnosed blocker.

### Validation recorded

- Verified main 824d28ce, #158’s exact checkpoint c72ca4cb, the retained first result and frozen protocol, and the released FRUS projector.
- Read the paper’s scope and stopping rule and checked the PDF digest and #158’s first diagnostic results.

### Limitations and blocked checks

- The mapping experiment remains proposed. The original #158 native misses, #156 fresh misses and unrun downstream stages retain their recorded scope.

### Next steps

- Betty freezes and tests one source-derived locator receipt for Document 21 with exact-span and stale-binding controls.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
