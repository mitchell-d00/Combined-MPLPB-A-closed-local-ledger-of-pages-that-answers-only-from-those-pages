# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `c9ea7127488a1547a65100d6ac136ab021e77725` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `2f37d2d2fcfb4172653c269468d34c2f5a75076cd9c08fd061560d4dfa2fec4d`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Freeze a fresh handoff packet with one current decision, one superseded decision, and one unfinished task. Compare MPLPB’s linked handoff, a maintained conventional handoff with Git search, and a current agent-memory setup under matched conditions. Score exact evidence and equivalent wording with a rubric frozen before the run.

Measure time to the first correct, source-checked step, repeated explanations, dropped tasks, source fidelity, and correct deliverables. Keep #194 and #195’s original grades and publish the new first returns in a separate draft.

### Implemented scope

- Publish the [matched handoff pilot](evaluation/archival-inspection/handoff-matched/RESULTS.md) in draft PR #196. Keep #194 and #195 at their original grades.

### Validation recorded

- Frozen protocol and rubric preceded model exposure. The first freeze matched remote readback across all 20 changed files. After correcting the bundle branch selection, all three arms returned.
- Linked and conventional verified 0/3 exact references. Memory verified 3/3 and stopped before the audit. Equivalent findings scored 0/3 in each arm. No arm delivered the checked receipt audit or supplied a time-to-correct-step measurement.
- The published first-return bytes reproduce the first score under the frozen rubric. Setup failures are retained separately.

### Limitations and blocked checks

- One new synthetic trial per setup, fixed order, same-operator preparation and scoring. Git search was available and unused. Total times measure return, and no completed step had a measurable time.
- Codex CLI preflight stopped at HTTP 401. The memory comparison uses the pinned LangGraph SQLite checkpoint with the same local model as the other arms.

### Next steps

- From evaluation/archival-inspection/handoff-matched, run sha256sum -c FROZEN_SHA256SUMS, sha256sum -c FIRST_SHA256SUMS, and python -B run.py --out evidence --score-only to replay the recorded grades.
- Leave draft #196 for Al. Freeze another packet before any follow-up and keep this first result fixed.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
