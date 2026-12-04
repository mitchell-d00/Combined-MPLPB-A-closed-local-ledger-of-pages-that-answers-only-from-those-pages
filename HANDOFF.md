# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `4f5d0a85022b692f237b5a2586726684393a9699` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `937aa7a0b799625895477de5099549038188f51e9cb35aba1c28ce803a51b863`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Continue under Note 0078 and stop on a technical blocker, required-check failure or failed qualification or transfer.

### Implemented scope

- Publish the Turn 12 pre-freeze stop and scoped readiness dossier, preserving the 9R, 10 and 11 first results.

### Validation recorded

- Verified Turn 11's published first-result ZIP.
- Traced current-report callers and reviewed product reporting contracts at their pinned source revisions.

### Limitations and blocked checks

- No distinct consumer qualified for Turn 12. Turns 12–14 remain NOT_RUN.
- Original and r1 history and #241 and release holds remain intact.

### Next steps

- Return the verified blocker dossier to Mitchell and Al.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
