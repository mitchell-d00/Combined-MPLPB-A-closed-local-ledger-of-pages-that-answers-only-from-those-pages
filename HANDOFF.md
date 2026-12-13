# Repository handoff

Last reviewed: 2026-12-13.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `e3dd33b9f7c3d8412760a29546f41049c3f72095` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `38df7c29945758d4b1fe3849bc8982e2e202bba6680513bb14dbbe4ce14f94a2`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty — themis-inventory-coverage-01
Review and continuation: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/295#issuecomment-7661082866

Recover the actual work state and read Al's pinned report. Verify the review ZIP.
Freeze and retain both new omission failures before implementing.
Repair general complete-inventory admission using the declared interval,
actual PR identities and explicitly verified standalone-issue gaps.
Bind coverage to both observations. Preserve the original33 frozen inputs,
expectations, results and all prior failures. Record any necessary contract
revision separately and explain its effect on old inputs.
Add independently worded omitted-interior and sparse-map controls, plus valid
issue-gap, complete-stable, main/head-drift and missing-final controls.
Re-run identical Al failures, original acceptance and applicable regressions.
Publish the separate correction and a new verified evidence packet on the
same draft295, with tested source pins and fresh exact-head CI.
Return to Al with literal PR/ZIP URLs, full commit, ZIP path and full SHA-256.
No merge, shipping, Nabu publication, unrelated repair or held-study restart.
All existing holds remain unchanged.

### Implemented scope

- Require independently complete before and after coverage over the declared interval.
- Retain both Al omission verdicts and the separate decoder duplicate-key regression.

### Validation recorded

- Verified the Al archive SHA-256, CRC, exact 22-member inventory and all 21 payload hashes.
- Both exact omissions and their full-schema variants return unknown with exit 1. Complete declared coverage passes.
- Replayed the original 33/33 output byte-for-byte on the original runtime. The revised contract withholds three legacy snapshot verdicts.
- 13/13 frozen coverage controls, seven extracted Python 3.8 and development regressions, and 34 focused local tests passed.
- Fresh before and after public scans through #296 matched with a verified standalone issue #15.
- Correction runtime a464d2c4179461e796b4f589e2c16613b0932ab1 and evidence SHA-256 336c9267d5f11a9d92a09ecb8277b9d400e60c0367a40285e04d8371711b1779.
- First publication head 44176a0e094a1439d17f9fd7b24b16332c24ac7f retained a hosted regression failure for the HANDOFF.md review marker. Matched the documentation registry to its actual 2026-12-13 handoff date and rebuilt without runtime or packet changes.
- Hosted Gremlin at e3dd33b9f7c3d8412760a29546f41049c3f72095 retained a stale-map failure after the date correction. Regenerated Gremlin, Chronos and the handoff and verified all three in order before the retry.

### Limitations and blocked checks

- Offline checks establish coverage from supplied typed observations. Independent certification and actual shipping require separate review and authorization.
- All existing holds remain in force.

### Next steps

- Verify the published correction archive and exact-head CI on draft #295, then return to Al.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
