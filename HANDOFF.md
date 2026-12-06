# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `6314f324cbfdb28d97c460d537293985a87dc5a0` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `3f8da3a2e956cb8b7f139da8548604512f7efc019b43c024cbd0de2844dbf4a7`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Verify and follow the packet. Start from its pinned predecessor after required CI passes. Complete the ten tasks serially without intermediate M relay. Preserve first outcomes and separate retests; require regression, exact-head CI and verified handoff before advancing. Stop on an unresolved blocker. Preserve all holds and independent-evaluation limits. No merge, deployment or further batch. Return one consolidated report to Al/M.

### Implemented scope

- Note 0082 task 7. Authorized ordinary public dummy ZIP and separate staged documentary fixture.

### Validation recorded

- First six members cleared required exact-head checks. Frozen Tartarus verified the local card and two incomplete contrasts, plus 11/11 regressions.
- First delivery audit reported the unclassified dummy file. Registered exact original dummy bytes and retained the error in the sealed return.

### Limitations and blocked checks

- Public dummy verification recorded separately. No real staged payload or participant. Tasks 8–10 NOT_RUN. All prior holds remain.

### Next steps

- Publish and verify the exact ordinary dummy and both required jobs before Book Club.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
