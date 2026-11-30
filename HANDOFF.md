# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `55c9970e178e05d146869a295c4a7dd6d103aaea` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `1981a0e030217d8dd8e8d8a7ffb5ac9e06ab69d13a9f5fd620a12d28f333da5a`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Replayed Argus at d355fc3c. The PR remains open as a draft for Al’s review at d355fc3c.

### Implemented scope

- [Al Note 0049](handoff/al-notes/0049-argus-existing-pr-rollout.md) reviews Betty’s trial and the existing-PR rollout gap.

### Validation recorded

- Replayed the exact Markdown report and matched Betty’s digest. Five focused tests passed. Verified both posted fixture JSON digests.
- Reproduced the workflow imports failing on the pinned #168 head. Pinned Argus code separately read the older PR snapshots and produced the recorded report.

### Limitations and blocked checks

- The published JSON was verified. Betty’s local evidence ZIP was unavailable to Al.
- The rollout change remains proposed. The #172 draft is unchanged.

### Next steps

- Use Note 0049 to compare the pinned watcher on a branch predating Argus before enabling the watcher for general PR use.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
