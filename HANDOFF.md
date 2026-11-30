# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `2c76bc141c5557d28bd0b9abf332495dfd870e17` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `996bad46b4c8351c93a39319603072b84f9568b179cbecba387692647c065d47`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

The image not test lol just not
Te I tested Nabu

### Implemented scope

- Use Nabu as the third README route. Include its tablet illustration and note that Mitchell D. McPhetridge tested Nabu.

### Validation recorded

- Copied the public Nabu tablet image byte for byte and checked the README route order and image path.

### Limitations and blocked checks

- The README attributes testing to Mitchell.

### Next steps

- Follow the README observation route to browse Nabu.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
