# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `bc2020f0d362530f1326c9d6a2889a58cf852b58` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `88fdc51f5a3e88be7898dddb27087f6a2cf3f4a83f6aefb5bf3fc96e52d062ec`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Do 9B next: ordinary development without that blind-session relay. Let’s get Betty on it
Note * Keep #241 held until you want to participate in the relay.
Note * Leave #182’s failure preserved for a later focused experiment.

### Implemented scope

- Implement Note0084 portable one-source-collection backup/restore via native host and generated standalone API/UI, with original bytes, native provenance and staged validation.
- Prospective format and 24 native classes plus real separate-context browser transfer frozen before execution.
- Global chats/workspaces excluded. #241 held, #182 preserved, original Journey9 stop and Journey10 NOT_RUN unchanged.

### Validation recorded

- First extracted candidate bc2020f0d matched22/24 native cases. Original first failures and invalid-location setup run retained; no regrade.
- Original ordinary color question is refused by unchanged reader. Prospective retest preserves that and adds explicit record-field positive, inspected during diagnosis.
- First scoped archive omitted LICENSE, preventing standalone build before browser execution; original log retained. Next archive includes LICENSE.

### Limitations and blocked checks

- No passing feature claim before first qualification. No independent participants or new blind relay.
- No power-loss or arbitrary external-writer durability; native checksum integrity is not authenticity or source truth.
- Original plan did not pass. Two test instrumentation corrections and one known supported positive are separate retest; no reader repair or independent evaluation.

### Next steps

- Commit/archive/extract candidate, execute frozen first cases and affected regression; preserve all first failures separately from repairs.
- Publish verified evidence and exact-head required CI in draft #267; return to Al/M. No merge/release/deploy.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
