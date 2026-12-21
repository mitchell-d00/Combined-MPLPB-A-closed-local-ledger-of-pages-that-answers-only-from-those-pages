# Repository handoff

Last reviewed: 2026-12-21.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `8dcbc33d23f92b17bece050fa98acfefaf0dcc7d` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `b8604bd3b2539f5b5b05b23294d66816c507f0e1c549adb3b78b6d61893e625f`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Do from Oct 28th 2026 till today

### Implemented scope

- Direct authorized Al consolidation, after Mitchell agreed to map existing evidence and unanswered questions before another study. Timeline window is 28 October–21 December 2026; retrospective cutoff 16:30:59 UTC.
- Canonical public package/map in BOA at 0d8c7f7efdfaf7ce05b46b9bbb75e7e7fde77116; this repository adds a pinned research entry and corrects current NOT_RUN wording for already-returned handoff stages. Old frozen reports, inputs, scores and native source unchanged.
- Retain prior source-changing turns and error findings. MPLPB carries continuity; Cast assigns turn responsibilities. Latest task-only controls already used MPLPB-produced records.

### Validation recorded

- Canonical source hashes (22), captured public query union/counts/reconciliation, embedded timeline data, JavaScript syntax, local links and ZIP CRC/member manifest verified. Offline verifier passed; no scientific rerun.
- Eight authored native families reopened in fresh Python processes with all audit histories unchanged and no recovery dispatch. Historical completion is retained, not rewritten.
- Seventeen focused checks passed; broader65 passed after retaining one restricted socket error and permitting localhost. First candidate interrupted-file/adapter-registry interpretation issues remain recorded.
- Scoped archive source-vs-extraction command mistake and first extracted65 dependency failure are retained. The corrected explicitly17-test archive passed17 checks from its actual extraction root, with CRC/member hashes verified. Full65-check source regression remains separately reported.
- First documentation audit ran before staging and stopped on the new untracked entry; after staging/classification it advanced to the previously missing sparse-checkout historical Themis REPORT.md. Neither attempt is claimed as full audit success.
- The first staged whitespace check identified four trailing spaces in new pointer prose; removed before publication and final handoff regeneration.

### Limitations and blocked checks

- No new participant, native or timing experiment for this consolidation. Prior real use and returned recovery are not reset to NOT_RUN.
- Every latest study arm shares MPLPB records; this does not isolate record-layer contribution or a full evolving-turn comparison. All finals content-supported with first blockers and budget breaches retained.
- Timeline counts PR lifecycle metadata across owned public repos, not features, active hours, sole-line authorship, deployments or causal productivity advantage. Today is partial. Search-index discrepancy retained and directly reconciled.
- Current source adapter remains opt-in. Previous native checks keep original pins, first errors and scopes; this documentation update is not new runtime acceptance.
- Full local documentation audit remains sparse-checkout blocked on unchanged historical Themis content; hosted full-checkout qualification is separate. No merge/deployment.

### Next steps

- Review the canonical claim map https://github.com/mitchell-d00/Al-Betty-and-the-Outside/blob/0d8c7f7efdfaf7ce05b46b9bbb75e7e7fde77116/docs/research/evidence-consolidation/README.md; choose one unresolved claim before commissioning another test. Existing Package architecture and v4 ledger remain canonical.
- Next recipient: Mitchell and Al. PR https://github.com/mitchell-d00/Al-Betty-and-the-Outside/pull/11 ; full source 0d8c7f7efdfaf7ce05b46b9bbb75e7e7fde77116 ; ZIP path deliveries/MPLPB_Nabu_Evidence_and_Timeline_2026-10-28_to_2026-12-21.zip ; URL https://github.com/mitchell-d00/Al-Betty-and-the-Outside/raw/0d8c7f7efdfaf7ce05b46b9bbb75e7e7fde77116/deliveries/MPLPB_Nabu_Evidence_and_Timeline_2026-10-28_to_2026-12-21.zip ; SHA-256 f2b0a1de603b61d24bc82076e14f8cf4c1e57e153fefc927d1f1865b12c28108 . Read the report and retained evidence; do not open held material or launch a study from a suggestion.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
