# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `859eed3b903ce1a2012a3216128b2e23277a92a8` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `accbd1bb2550d8ddaefcd67253aad9456dd651b0ebcd53c24cd5b3dc6a3456f1`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Note it in Readme as a 3rd path observation

### Implemented scope

- Add Nabu as the third route in the root README after Use MPLPB and Develop MPLPB.

### Validation recorded

- Checked the route order and retained the evidence guide and Gremlin and Chronos links.

### Limitations and blocked checks

- The Nabu link leads to a separate public project index.

### Next steps

- Follow the README observation route to inspect projects and public evidence through Nabu.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
