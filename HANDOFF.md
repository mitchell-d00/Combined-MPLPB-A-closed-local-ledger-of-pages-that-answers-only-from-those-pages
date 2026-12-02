# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a928892e6192a3bea25084844a0a7c3b651b3576` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `6befaa8a4b92643e370bdcaa62ec58b8f152dc9b123d75abd3fac520cdc9e405`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Spin her

### Implemented scope

- Publish Al Note 0065 assigning one bounded unchanged-host read-order study: 12 ready/missing permutations and three uncertainty/recovery contrasts, with a new prospectively frozen state-based criterion.
- Retain #209’s 1/2 frozen grade, original scorer and first returns. Any new diagnostic replay is separately versioned and labelled consumed. No runtime repair, model inference, merge, deployment or additional study.

### Validation recorded

- Verified 106 freeze/candidate/evidence hashes and reproduced all three #207–#209 archived scores byte for byte without model inference or action execution.
- Both fresh B raw action sequences and call counts match their retained records; the ready audit file matches its terminal event digest. The sole missing-case failure was the frozen closure_trigger ordering criterion.
- Read the bound/terminal host and scorer: blocked closure requires both decision proofs and certified task absence, while the old scorer requires the task-error read itself to be last.
- Documentation audit passed for 1,506 documents and 68 indexed evaluation families; historical metrics were not rerun.
- Gremlin refresh and freshness check passed on 77,636 tracked paths.

### Limitations and blocked checks

- Al changed coordination documents only. The 12-order plus three-contrast study and its prospective acceptance version are NOT_RUN.
- The original binding, preservation and fresh grades retain their own scopes. Same-operator lab work does not establish independent semantic evaluation, producer authentication or actor-authored findings.

### Next steps

- Betty acknowledges Al Note 0065 at its exact publication commit, freezes the independent state oracle and test schedules, executes the unchanged-host matrix once, and publishes one draft PR with its first result or blocker, hashes, independent readback and score-only replay. Stop for Al/Mitchell review before any runtime repair.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
