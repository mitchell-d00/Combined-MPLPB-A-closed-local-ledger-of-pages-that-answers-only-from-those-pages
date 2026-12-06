# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `7b533f5ed9ca7861b6373eb3ed2129fdc14c9eb4` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `0489707992ae22d260e7681c0b09025d2d5b2e7d563581553bad35ba13f6c383`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty — Casting / casting-batch-01 / Note 0081. Verify and follow the packet. Start from the pinned Charon checkpoint specified in PINS.json. Complete the ten members in order without intermediate M relay. Preserve first outcomes and separate retests. Advance only after each member’s acceptance, regressions, verified ZIP handoff and required exact-head CI pass. Stop the chain on a required failure or unresolved blocker. Return one consolidated report to Al/M. Preserve all holds; no merge, release, deployment or further batch.

### Implemented scope

- Completed Casting batch 01 in assigned order and published the ten checkpoints in draft #259.
- Shamash citation clarification and Janus’s bounded revision-local guide/navigation. Eight other members used existing behavior.

### Validation recorded

- All ten member artifacts passed exact-commit remote SHA-256, CRC, inventory and member verification, and each required exact-head gate passed before advance.
- First misses, blockers and separate retests remain pinned. The consolidated return’s own delivery and hosted status appear in its draft receipt.

### Limitations and blocked checks

- No independent Outside result, deployed validation claim, historical regrade or widened execution authority. All prior holds remain.

### Next steps

- Al reviews the sealed consolidated evidence and reports to Mitchell. No additional member, batch, merge, release or deployment is authorized.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
