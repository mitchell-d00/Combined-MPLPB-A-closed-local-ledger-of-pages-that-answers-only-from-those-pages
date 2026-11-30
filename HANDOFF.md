# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `4edafa52918093193d855d77a36c9bfc4233f0ee` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `e9370252ffb70a15a6b9deeaa098327cf64ace8be1d5ccf78aa1a014b7d0960d`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Na no5 in a not under the image a Al note image in Readme can go to Al note too

### Implemented scope

- Present Nabu as the third README route and include the tablet illustration.

### Validation recorded

- Checked the route order and preserved the tablet image and evidence links.

### Limitations and blocked checks

- The observation route links to the public Nabu website.

### Next steps

- Follow Nabu from the README to inspect public project records.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
