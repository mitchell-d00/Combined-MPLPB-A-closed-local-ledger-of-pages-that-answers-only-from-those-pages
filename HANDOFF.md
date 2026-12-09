# Repository handoff

Last reviewed: 2026-12-09.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `c1e54cbe2593a2bb5b3cb495379a5e7a26cd623c` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `cd97620bf452238e2d9a8d3b3e5e90335d2fc73e35d3bf118eed1f3275c33921`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Test fix in sandbox; if confirmed ship and merge; then finish paper/history in both repositories.

### Implemented scope

- Integrate only the bounded explicit-record Current Status wording and its preservation controls.
- Keep first cold result, guided operator continuation and separately frozen sandbox repair distinct.
- Publish paper and original ZIPs in papers/history in both repositories after shipping qualification.

### Validation recorded

- Baseline16/20 candidate expectations retained; candidate20/20 with five matching canonical witnesses and15 zero-claim controls.
- Focused unit first missing-fixture setup error retained; corrected103/103 onPython3.10.22.
- Baseline/candidate unchanged public packet each900/900 positives and200/200 withholds; candidate900 exact field/value checks.
- Clean offline replay succeeded from frozen source archive with Python3.12.

### Limitations and blocked checks

- Not an unseen evaluation or human pilot; existing holds unchanged.
- PR integration CI and merge/deployment remain separate; no product merge claimed yet.

### Next steps

- Run actual-head required CI and merge this specific fix only if all required checks pass, as Mitchell authorized.
- Finish pinned diagnostic paper and publish both repository history copies.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
