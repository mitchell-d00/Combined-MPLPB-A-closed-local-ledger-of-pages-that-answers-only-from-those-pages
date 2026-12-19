# Repository handoff

Last reviewed: 2026-12-19.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `d17f400486068e8408b7744578b110dde344ed40` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `f566272d18cad71173a58122e3b90d372c36bcb676443902cc46b1b58c0e5cbe`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make Argus a setting in mplpb that takes more time than standard but has better results

### Implemented scope

- Al implemented the user-authorized Argus investigation effort setting directly; no independent reviewer or live model expert is implied.
- Keep Standard as default; expose Argus through Python, CLI, Strict Ask and the page-local JavaScript API, with24 records/3 hops/800000 characters and adaptive scheduling.
- Retain Strict decisions, source verification, exclusions, ambiguity and source-change rejection; present additional documentary observations separately.
- Preserve authored development first errors, separate corrections, actual timing observations and unchanged historical Argus/v3 records.

### Validation recorded

- 81 focused native tests passed, including7 new Argus methods; existing frontend script checks passed.
- Four authored same-ledger comparisons retained all original Standard decisions/evidence except correctly changed code-identity pins; linked-chain dates4→15 at2.219→7.938s, branches4→11 at1.332→3.843s, two other cases tied in coverage. One timing observation per case, not a speed estimate.
- Existing JavaScript facade passed against the actual native bridge; generated standalone runtime passed real Pyodide WebAssembly tests including Argus.
- Fresh Chromium touch emulation passed at820/390px with no page errors or horizontal overflow; physical iPad/Safari use is separate.
- Committed candidate d17f400486068e8408b7744578b110dde344ed40 was archived as a scoped component ZIP, all1061 member paths/bytes verified, extracted cleanly, and its7 new Argus methods passed. Full source ZIP/release gates remain separate.

### Limitations and blocked checks

- Additional inspection is not additional Strict proof or a general accuracy guarantee; the Strict grammar is unchanged. No artificial wait, external web search or provider call.
- Development fixtures are authored and same-operator; not held, independent or population evidence. The original Argus indexing timing failure and frozen v3 suite remain unchanged.
- Whole-repository ZIP/hosted exact-head release gates and postdeployment tests are not established by the local component checks. Candidate remains unmerged until separately reviewed.

### Next steps

- Review draft #303, its immutable scoped archive/readback and actual hosted exact-head gates before merge or deployment.
- Keep v3 research records and the subsequent synthesis-paper plan separate from this implementation; no new model comparison was run here.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
