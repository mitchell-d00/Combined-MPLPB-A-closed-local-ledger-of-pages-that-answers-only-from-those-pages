# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `de4549c9fad842f5f3623b30535f917776d28b39` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `a17dcbd18b57e7ad45e7d9c8643165e2a95c24ceed6145d8e37af1dcbd381fe3`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make a note on the gitlab trick for blind , keys, or stored etc and recovery

### Implemented scope

- Record the temporary private GitLab lab for blind runner packets, evaluator keys, first returns, and workspace recovery.
- Link the custody method from the numbered Al Notes index.

### Validation recorded

- Checked the recorded authority and scope against the corrected PR #167 custody instruction and pinned Betty checkpoint.

### Limitations and blocked checks

- GitLab readback and restart recovery remain unverified in this note.

### Next steps

- Use [Al Note 0044](handoff/al-notes/0044-temporary-gitlab-lab-custody.md) for custody setup and record the actual readback and recovery in the experiment’s Betty Note.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
