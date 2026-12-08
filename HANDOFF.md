# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `292e643b7dc1428fb25ed9fa46847205872c195e` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `97b9854d332f0c6fe16c48d8b7bbb0aed8037cdb069677a77bec56ffcccbac4e`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Do 9B next: ordinary development without that blind-session relay. Let’s get Betty on it
Note * Keep #241 held until you want to participate in the relay.
Note * Leave #182’s failure preserved for a later focused experiment.

### Implemented scope

- Publish Al Note0084 for ordinary 9B portable source-collection backup/restore development by Betty; prepare no blind-session relay.
- Keep #241 held and #182 original failed experiment preserved. Journey10 remains NOT_RUN.
- Nabu main-card synchronization is separate scoped Al Site work; not part of Betty product assignment.

### Validation recorded

- Source storage/routes and documentation inspected at main292e643b; exact source-file hashes recorded.
- Prepared packet outer SHA-256, CRC, exact inventory and all member hashes verified locally. No 9B implementation or case execution.
- Fresh live main rules recorded: strict archive-first/regression under app15368.

### Limitations and blocked checks

- Betty acknowledgment, implementation and new qualification remain NOT_RUN at assignment freeze.
- Published assignment readback and its hosted CI are subsequent observations. No main merge/release/deployment or held-study change.

### Next steps

- Publish and remotely verify assignment ZIP; record own public UTC/Imp assignment receipt.
- Deliver the exact pinned assignment to Betty for one ordinary implementation draft and return to Al/M.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
