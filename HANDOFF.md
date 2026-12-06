# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `e17e1b47c936708e5fc61c645fd3fb83e3c3ecfb` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `b2366c1ccbedb8a8fc39c3ef6f9d720bf8ce13b0823e15b05049282a3d65229b`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s give her sprints
Earlier batch direction: Once we test her on the single we can do sprints on each cast we can do 10 at a time one after the other

### Implemented scope

- Prepare Casting batch casting-batch-01 for Betty: ten named members in strict sequence after the accepted Charon pilot.
- Authorize routine scoped implementation/checks/repairs/public checkpoints without intermediate human relay, with exact-head CI and verified delivery gates before each advance.
- Prepare assignment only; no member execution or automatic dispatch by Al.

### Validation recorded

- Checked live main, #257 latest head and exact pilot review-head CI: ten success and three in progress, zero observed failures.
- Inspected current cast/function mappings and relevant public source entry points; packet verifier and repository publication checks follow in the PR receipt.

### Limitations and blocked checks

- Pilot review head must finish required CI successfully before first member begins.
- All ten members remain NOT_RUN and Betty acknowledgment is unobserved.
- No merge/release/deployment, next batch, private disclosure, held study, independent Outside trial or historical regrade.

### Next steps

- Publish and remotely verify the assignment ZIP, record own timestamped Al receipt and literal Betty starter.
- Betty verifies prerequisite CI, completes each member and verified checkpoint serially, then returns one consolidated result or first-stop report.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
