# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `4fff091216a0a3ce19ce516c2867ea1523290400` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `23b11d015f8206ae0ac8f656595aa3711141631ae2ea509a6ad91a5d3b84c887`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Add this to Al in team-building

### Implemented scope

- Add Mitchell’s supplied wording verbatim under [Mitchell’s direction for Al](docs/TEAMBUILDING.md#mitchells-direction-for-al) within the canonical Al role.
- Link the original retained reports behind the matched handoff and Argus-to-Eyes examples.

### Validation recorded

- Compared the inserted passage with the supplied text and checked that it sits between the Al role and Repository Al Notes sections.

### Limitations and blocked checks

- Documentation records a working approach for Al and grants no additional authority. The examples cite retained evidence.

### Next steps

- Incoming Al can read the direction from the TeamBuilding Al entry during the usual handoff.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
