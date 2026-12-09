# Repository handoff

Last reviewed: 2026-12-09.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `9047b1faddfa7ba7eebebaf211505319faf51afb` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `1d64df390ac2b3c0223afabc751a073726748194ae114169b410ddb40e5f6d13`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

docs/CURRENT_STATUS.md still calls #274 a "Bounded follow-up draft,"

### Implemented scope

- Correct present #274 shipping status and link its exact merged Pages receipt; preserve historical outcomes.
- Explain body-Name interpretation and Sunday-anchor restrictions under the external MCP default versus internal native/human delivery.
- Retain a synthetic actual-MCP profile observation and clarify stricter fragment bindings versus a full native question; change no runtime, defaults or holds.

### Validation recorded

- Actual MCP Runtime/ScopedApp on one sealed human-origin depth-zero ledger: internal supports full/alias/Sunday; external supports the full native question but withholds body-name proposal, alias and Sunday anchor.
- Documentation-only source edits; further documentation/infrastructure/status/handoff checks are recorded after execution in the PR receipt.

### Limitations and blocked checks

- The synthetic profile observation is narrow same-operator documentation verification, not independent-user or general semantic coverage.
- No additional language handling, profile policy change, merge, deployment, release or study execution authorized by this update.

### Next steps

- Publish and verify documentation evidence and draft PR; report actual checks and separate exact-head CI.
- Return the documentation correction for maintainer review; leave further wording coverage to a separately scoped Betty assignment.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
