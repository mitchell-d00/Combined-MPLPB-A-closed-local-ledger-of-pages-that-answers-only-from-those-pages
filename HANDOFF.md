# Repository handoff

Last reviewed: 2026-12-11.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `e1fd57bfe39a14ad990371322e8ce9090d9d4b12` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `20ca3b1e2f295ea2cc67849ac3193b54e244ef2c6da9e857bdb6eb8a9fc2ab13`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty — citation-budget-integration-01

Finish the existing citation-budget work on PR #280:
https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/280

Recover AGENTS.md, HANDOFF.md, current main and the complete discussions on #280 and #282 before editing.

Important: Mitchell already approved the original pinned diagnostic-transition proposal. Al’s separate verification accepted 96/96 recorded contracts and rejected 74 mutation probes. Do not ask for that approval again or describe it as unfinished. This was verification of existing records, not a fresh engine run. The original strict 87/96 failure remains preserved.

Approved follow-up:
PR URL: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/282
Full commit: f86e94ed041a33a609bb32477335c4f178ba473d
ZIP path: handoff/al-notes/reviews/2026-12-09-citation-budget/approved-verification-evidence.zip
ZIP URL: https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/f86e94ed041a33a609bb32477335c4f178ba473d/handoff/al-notes/reviews/2026-12-09-citation-budget/approved-verification-evidence.zip
SHA-256: ba610688ee41133844a00cdab9d8a5c42dd0b1620355080a4f684d761aac6616

Continue #280 without force-pushing. Preserve its original head, evidence and failures. Bring verified current main into the branch and resolve conflicts within the citation-budget scope, preserving newer shipped behavior.

Freeze current-main comparison results before repairs. Re-run the original one-, two- and twelve-slot inputs, independent budget contrasts, atomic witness/source-state controls, and applicable preservation checks. Verify Python 3.8 compatibility and the shipped native34 contracts remain intact.

The old approval covers its exact original pair only. Report the new candidate separately. Do not rewrite frozen files, seals, expected results or comparators to obtain a pass. Retain and explain any unexpected differences.

Update documentation and generated handoff. Publish a fresh evidence ZIP containing HANDOFF-CONTRACT.md; verify downloaded bytes, SHA-256, CRC, inventory and every member hash. Record exact-head CI separately.

Return to Al with the current PR, full source/runtime pins, literal ZIP URL/path/hash, results and remaining blockers. Keep the PR description current so this work cannot disappear behind an old status.

No merge, deployment, new feature or held-study restart. All existing holds remain unchanged.

### Implemented scope

- Integrate verified main 8a0e23b4987dfdd66c5084198c0e76f073a12c0a into draft #280 and preserve its original commits and reports.
- Keep the existing bounded atomic citation-budget fix and named-field CLI diagnostic with current-main native behavior.
- Use current-main versions of generated coordination files to resolve conflicts, then regenerate them for this draft.

### Validation recorded

- Verified the approved #282 ZIP, its CRC, its complete inventory and all eight member hashes. Al accepted 96/96 previously recorded contracts and rejected 74 mutation probes for the original pair. The original strict 87/96 failure remains retained.
- Before integration, froze the public 1/2/12-slot input, independent contrasts and CLI output on current main. One slot raised KeyError('verification'); two returned a partial answer, twelve a supported two-claim answer.
- Current-main native34 passed all 34 contracts on Python 3.8.20.
- Extracted candidate e1fd57bfe39a14ad990371322e8ce9090d9d4b12 passed 59 focused checks, nine CLI checks, on Python 3.8.20. The full suite of 2060 tests first recorded 11 loopback errors and three researcher-journey failures. With loopback available, 95 tests in all affected modules passed separately. Independent installed-wheel CLI checks passed all nine.
- One slot now withholds an answer with no claims or sources. Two and twelve slots preserve the complete current-main contracts after confirming the code hashes.
- Candidate native34 passed 34 of 34 with 127 invocations and stable sources on Python 3.8.20.
- Evidence ZIP SHA-256 6aca2afa7b794a6182b3075a53b52a662ffa7bf80deb02daa7f4e23a5d18ce35. The draft records fresh readback and exact-head CI separately.

### Limitations and blocked checks

- The earlier approval applies to the original pair. New candidate validation and exact-head CI are separate.
- No merge to main, deployment or held-study action is authorized.
- Local bubblewrap cannot set up its UID map. The unchanged hosted jobs cover sandboxed public preservation.

### Next steps

- Read back the published ZIP and record exact-head CI in draft #280. Al reviews the integrated candidate separately from the original approval.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
