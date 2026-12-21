# Repository handoff

Last reviewed: 2026-12-21.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `78d8edb1b532a07877f10d9e5d51c9b0c0b30f2e` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `d0a99b9162e37276ad645f0180abcde69b4995b3115cbb7b92e02a9428ebaee2`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Very good make sure documentation Readme etc is caught up make sure nabu is caught up

### Implemented scope

- Updated current Combined README, docs index/status/result/research/recovery guides to the completed merged native round and Cast cleanup/role-lineage receipt. Current opt-in readiness guide now identifies merged PR307. Historical reports, protocols, grades and qualified capsule bytes are unchanged.
- Recounted every tracked path/top-level directory and the four declared overlapping audience scopes at3fd43f03133ceb9a384c39c4e5a93a6bace3d31c:79,962 files and3,714,228,448 Git blob bytes;108 core Python files. Preserved the earlier December11 snapshot separately. These are fixed repository counts, separate from869 private local census paths and3,901,771,776 bytes of observed cleanup free-space gain.
- Coordinated Cast and B-Tests README/research links with a new Nabu current-evidence page, interactive original-cutoff timeline and read-only discovery JSON. Nabu catalog base snapshot and package map keep their own dates. No new study, model/device qualification or runtime rule change.
- Direct Al documentation maintenance under Mitchell’s instruction; no delegated/independent Cast evaluation. Private raw chats, supplied Betty ZIP, screenshots and full workspace inventory remain local.

### Validation recorded

- Nabu source build completed81 project pages and77 archived checkpoints;42 existing tests passed, including local-link resolution, read-only discovery, frozen-grade preservation and machine/client consistency. These source tests are not a deployed observation.
- Cast tools/check_cast_loop.py passed index/scope checks (one cycle,one study), with no inferred participant execution. All three repository diffs passed whitespace checks.
- Current-status freshness passed with128 watched files. Changed current guides explicitly reviewed2026-12-21; metadata retains historic classifications and dates.
- Full local documentation audit stopped at unchanged omitted sparse baseline docs/clio/audits/themis-inventory-coverage-01/REPORT.md. Full-checkout hosted checks are required before merge; no local complete-audit pass is claimed.
- First hosted source78d8edb1b532a07877f10d9e5d51c9b0c0b30f2e hit the existing README fewer-than180-lines rule (182 lines). Retained the original pushed packet and CI outputs, tightened only paragraph wrapping/extra blank space to178 lines, and submitted a separate correction. No checker threshold or historical grade changed.
- Local quickstart length check now178 lines. Full local infrastructure check is still limited by omitted unchanged asset parts; seven small supporting files were restored from exact HEAD without edits. Hosted full-checkout infrastructure and regression jobs remain the qualification route.

### Limitations and blocked checks

- Sparse working copy omits unchanged source/history. Generated Gremlin/handoff inventory reuses the previous manifest identity only for unchanged omitted tracked paths; modified/new files are fingerprinted from actual bytes. This is not a claim of fresh inspection of all baseline content.
- Nabu publication is a separate existing-Site deployment, verified only after deployment succeeds and live routes are fetched. The source helper is unavailable; normal credential-protected Git plus native Sites save/deploy is used without changing Site identity or audience.
- The seven matched-comparison questions remain scoped/open. Live continuing-chat observations used both context and files; causal contributions are not separated. Fixed archives and earlier native/AI results are not regraded.

### Next steps

- Verify the public scoped documentation packet at its exact pushed commit, let exact-head full-checkout checks finish, then merge the three documentation PRs under Mitchell’s existing authorization.
- Pin Nabu’s repository-count guide to this published documentation commit, finish the existing public Site deployment, fetch live evidence/timeline/count/API routes and retain the publication receipt. Continue only future work Mitchell directs.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
