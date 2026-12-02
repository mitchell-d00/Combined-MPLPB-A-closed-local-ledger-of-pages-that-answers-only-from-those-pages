# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a13da6d14cfa996d16e8625f649b335af4211f5a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `5d5818e0919fe04c1455f1dea9e987223b55f5394f18180f061550555c208ea1`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

strict deterministic ledgers struggle with: how to recover why a decision was made or reopen a dormant idea when environmental constraints change, without manually knowing exact database anchors in advance … mplpb don’t struggle with that make it explicit in Nabu and Readme explaining pruning

### Implemented scope

- Explain pruning as scoped rejection or withholding with retained sources, failures, decision reasons and revisions.
- Document project/topic navigation without memorized database anchors, with Nabu, Gremlin, Chronos and the pinned Janus proposal.
- Distinguish the original Argus efficiency failure, merged PR watcher, merged Eyes Open comparison records and held native Eyes Open option.

### Validation recorded

- Documentation inventory and retained-history audit passed for 1,503 documents and 72 evaluation families.
- Nabu source build passed with 67 project records; pruning text agrees across HTML, llms.txt and JSON, all local links resolve, and a rebuild is byte-identical.
- The browser JavaScript catalog finds pruning with ordinary topic phrases and retains the distinct Argus release statuses.
- 19 focused documentation, handoff and Gremlin regression tests passed.
- Gremlin refresh and freshness check passed for the 78,040-path snapshot.
- The first Chronos check was unresolved in the shallow checkout. After fetching its 29 declared public revisions, refresh and check passed with current freshness and zero unresolved references.

### Limitations and blocked checks

- Documentation and navigation update; no new reader capability or general historical-accuracy result is claimed.
- Nabu publication has its own source revision and deployment verification.
- Automatic approval review blocked pushing the prepared Nabu source update to its public main branch; that source commit is prepared locally and publication awaits explicit approval. Browser QA was unavailable; no preview or browser interaction was claimed.

### Next steps

- Obtain the required approval for the prepared Nabu public-source push and deployment; preserve its existing public audience.
- Review and merge this documentation PR after its required checks; no reader runtime change is included.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
