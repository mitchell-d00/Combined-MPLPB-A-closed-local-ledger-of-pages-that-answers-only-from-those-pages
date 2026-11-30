# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `54ec8841948489564a05ee9011f51b1449918db7` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `16220229a1b84031aa783cbeb241213966e586fc3f96c4a2837503bdbf2e67de`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Mitchell is using Al for infrastructure fixes and will start Betty’s research spins with her.

### Implemented scope

- [Al Note 0048](handoff/al-notes/0048-infrastructure-and-argus-pr-watch.md) ties the two infrastructure candidates and the Argus draft to Betty’s handoff.

### Validation recorded

- GitHub readback matched all 12 Argus draft paths. Its hosted report and local replay both found 14 relationship groups to review and 143 unchanged.

### Limitations and blocked checks

- Argus reads Gremlin’s declared relationships. The separate Betty trial and follow-up disposition remain open.

### Next steps

- Use Note 0048 for the Argus trial. The Tartarus recovery and custody prerequisites are recorded in Note 0045.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
