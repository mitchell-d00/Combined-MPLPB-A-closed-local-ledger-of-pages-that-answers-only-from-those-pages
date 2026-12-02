# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `2ed49fdff94d7955da78e919dcd92ad0ac08c218` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `54edca8b99b03385c0903cda2c026341bec7578bbb16ee7034198947c6d92e3b`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

yiu can note the Al switch in all notes Betty is doing

### Implemented scope

- Publish [Al Note 0061](handoff/al-notes/0061-al-to-outside-and-betty-preflight.md) on the Al Notes branch and link it from the notes index. Record the Al-to-Outside switch and Mitchell’s relay to the incoming Al.
- Record the scope of Betty’s local-only interface preflight while keeping its test materials and outputs in her workspace.

### Validation recorded

- GitHub readback confirmed draft #196 at 336272229a3a359d9a0a664eb02bbda204f5e9a0. The review of its runner and first returns confirmed that no arm produced the required audit file.

### Limitations and blocked checks

- This is a coordination note. Betty’s preflight was in progress and its result was unobserved.

### Next steps

- Incoming Al checks the pinned result and reviews Betty’s next report when Mitchell relays it.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
