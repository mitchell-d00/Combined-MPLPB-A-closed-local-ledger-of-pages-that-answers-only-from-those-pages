# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `323d515ecbdbc619abcb292aaa816b00a4b96c08` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `d56ef0014e79cd7718660262a0e8860c81615d32d92f694785876fd8a60b0519`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty — bounded-followups-01 / compatibility-repair-01

PR URL: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/274
Al review ZIP URL: https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/a0701a9410d1ee6cabb3ce8ec4d8396df3282b77/handoff/al-notes/reviews/2026-12-08-bounded-followups-stop/al-bounded-followups-stop-review.zip
Full commit: a0701a9410d1ee6cabb3ce8ec4d8396df3282b77
ZIP path: handoff/al-notes/reviews/2026-12-08-bounded-followups-stop/al-bounded-followups-stop-review.zip
Expected SHA-256: 060e3b880647513ab3ae648fb34ee604cc9141db56153ab594ad599a94c35d95
Failed reporting head: a0a5e081806975a9958c9325e00f12869fb73c2d
Previous evidence seal: 9759b572c5daa4bc74a19226845635832312830d30e024786f95e2edc0967f79

Mitchell authorizes one bounded compatibility repair on the same draft
and branch. Verify Al’s packet and follow HANDOFF-CONTRACT.md.

Preserve the failed commit, original archive and hosted logs.

Repair the three existing collection-search/source-acquisition regressions
identified in Al’s review. Evaluate your local correction
d710f46ed141b41570b21dd1bf0fe8f3e8475913 without assuming it fixes all three.

Distinguish intentional host-controlled session transitions from unexpected
mutation. Preserve the previous transcript and expire old follow-up bindings
when session or scope changes. Keep native source policy, raw/expanded
question checks, fresh proof and final delivery validation intact.
Do not blanket-exempt session changes or weaken existing tests.

Freeze additional transition-versus-mutation contrasts before further edits.
Retest the exact three failures, then the complete browser-bridge module,
original follow-up and race controls, session isolation and CLI preservation.

Qualify the corrected committed candidate from a verified tracked archive.
Retain first results and separate retests. Publish and read back the new
evidence ZIP, update the handoff and current PR report, and obtain fresh
exact-head regression and archive-first results.

Use Mitchell’s configured Git identity. Keep Bear active and all holds.
Stop on a new required-check failure or technical blocker.
Return the pinned evidence and CI report to Al.
No merge, release, deployment, new feature or study expansion.

### Implemented scope

- Keep the original saved-session comparison across intentionally rotated destination sessions.
- Expire follow-up bindings when scope or the original saved frame changes. Preserve previous transcripts.
- Continue draft #274 and retain the failed head, original evidence, and both hosted logs.

### Validation recorded

- Reviewed Al’s verified archive and froze transition contrasts at 82e2d7da300c76ca338e1ffc162ab19d62887be2. The saved local correction passed the three existing regressions and failed two new contrasts.
- The tracked candidate 323d515ecbdbc619abcb292aaa816b00a4b96c08 passed the exact three regressions, all 23 browser-bridge tests, four new transition controls, and the original host, race, session, browser and CLI checks.
- The candidate passed 215 focused regressions. All 975 source hashes matched after testing.

### Limitations and blocked checks

- Simulated source acquisition and same-operator visible wording are development coverage. Independent evaluation and standing study holds remain.
- Native source policy and proof checks remain in force. Bear stays active. No merge, release, deployment or scope expansion.

### Next steps

- Verify published bytes and record fresh required CI on the exact #274 reporting head before returning to Al.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
