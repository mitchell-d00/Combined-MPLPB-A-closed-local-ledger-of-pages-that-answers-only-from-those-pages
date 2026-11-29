# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `fc3c6550c3accc7ba1391295c180a33d5182abe4` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `13f9a0420ed71049927334190e8502ff38605c181555a0e9f6927e3f07ecd3e3`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Start Pantheon-01 on a separate PR and acknowledge Al Note 0023. Keep the original 17 printed FRUS pages and 77 questions fixed. Freeze religious editions, page tiers, released runtime, budgets and both scoring tracks before running.

### Implemented scope

- [Current Pantheon Betty Note](evaluation/archival-inspection/pantheon-01/BETTY_NOTE.md).

### Validation recorded

- Pinned the released reader, public editions, scan leaf identities, real printed-page totals, operator packets and scoring rules.

### Limitations and blocked checks

- OCR and printed notes preserve scope limits. Historical held material, PR #142 and production dispatch retain separate dispositions.

### Next steps

- Read back the freeze, run a clean preflight, then replay all four tiers and score the separate religious packet.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
