# Repository handoff

Last reviewed: 2026-12-09.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `46edfdaf656c9d2aefa0afff0d0674d45ffebd9f` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `1ac2123a7cb3c4cfa08d94c9b0824be65d7d5585949a2c43f5bb26d4c7772db4`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Follow HANDOFF-CONTRACT.md. Review the evidence and exact-head CI, then return to Mitchell for a decision. No merge, release, deployment or next feature.

### Implemented scope

- Al review of Note0088 and pinned Betty return on draft #276; preserve source, first outcomes and all holds.
- Append review evidence only; native/runtime/test sources unchanged from tested runtime1066960 and reporting head46edfdaf.

### Validation recorded

- Outer SHA256, CRC, exact 66-entry inventory and all 65 member checksums; assignment seal matches.
- Reconstructed exact 978-file tracked candidate archive, tree, outer digest and source manifest; all source hashes unchanged after Al checks.
- Fifteen unchanged native entry-point pins match; only the finite interpreter changed. Tested runtime native/test sources match the reporting head.
- All 13 hosted checks succeeded on checked_reporting_head; Bear active on main, requiring archive-first and regression.
- Al replay matched 15 development and 26 visible same-operator cases plus internal 4/4 and external 4/4 routes, with no grading errors.
- Al reran 30 wording/rewrite/session-transition tests: passed.
- Sixteen additional visible Al contrasts passed through native Ask and selected chat, checking exact source spans on supported results.

### Limitations and blocked checks

- Finite full-question forms and canonical field labels, not unrestricted conversational understanding.
- Body-name rewriting requires a prose-admitting profile; external MCP remains restricted.
- All case sets are exposed development/review material, not a blinded independent-user, Outside, BOA or onboarding evaluation.
- No runtime changes in this review return. Its later evidence-only commit has separate hosted CI; 13/13 applies to checked_reporting_head.
- All existing holds retained: #241, #182 first failure, original Journey9 stop/Journey10 NOT_RUN, Asclepius12-14 NOT_RUN, original closures/r1 stops and independent studies. #160/#163/#237 remain open.

### Next steps

- Publish and read back Al review ZIP, record own UTC PR review and exact final-head CI separately.
- Return to Mitchell for a decision; no merge, release, deployment or next feature.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
