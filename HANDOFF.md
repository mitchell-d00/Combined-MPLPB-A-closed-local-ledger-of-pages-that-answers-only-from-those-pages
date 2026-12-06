# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `29f876384ef087e9d19f5105ce89573cd168b5ff` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `79f96e8a0e818b31a7e656d053590db0f5566d11f217b0ccfcfdd247fe013893`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s spin next 10 on Betty

### Implemented scope

- Prepare Note 0082 / casting-batch-02 for Betty after accepted batch 01.
- Ten serial tasks: seven remaining cast cards, two additional shipped functions/methods, one BOA seam; no invented new cast or independent participants.
- Carry forward baseline/first-result preservation, scoped repairs, affected regressions, exact-head CI and verified checkpoint gates without intermediate human relay.

### Validation recorded

- Checked live main and #259 source head, current Comfort Map/card inventory, additional shipped functions, relevant native operation and public proposal pins.
- Verified prior Note 0081 assignment ZIP and its seven payload hashes before reusing the serial-task contract.
- At initial check, predecessor review-head required archive-first/regression were still running; fresh success remains a start gate. Assignment publication checks recorded in receipt.
- First preparation documentation audit found the inherited Hangout header marker mismatch; corrected the current marker without editing dated posts and retained the failure in PREPARATION-CHECK.json.

### Limitations and blocked checks

- Assignment only: ten tasks NOT_RUN and acknowledgment unobserved.
- Outside/BOA fresh independent evaluation remains NOT_RUN; role text is not runtime enforcement.
- All original study holds remain; no merge/release/deployment, Site writes, private disclosure, real held-stage release or further batch.

### Next steps

- Publish and verify the new assignment ZIP and own UTC Al receipt with literal Betty starter.
- Betty starts a new branch from the pinned accepted predecessor after verifying required CI, then completes ten serial checkpoints or returns the first unresolved stop.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
