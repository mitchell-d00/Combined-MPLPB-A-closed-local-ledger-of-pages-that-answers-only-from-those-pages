# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `292e643b7dc1428fb25ed9fa46847205872c195e` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `b80acc47333636d10d1676a192d84893ed38546891fd7034a23cb0b5d3bba95c`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s do that

### Implemented scope

- Move working quickstarts ahead of role names; retain four-path full-system and modular scope.
- Refresh current status and add CI snapshot drift detection without rewriting historical entries.
- Prepare Note0085 bounded conversation rewrite/native factual routing with preserved prototype and first diagnostic.

### Validation recorded

- Published native quickstart ran verbatim in a new venv:13/13 checks pass.
- Seven status drift controls and five existing documentation-audit tests pass.
- Infrastructure synchronization and current-status118-input snapshot pass.

### Limitations and blocked checks

- No general conversation support, prototype integration, CLI-output change, actual Python3.8 run, public registry release or evidence migration in this cleanup.
- Additional full worktree ran out of space; used a pre-existing clean checkout. No retained bytes removed.
- Hosted final-head CI and archive qualification are subsequent observations.

### Next steps

- Publish/read back cleanup evidence and Note0085 packet; ordinary Betty implementation may start after its exact-packet verification.
- Keep #241 held,#182 original failure preserved and all other holds; no merge/release/deploy or Journey10.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
