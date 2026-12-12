# Repository handoff

Last reviewed: 2026-12-12.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `0f52e1f3bbee92939a349334da08d27fef8375ca` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `62c532d20df940d0c6fc524b80495fa139f3b7571c6d429dada65cf49fa92476`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Falure is kept patched and recorded but not lived in update what it can do now in documents readme etc sat dec 12 2026

### Implemented scope

- Update README, user/current-status/conversation/field guides, public description and human/machine discovery to lead with current supported capabilities.
- Retain first failures at their original pins and link their separate fixes, retests and current shipping receipts.
- Publish the December 12 known-packet replay, focused tests and diagnostic strengths/remaining misses with a reproducible evidence ZIP.

### Validation recorded

- Public main 0f52e1f3bbee92939a349334da08d27fef8375ca and executing checkout 2ce097fdd8e9e631a9dfea1c06221418e720772e had identical clean source tree 3e15d57f9d5b3d094b2b8c0eaeb72eb21b37a287.
- 150/150 canonical, 750/750 known paraphrases, 200/200 withholding controls; 900/900 expected field/value matches, zero incorrect supported values or errors.
- 68 focused test methods passed. New visible diagnostic: 13/13 supported-style queries answered, seven adjacent wording misses retained, three unproved-qualification controls withheld; Sunday chat answered and external-profile control withheld.
- Evidence ZIP CRC, exact inventory and all 16 payload hashes passed; bundled replay runner reproduced the observed results in a new output directory.

### Limitations and blocked checks

- Known synthetic replay and visible diagnostics are not independent user studies or a general-language accuracy percentage.
- Seven current wording misses remain open. No runtime, held study, historical score or permission policy changed.
- Documentation publication, exact-head CI and any merge/deployment have separate receipts.

### Next steps

- Publish one scoped documentation draft PR with the evidence archive, verify published hashes and report exact-head CI separately.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
