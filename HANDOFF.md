# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a7e5bfe0ad17a0f0de02b445e03d488ed122454b` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c98156083f138276913ad7b41555baad3a86346fdcc91e073049a4f57fb7ccac`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Add the quote to a note a M sub note give Betty her next spin

### Implemented scope

- The M subnote in [Al goals](handoff/al-notes/README.md#m-subnote--where-do-we-want-to-get-to) records Mitchell’s Alice passage. [Al Note 0053](handoff/al-notes/0053-argus-deep-source-cap.md) reviews the first Argus Deep result and scopes the next Betty spin.

### Validation recorded

- Read the exact #182 results and counted witness-bearing source identities in the archived baseline audit and added-span score. Both crowded cases require 13 sources to retain their 25 baseline spans and the added requested date.

### Limitations and blocked checks

- The 12-source gate remains missed. The proposed 13-source comparison and fresh transfer are NOT_RUN.

### Next steps

- Betty freezes and replays the paired 13-source comparison in Note 0053 on a separate draft. Merging is on hold.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
