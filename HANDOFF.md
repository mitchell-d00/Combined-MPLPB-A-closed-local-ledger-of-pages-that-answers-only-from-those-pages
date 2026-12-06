# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ba7cefc9c5fd25b203254e408f2c4b7d0e023c3b` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `9587c8baccec2d453f2adb719b1c449615f0d679074ba4a47b79e26502920f1c`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Give this to Betty
Run: Casting / user-journeys-01 / Note 0083
PR URL: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/263
ZIP URL: https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/ab862d65ee87eba6adb3fe857173bfb2110e47b4/handoff/al-notes/packets/0083/user-journeys-01.zip
Full commit: ab862d65ee87eba6adb3fe857173bfb2110e47b4
ZIP path: handoff/al-notes/packets/0083/user-journeys-01.zip
Expected SHA-256: f2e55ba7c394e5b70397f6f89c2769ad706a7f2220f65f3b3672b91e614a024c

Verify the packet and follow HANDOFF-CONTRACT.md.
Start one new cumulative implementation draft from this exact commit.

Wait for required CI here and at both source pins in PINS.json.
Stop on required failure. Once gates pass, execute the ten journeys
strictly in order without intermediate M relay.

Preserve first outcomes and separate retests. Require compatibility,
exact-head CI and verified published ZIP readback before advancing.
Stop after ten or at the first unresolved blocker.
Return one consolidated report and verified ZIP to Al/M.

Preserve all existing holds. Independent user/Outside/BOA evaluation
stays NOT_RUN. No merge, release, deployment, Site write, external
repository change, eleventh task or further batch.

### Implemented scope

- Retain Journey 2 native supported quotation, missing-field refusal and corrected independent verifier. No shipped application code changes.

### Validation recorded

- Journey 1 published bytes and required exact reporting-head CI passed.
- The native CLI returned the exact accession date and refused missing shelf code in baseline and frozen candidate. The first verifier failure was preserved beside the normalized-body readback repair and five focused regressions.

### Limitations and blocked checks

- Independent user, Outside and BOA stay NOT_RUN. Journey 2 awaits published ZIP readback and required exact reporting-head CI.

### Next steps

- Publish Journey 2 evidence on #264, verify remote bytes and post the receipt. Advance only on exact-head required CI pass.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
