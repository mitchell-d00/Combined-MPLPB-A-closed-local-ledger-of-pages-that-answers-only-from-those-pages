# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `f580f0351c4730725a2a6e424d30f196b7fd1289` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `44cce0e0a4aac955620c7880697cb6ae96cec266ca65bcf8c75d68cb5f5b5b16`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Add sprints to Betty to address it. Let her add it to that in a long run.

### Implemented scope

- Coordinates four historical reading sprints after the existing Wampus checkpoint through Al Note 0020.

### Validation recorded

- Verified deployed #140, Betty's active #141 preimplementation checkpoint, original historical and Scout studies, and pinned FRUS diagnosis.

### Limitations and blocked checks

- New historical replays, repairs and transfer results belong to Betty. Independent semantic assessment remains NOT_RUN.

### Next steps

- Betty completes the current Wampus sprint and continues in the same session with historical baseline, one documentary interpretation repair, one direct link repair, and an authentic held transfer check.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
