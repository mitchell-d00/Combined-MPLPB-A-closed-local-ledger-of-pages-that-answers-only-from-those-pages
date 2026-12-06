# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `87ea115a30eb04b8eb5094a7053cc4fc97b2c395` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `56d1368650ab8166b8319df6b882a5b2abe4201c9a459f65d037037f28c5d84b`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Verify and follow the packet. Start from its pinned predecessor after required CI passes. Complete the ten tasks serially without intermediate M relay. Preserve first outcomes and separate retests; require regression, exact-head CI and verified handoff before advancing. Stop on an unresolved blocker. Preserve all holds and independent-evaluation limits. No merge, deployment or further batch. Return one consolidated report to Al/M.

### Implemented scope

- Note 0082 member 1. Clarify M as the directing user and retain original identifiers and attribution.

### Validation recorded

- Verified starter, prior review archive and all 13 exact predecessor checks.
- Working public route and scope contrast reproduced. Separate M retest passed 10 Python checks and JavaScript API.

### Limitations and blocked checks

- Required exact-head CI and readback take their own receipts. Members 2–10 remain NOT_RUN. All holds remain.

### Next steps

- Verify remote artifact and required hosted checks before Eleos.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
