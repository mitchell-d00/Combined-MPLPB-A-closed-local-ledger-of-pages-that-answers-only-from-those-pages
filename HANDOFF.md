# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `636e7443cdb240ca041de91a6db4d7a98172a7da` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `105f47733542bf197edffb2fa9d56a57c4dcc33d251e286b4ee9f354e99a8cdb`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

The next useful comparison is search alone versus search plus Concordance, under a shared total budget.

### Implemented scope

- Al Note 0033 proposes a bounded ordinary-search and publisher-reference comparison with one total budget.

### Validation recorded

- Verified main 895b2f4c, the #151 and #152 draft pins and results, and the earlier D12 matched-budget discovery comparison.

### Limitations and blocked checks

- Combined search and Concordance remain proposed. Original recognition grades, authentic transfer results and the Argus-01 held packet retain their own pins.

### Next steps

- Betty freezes a single search-first routing policy and compares the two paths at matched budgets, preserving native checks.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
