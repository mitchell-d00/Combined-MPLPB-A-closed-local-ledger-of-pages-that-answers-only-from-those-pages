# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `1dd8446daaa4ff2ffbbf54884f0dfeb310285de6` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `a876e8bf9aae43bfc7b812129ce9a9f3e78cce2f649eb4ab6ad8a37c45a198ce`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Freeze a fresh handoff packet with one current decision, one superseded decision, and one unfinished task. Compare MPLPB’s linked handoff, a maintained conventional handoff with Git search, and a current agent-memory setup under matched conditions. Score exact evidence and equivalent wording with a rubric frozen before the run.

Measure time to the first correct, source-checked step, repeated explanations, dropped tasks, source fidelity, and correct deliverables. Keep #194 and #195’s original grades and publish the new first returns in a separate draft.

### Implemented scope

- Freeze the [matched handoff pilot](evaluation/archival-inspection/handoff-matched/PROTOCOL.md) from main 1dd8446daaa4ff2ffbbf54884f0dfeb310285de6. Keep PRs #194 and #195 at their original grades.

### Validation recorded

- Harmless local inference succeeded and LangGraph SQLite reopened its checkpoint. All frozen packet hashes matched before exposure.

### Limitations and blocked checks

- Codex CLI preflight stopped at HTTP 401 before a case ran. The measured memory arm uses the separately pinned LangGraph SQLite checkpointer. One packet and one model per arm, with same-operator preparation and scoring.

### Next steps

- From evaluation/archival-inspection/handoff-matched, run sha256sum -c FROZEN_SHA256SUMS, then, with the pinned local runtime, python -B run.py --out /tmp/handoff-matched-first.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
