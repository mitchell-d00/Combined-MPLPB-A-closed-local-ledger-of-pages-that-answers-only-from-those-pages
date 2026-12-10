# Repository handoff

Last reviewed: 2026-12-10.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `01a66b7b5bd6a7d2e6fa6ef74627f71610800023` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `e6fb63de3ffae188c5202160c87d2903922bc16ac2bfa35ce47c332c2c9e264d`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

The34 in B-Tests I want to pass all34; Combined MPLPB/Nabu/B-Tests answer in code to each. Clarified target:34 native-code acceptance contracts, with original research requirements and unrun studies reported separately.

### Implemented scope

- Freeze neutral34-family native matrix before runtime repair; preserve original catalogue and supplied baseline archive.
- Repair streaming hashing, coarse-timestamp artifact stability and declared Python3.8 compatibility without case-specific runtime rules.
- Add bounded numerical/reference cost and local-byte edition audit; execute real reader/work/graph controls.
- Publish native code, frozen results and repeatable driver in scoped draft PRs in Combined and B-Tests.
- Repair additional minimum-Python library calls in native comparison, strict pairing, application and source/evaluation helpers; identical questions and denial rules.

### Validation recorded

- First native matrix29/34; first repaired3.8matrix33/34 retained.
- Development3.10/3.12 matrices34/34 (127 invocations with overlap); final committed replay separate.
- Installed-wheel corrected smokes pass on3.8,3.10,3.12; harness input mistakes preserved.
- 11 audit/runner controls pass; repaired graph17/17 on3.8.
- Clean01a66b7b5 source:34/34 on3.8/3.10/3.12; full2056 tests pass on3.12(2skip) and3.10(3skip).
- First full3.8 on01a66b7b5:2049 tests,1failure,103errors,3skips retained; general compatibility changes yield82 focused passes.
- Seven strict-pairing/runner controls pass; changed-source output cannot qualify.
- First extracted runtime bundle missed a fixture; corrected bundle passes127 tests and first bundle is retained losslessly.
- Initial hosted3.8 provisioning failed on Ubuntu26.04; native matrix runners now pinned22.04 with full3.8 regression added.

### Limitations and blocked checks

- Original research protocols not executed; no independent/model/human/device trials.
- T33 native inspection graph does not implement canonical typed-edge synchronization across three independent views.
- Two artifact reads are bounded observations, not a lock or permanent truth guarantee.
- Final compatibility source qualification, full3.8 regression and exact-head CI are separate pending gates.

### Next steps

- Freeze candidate source, replay from extracted tracked runtime ZIP and run final native34 matrix.
- Review final full regressions, exact-head CI and evidence integrity.
- Return scoped draft links and verified evidence; no merge/release/deploy or held-study restart.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
