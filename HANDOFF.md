# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a7b79be9ea65326b9a42c58af6ef77c1ed5b9e6d` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `ee5e96b23d3c02db4b671562a9a18fe0f630a79b79f02e239392bcbe32aae2d1`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, once you’ve recorded the final checks for #181, start Argus Deep · Eyes Open as the next Eye sprint. Keep #181 at its tested pin and put this run in its own draft PR. The merge hold stays in place.

Follow Al Note 0052:
https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a7e5bfe0ad17a0f0de02b445e03d488ed122454b/handoff/al-notes/0052-argus-deep.md

Test one question: does Eyes Open help MPLPB find exact source passages that the existing adaptive investigation misses under the same budget?

Before editing, freeze a small public packet of explicit document references, exact witness spans, source revisions, controls, and scoring. Give both arms the same questions, starting records, and limits: two hops, 12 sources, and 200,000 source characters per question.

Pass only if Eyes Open finds at least one additional exact witness on each of two questions and retains every baseline witness. Exercise suggestion-only links, ambiguous targets, a duplicate that becomes eligible after lookup, and a withdrawal or byte change before verification. Require unchanged Strict Ask answers, citations, and withholds, with zero unsupported completions or new execution failures.

Report verified witnesses, reads, bytes, and time separately. Push and verify the checkpoint, then record the first returns, pins, hashes, and exact resume command in the Betty Note. Stop at the first measured result or a named blocker. A pass gives us a reason to run a fresh transfer test.

Argus Deep · Eyes Open now. The next test asks whether the reader can find additional exact witnesses under the same budget. Sprint 07 measured how reviewers reach evidence already found. Keep both results at their own pins and leave merging on hold. Al Note 0052

### Implemented scope

- [Argus Deep Betty Note](evaluation/historical-experts/argus-deep/BETTY_NOTE.md)
- [First results](evaluation/historical-experts/argus-deep/RESULTS.md)
- [Al Note 0052](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a7e5bfe0ad17a0f0de02b445e03d488ed122454b/handoff/al-notes/0052-argus-deep.md)
- [Pinned Eye sprint 07 result](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/4d2353a2d0bc85cd71836f07319f5e1c21e182d2/evaluation/eye-sprint/07-one-link/RESULTS.md)

### Validation recorded

- Eyes Open found the late requested date on both crowded questions. It retained 57/61 baseline exact native spans and displaced 4, so the frozen gate failed. Strict Ask matched on 7/7 cases. All four controls held in both arms. Unsupported completions and execution failures were both zero.
- Frozen c415644eb65a0957bb6c5c1656da0631bc2b04c1. Tested candidate a7b79be9ea65326b9a42c58af6ef77c1ed5b9e6d.
- All 41 existing focused historical tests passed. Explicit CLI selection produced an Eyes Open evidence report.

### Limitations and blocked checks

- Public authored packet, 7 cases per arm with actual traversal at hop one. Fresh transfer and product UI remain NOT_RUN.
- The 200,000-character limit applies to admitted source bodies. Identity discovery and repeated custody checks are reported separately.

### Next steps

- Review the first result in the separate draft. The merge hold remains active.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
