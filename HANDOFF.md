# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `48e9f682e1b16fe9ca490c97cba0a6c5d1c33d41` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `9c7f8dab1b47de0130ef975289fa3a0d8eedc1fd8891870e44f385eace481c0c`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

•  re-entry time, repeated explanation, lost tasks, source fidelity, correct-deliverable rate under matched conditions
•  paraphrase reach vs source-boundary discipline
•  historical reconstruction vs passage location
•  longitudinal feasibility for assistive continuity
•  comparative trials against strong conventional baselines and modern agent memory ad to goals in this sprint let’s call the sprint set Mnemosyne

### Implemented scope

- [Al Note 0060](handoff/al-notes/0060-mnemosyne-continuity-goals.md) adds Mnemosyne to Al’s goals with distinct measures and matched comparisons.

### Validation recorded

- Verified the discovery and recovery notes at the exact heads of #194 and #195. The notes retain the first grades, the subset used for matched costs, and the unmeasured human effort.

### Limitations and blocked checks

- The new Mnemosyne comparisons remain NOT_RUN. Earlier frozen outcomes keep their original scope.

### Next steps

- Freeze a fresh re-entry comparison with agreed evidence requirements and matched conventional and agent-memory arms.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
