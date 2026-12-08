# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a0d52efa80e8b766fe5cac67c0760e3e2d37fb14` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `afe28b8b1abd5e96b111d8d086bafb275ae0444ae711db77d8c96d2d80bd874f`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s do that — Note0085 / conversation-rewrite-01

### Implemented scope

- Betty verifies assignment038426f8 packet and all11 source pins; reuses clean9B checkout on a new branch.
- Freeze prospective whole-question policy,24-case visible same-operator fresh batch and plan before runtime changes.
- Freeze complete baseline/candidate grading harness before any baseline or runtime edits.
- Retain unchanged baseline from extracted a0d52e and prospectively distinguish lexical ambiguity from verified contradiction before implementation.

### Validation recorded

- Assignment ZIP outer SHA/CRC/exact six-entry inventory and five member hashes verified.
- Original prototype SHA verified;11 source pins at main292e643 verified.
- No baseline or feature qualification executed; no runtime source changed.
- Baseline external oracle14/36 and10/23 reproduced; structured13/36 and9/23; fresh8/24,development5/9,chat4/7.
- Zero network calls; original source bytes unchanged.

### Limitations and blocked checks

- Not independent or blinded. Conversation feature NOT_RUN and not implemented.
- Assignment hosted checks pending, no failure observed at last read.

### Next steps

- Publish/read back prospective packet and own acknowledgment.
- Freeze baseline harness, retain actual original outcomes, then implement bounded native rewriting/factual routing. All holds remain; no merge/release/deploy/Journey10.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
