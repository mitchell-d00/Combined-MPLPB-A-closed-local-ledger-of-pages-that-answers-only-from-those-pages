# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `824d28ce71aafeb69abed1d615cb6081c7aaf365` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `70d3ba4479c8b6417a45ac747d7adf2692dfcde27dcff22b6927d740e44db929`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Mitchell asks Betty to tighten the main README using the overview from the verified PR #156 handoff comment 7262458647. Open a small documentation PR from current main and keep editorial-footnote work on its own branch. Fold this into the opening and “What can I do today?” section so the README introduces the suite once. Keep the existing routes, quickstarts, citation example and stable anchors easy to find. Check the links, documentation inventory and handoff, and report the PR and checked head in the Betty Note.

### Implemented scope

- [README overview and creator credit](README.md).
- [README review record](docs/documentation.json).

### Validation recorded

- Checked all local README destinations against tracked paths and preserved the named section links and all existing anchors. Compared the browser walkthrough, command-line quickstart and exact citation example byte-for-byte with main. Updated only the README guide review entry.

### Limitations and blocked checks

- Documentation only. No reader, tests, experiment history or deployment behavior changed. Independent historical assessment and human onboarding are NOT_RUN. The editorial-footnote diagnostic has a separate branch.

### Next steps

- Review this exact documentation head and its applicable checks. Resume editorial-footnote work from its separate Betty Note only when the native numbered annotation mapping has a new freeze.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
