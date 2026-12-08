# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `292e643b7dc1428fb25ed9fa46847205872c195e` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `463543b820a22da2581a0d1b384db86d00fa9173ff9220299c70d04a72c40801`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Also the turn don’t update in main body but imp follows turns well in the feed

### Implemented scope

- Fix Nabu main turn card to follow the same verified feed as its receipt footer; preserve curated history.
- Publish separate evidence-only receipt for Site version44. Betty9B is separate draft #267.

### Validation recorded

- 14 existing Python tests and existing feed controls passed.
- New main/footer integration control passed and fails on original script.
- Native Site version44 deployment succeeded; live browser main/footer both show BettyStart 9B receipt and refresh correctly.

### Limitations and blocked checks

- Managed local preview failed; retained separately from successful production verification.
- No claim 9B completed or independent Outside/BOA executed.

### Next steps

- Mitchell can inspect published Site and receipt.
- Betty continues Note0084 in #267. Keep #241 held, #182 preserved and Journey10 NOT_RUN.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
