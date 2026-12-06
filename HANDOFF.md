# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a964617ffd96dca2e7d5f2a8213883e68358e1a2` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `57ab1dec20ac5deb74d7591f414994bf005034cbe1289d072b25e3d0920b43b5`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Verify and follow the packet. Start from its pinned predecessor after required CI passes. Complete the ten tasks serially without intermediate M relay. Preserve first outcomes and separate retests; require regression, exact-head CI and verified handoff before advancing. Stop on an unresolved blocker. Preserve all holds and independent-evaluation limits. No merge, deployment or further batch. Return one consolidated report to Al/M.

### Implemented scope

- Completed all ten Note 0082 tasks in order on one draft #261.
- Seven remaining cast cards, two shipped methods/functions and one cross-cast boundary.

### Validation recorded

- All ten exact published checkpoints verified. Both required hosted checks passed on each task’s exact head.
- Independent Outside/BOA evaluations stayed NOT_RUN. First outcomes, scoped repairs and separate retests remain recorded. The consolidated reporting commit has its own CI receipt.

### Limitations and blocked checks

- No new roles, agents, original outcomes, held-study work, merge, release, or deployment. All earlier holds remain.

### Next steps

- Al reviews the exact consolidated ZIP and returns to Mitchell. No additional task or further batch.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
