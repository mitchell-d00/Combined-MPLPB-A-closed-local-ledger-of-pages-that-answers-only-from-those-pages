# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `4a86a400898a0c1b1b31e77e70b1353e83dd9417` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `b83c2ec824ef8126c2c051279db703b6d2684611e4b1bdef33009d82b6ac1132`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s do that — Note0085 / conversation-rewrite-01

### Implemented scope

- Betty verifies assignment038426f8 packet and all11 source pins; reuses clean9B checkout on a new branch.
- Freeze prospective whole-question policy,24-case visible same-operator fresh batch and plan before runtime changes.
- Freeze complete baseline/candidate grading harness before any baseline or runtime edits.

### Validation recorded

- Assignment ZIP outer SHA/CRC/exact six-entry inventory and five member hashes verified.
- Original prototype SHA verified;11 source pins at main292e643 verified.
- No baseline or feature qualification executed; no runtime source changed.

### Limitations and blocked checks

- Not independent or blinded. Conversation feature NOT_RUN and not implemented.
- Assignment hosted checks pending, no failure observed at last read.

### Next steps

- Publish/read back prospective packet and own acknowledgment.
- Freeze baseline harness, retain actual original outcomes, then implement bounded native rewriting/factual routing. All holds remain; no merge/release/deploy/Journey10.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
