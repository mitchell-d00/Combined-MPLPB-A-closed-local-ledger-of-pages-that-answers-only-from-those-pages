# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `3b68379c08eee6d94d73df2ac25b67937ef18e39` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `1f76576b39a7e9106fc1d522f7d650ff90738c076950562514049c6f6371e462`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Verify and follow the packet. Start from its pinned predecessor after required CI passes. Complete the ten tasks serially without intermediate M relay. Preserve first outcomes and separate retests; require regression, exact-head CI and verified handoff before advancing. Stop on an unresolved blocker. Preserve all holds and independent-evaluation limits. No merge, deployment or further batch. Return one consolidated report to Al/M.

### Implemented scope

- Note 0082 task 10. Cross-cast documentary BOA fixture and permission boundaries. No new cast member.

### Validation recorded

- First nine required gates passed. BOA verified four exact public archives and three documentary stopping conditions. Ten selected checks passed.

### Limitations and blocked checks

- Independent BOA/Outside NOT_RUN. This is the final assigned task. Existing holds remain.

### Next steps

- Verify published BOA checkpoint and exact-head checks, then seal the one consolidated return for Al.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
