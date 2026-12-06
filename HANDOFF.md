# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `3698dc63ce7d7fd896ea6fa3a9441ebfe1fe5345` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `8b0acbe89b7c654caec87384104817a051f2dff59217c110ac4bc3e3e85c8398`.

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

- Add and validate the cited-count calculator example with bounded source and unit checks and a public discovery link. Native modules unchanged.

### Validation recorded

- Journeys 1–7 passed published readback, compatibility and required exact-head CI.
- The baseline’s native reads supported both source fixtures. Chromium startup failed under the shell socket restriction before the arithmetic invocation.
- Actual calculator returned 25 from exact cited 17 and 8. Unit and source-pin contrasts stopped before browser dispatch. First startup exit retained beside separate candidate output and focused compatibility.

### Limitations and blocked checks

- Independent user, Outside and BOA stay NOT_RUN. Journey 8 is waiting on published ZIP readback and required exact reporting-head CI.

### Next steps

- Publish and read back Journey 8 evidence on #264. Record the receipt and advance only on required CI pass.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
