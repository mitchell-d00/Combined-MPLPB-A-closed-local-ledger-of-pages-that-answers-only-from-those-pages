# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `efa0d59b1194642fede9826b3785309260444ba0` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `7678984ade3fbc65931bb1ccbfb71bd57e21ac6f6d00fc972c090c9cbf358e48`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Get Betty back on the historical sprint and record the Algorithmic Fame smoke test and how to repeat it as a history milestone.

### Implemented scope

- Records the smoke run, scoring seal, reveal, artifact hashes and replay steps in Al Note 0022.

### Validation recorded

- Verified the published #142 closeout and local runner, evaluator, rubric and source receipts.

### Limitations and blocked checks

- Exact reproduction requires authorized private packet and result access. Historical Sprint 4 and independent review remain NOT_RUN.

### Next steps

- Betty records the smoke-test milestone in Chronos project history and resumes runnable #142 work with the archived candidate and existing gates.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
