# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `76b6654031016b8aa863bd47747aae48714fb629` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `67d30950dc274f6c68771ca15b33b1c582527879ced76d071ff54fd0a6ced293`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Mitchell is using Al for infrastructure fixes and will start Betty’s research spins with her.

### Implemented scope

- [Al Note 0048](handoff/al-notes/0048-infrastructure-and-argus-pr-watch.md) ties the two infrastructure candidates and the Argus draft to Betty’s handoff.

### Validation recorded

- Both infrastructure candidates passed all 12 hosted checks and the combined tree merged under Mitchell’s direction at 8382ab16.
- GitHub readback matched all 12 changed Argus paths at d355fc3c. The first and refreshed hosted comparisons each found 14 relationships to review and 143 unchanged.

### Limitations and blocked checks

- Argus reads Gremlin’s declared relationships. The separate Betty trial and follow-up disposition remain open.

### Next steps

- Use Note 0048 for the Argus trial. The Tartarus recovery and custody prerequisites are recorded in Note 0045.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
