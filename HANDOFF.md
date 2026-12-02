# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `d885845ecc3f1ea78c23a85a25dc82fb521127ec` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `64c4bb80044e37b543077418ba449d3518ba1791c86fcd44f68f75ff918e458b`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Yes push it but make notes for Al and Betty yiu are M doing infrastructure

### Implemented scope

- Explain pruning as scoped rejection or withholding with retained sources, failures, decision reasons and revisions.
- Document project/topic navigation without memorized database anchors, with Nabu, Gremlin, Chronos and the pinned Janus proposal.
- Distinguish the original Argus efficiency failure, merged PR watcher, merged Eyes Open comparison records and held native Eyes Open option.
- Record the [M infrastructure note for Al and Betty](handoff/M_INFRASTRUCTURE_PRUNING.md), with the work lane, publication receipt and separate follow-up guidance.
- Publish the matching Nabu pruning guide while preserving its public audience and all experimental release boundaries.

### Validation recorded

- Nabu source build passed with 67 project records; pruning text agrees across HTML, llms.txt and JSON, all local links resolve, and a rebuild is byte-identical.
- The browser JavaScript catalog finds pruning with ordinary topic phrases and retains the distinct Argus release statuses.
- 19 focused documentation, handoff and Gremlin regression tests passed.
- Gremlin refresh and freshness check passed for the 78,040-path snapshot.
- The first Chronos check was unresolved in the shallow checkout. After fetching its 29 declared public revisions, refresh and check passed with current freshness and zero unresolved references.
- Nabu source 6ccb604db1e0233618f32f4e4340f27f29e8ebe9 pushed successfully after explicit maintainer authorization; Sites saved version 6 and returned deployment succeeded at the existing public URL.
- After adding the M infrastructure note, the documentation audit passed for 1,504 documents and all 19 focused documentation/handoff/Gremlin tests passed.

### Limitations and blocked checks

- Documentation and navigation update; no new reader capability or general historical-accuracy result is claimed.
- Nabu native deployment succeeded. Independent command-line HTTPS content readback returned HTTP 403 / edge error 1010. Browser QA was unavailable and is not claimed.
- The earlier documentation checkpoint checks do not certify this new note commit; await current-head checks.

### Next steps

- Review the current PR #193 head and its archive-first and regression checks before merge.
- Al and Betty recover the M infrastructure note, then continue their own authorized experimental tracks without changing held results or release authority.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
