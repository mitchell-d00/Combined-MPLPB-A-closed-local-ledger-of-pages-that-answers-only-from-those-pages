# Repository handoff

Last reviewed: 2026-12-09.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `1066960feaba9f79f3dd3e29af022e3fb08ea05c` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `f46611d39138c9584d5f3ff1094fa308b3ca89b18e93c76443950a7e22f0768c`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Me Run Betty — wording-coverage-01 / Note 0088

PR URL: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/276
ZIP URL: https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/7bc24bdc14aadb1ab964f9b381f1dd5834f53326/handoff/al-notes/packets/0088/wording-coverage-01-assignment.zip
Full commit: 7bc24bdc14aadb1ab964f9b381f1dd5834f53326
ZIP path: handoff/al-notes/packets/0088/wording-coverage-01-assignment.zip
Expected SHA-256: 7b3c00c3717ec9499f77bcea63c1761f60c1f330618fc97177f58cbc569fe3f1
Product base: 9047b1faddfa7ba7eebebaf211505319faf51afb

Verify the archive, CRC, inventory, member hashes and all 16 source pins.
Read NOTE-0088.md and HANDOFF-CONTRACT.md; acknowledge the exact note pin.
Continue draft #276 on al/0088-wording-coverage. No duplicate PR.

Improve ordinary complete-question wording for existing opening/closing
hours, declared roles such as architect, and adult/child ticket prices.

Preserve subjects, roles, categories, negation, dates and conditions.
Never substitute adult for child or director/owner for architect/designer.
Ambiguous interpretations must clarify/refuse. Only fresh native proof
supplies values, conflicts and citations.

Freeze the forms/field-label policy, unchanged baseline and a separate
visible same-operator fresh batch before runtime edits. Retain first
outcomes and separate corrections; grade complete structured contracts.

Begin inspection and freezing now. Before editing runtime, verify #275
is green and merged. Al/M handles that merge. Stop if main’s native
source bytes diverge from the supplied pins.

Preserve native/MCP profiles, raw/resolved policy, CLI/JSON/exit codes,
Sunday behavior, session safeguards and existing acquisition tests.
Exercise actual Ask/chat/MCP, both profiles and affected browser/API paths.

No yes/no reasoning, comparisons, models, arbitrary prose, new memory,
extra weekdays, multi-page follow-up repair or packaging work.

Use Mitchell’s configured Git identity. Keep Bear active and all holds.
Qualify a tracked extracted candidate, publish and verify the evidence
ZIP, refresh docs/status/handoff and return exact-head CI to Al.
Stop on required-check failure or technical blocker.
No merge, release, deployment or next feature.

### Implemented scope

- Add finite complete-question forms for opening/closing hours, declared architect/designer roles and explicit adult/child ticket prices.
- Retain original-first native proof, both source policy checks and existing session, profile and CLI behavior.
- Continue existing draft #276 after verified #275 merge and unchanged native pins.

### Validation recorded

- Froze policy and visible cases at 2fbebaadce75c4baa339de5af55c24f1fadf14ff and ran the unchanged baseline before runtime edits.
- Tested committed archive 1066960feaba9f79f3dd3e29af022e3fb08ea05c; all 978 tracked member hashes matched before and after.
- Passed 15 development cases, 26 visible cases, both native/MCP profile groups, 246 focused tests, real Chromium, bridge, and 15 CLI retest comparisons. First parser and CLI grader outcomes are separately retained.

### Limitations and blocked checks

- Visible wording cases are implementing-operator replay. Independent assessments and all existing holds remain.
- No merge, release, deployment, packaging or follow-on feature.

### Next steps

- Verify the public evidence on the existing draft and record both required exact-head CI results for Al.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
