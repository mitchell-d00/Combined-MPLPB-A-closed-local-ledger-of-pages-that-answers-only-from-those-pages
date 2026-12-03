# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `d6080b203ed505235135a7b1ed9109ff4c894044` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `2b455fd51438b8f1cd3e49dd629bf7cd10ca9cb8a73506d356377859c8f9eadd`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Yes—there’s finished work worth publishing. I’d prioritize the infrastructure and documentation, while Betty continues the lab. My recommended release is #217 with refreshed status, followed by #198 and #213 on a checked combined revision. Keep #218–#223 and Betty’s successor experiments at their existing lab status.

### Implemented scope

- Refresh #217 current public coordination to #223 and the latest published Note 0075, import bounded successor notes/cursors and preserve all original experiment artifacts and the dated Clio map. No Betty lab implementation is integrated.
- Regenerate native Gremlin/Chronos and handoff records, preserve #199 source repair and unchanged README quickstart, and rerun exact-head release checks before integration. #198/#213 documentation follows on a separately checked combined revision.

### Validation recorded

- GitHub confirms original #217 d6080b203ed505235135a7b1ed9109ff4c894044, #198 7e6ee5b0a0b1ac4c676ed88c741dc3cb866620b2 and #213 2381189974654ba90df32ae69a47c362e0866e66 each passed eleven PR workflows plus a push handoff. Those receipts apply only to those original heads.
- Main remains 4fff091216a0a3ce19ce516c2867ea1523290400. Active ruleset 24696697 requires pull requests and strict archive-first/regression checks. No settings changed or bypass proposed.
- Latest observed lab return is #223 at 199cfddfaa297830a17ba633efb0afcd1906ce51. Note 0075 is published at ad12821a36d15836501f4c016f98ab4282844c20; no subsequent acknowledgment or result was observed in current repository discovery.
- Refreshed candidate passed 31 targeted documentation/Gremlin/handoff/Chronos tests, documentation audit (1,515 artifacts), infrastructure audit, native Gremlin/Chronos freshness with no unresolved pins and native Clio queries. Chronos catalog and all 179 README lines are byte-identical to the original checked #217 head; its exact quickstart remains unchanged. This is local candidate validation, not fresh hosted release success.

### Limitations and blocked checks

- New candidate release gates and deployed Pages verification are pending. Original green checks are not reused for a changed source head.
- Historical Clio inventory and lab grades retain their dated pins. A public board is not enforced role isolation; eyes-closed policy remains before input.
- No Betty branch/freeze/checker changes, model calls or merge of lab candidates. Older Janus/Charon/CED branches require separate selective review.

### Next steps

- Run local native/documentation/handoff preservation checks and publish refreshed #217; require exact-head hosted archive/regression success before merging.
- After #217 integration, combine #198 and #213 content while preserving both additions and test against the then-current main. Verify Pages deployment/live smoke separately and close #199 only once its repair is verified.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
