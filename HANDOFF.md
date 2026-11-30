# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `7c6f056d28f1c48018473059ca8340f3a997d9a8` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `4860b1e5dc1ee8a53be1a98834636adfdece21dde9ea929852088ce36d5de9fe`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

And record prompts used in experiments

It’s tested on GitHub capable machines

### Implemented scope

- Al Note 0043 retains the Grok web prompt and supplied first response. It indexes the earlier Charon prompts and records the GitHub-capable scope.

### Validation recorded

- Verified the candidate head of open PR #163. Grok’s answer named repository files and summarized broad roles and history. Its exact source revision and use of Charon were unverified.

### Limitations and blocked checks

- The Grok web prompt, incoming Al prompt and read-only Betty prompt had different run conditions. The Grok reply does not establish exact Charon recovery.

### Next steps

- Record the exact submitted prompt, link, and first response for each prompt-driven experiment. Keep the observed access path and revision uncertainty with the report.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
