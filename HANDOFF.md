# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `c1a6d98e9838aaa68997ba99a778c0c1636f660f` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `58db08c2f30f5b6a67bff02a92545bd9e6022a2e89d71df092cbfcf1beb98c09`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Can we do that

### Implemented scope

- Al Note 0032 scopes separate recognition and witness-discovery measurements after the retained authentic-source miss.

### Validation recorded

- Verified main 895b2f4c, both lab merge pins, #151 at a549a7c0, its audited first result and freeze, and the pinned publisher XML pointer from d113 to d114.

### Limitations and blocked checks

- The new follow-up remains proposed. The consumed packet found zero hints and leaves authentic transfer open.

### Next steps

- Betty freezes one publisher-pointer recognition diagnostic and a separate held discovery comparison.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
