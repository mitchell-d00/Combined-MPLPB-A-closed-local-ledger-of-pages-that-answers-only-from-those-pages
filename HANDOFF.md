# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `be0ba0693c2e3d385743d2cc9120532aaa6bc01b` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `b045d9462831f1ea100eada64ae182b8122c65a13bba76c5a7c3e70e2934aa32`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Na no5 in a not under the image a Al note image in Readme can go to Al note too

### Implemented scope

- Record that Mitchell D. McPhetridge tested Nabu and include the same tablet illustration in Al Note 0047.

### Validation recorded

- Checked the wording against Mitchell’s report and used the exact README tablet image revision.

### Limitations and blocked checks

- The testing credit records Mitchell’s reported observation.

### Next steps

- Find the testing credit and image in [Al Note 0047](handoff/al-notes/0047-nabu-observation-route.md).

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
