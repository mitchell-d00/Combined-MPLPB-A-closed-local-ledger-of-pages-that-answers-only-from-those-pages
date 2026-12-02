# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `c8733e621f7fd4c96557af61b134f8002e874123` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c5fb46c8270c7a041c53bb134f0d0bec5ae996a87629d348ed937cde1bdab3df`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Fix the composer for this specific literal-location ambiguity. Return documentary_scope_ambiguous with zero answer claims and zero claim citations. Keep the ambiguity evidence in the diagnostic trace. Preserve the one-owner answer and exact citation, both Eshu recoveries, and existing checked partials for other question types. Rerun the unchanged frozen pair in CLI and Chromium. Extend the existing duplicate-owner regression to check claim and citation counts. Keep the original failed returns and require both lanes and the exact-head checks to pass before reconsidering release.

### Implemented scope

- Keep verified literal-location ownership ambiguity in the documentary trace instead of creating answer claims.

### Validation recorded

- Extended the existing duplicate-owner regression. It exposed two surviving claims on the pre-repair checkout. The original CLI and Chromium control returns remain pinned.

### Limitations and blocked checks

- The source candidate is pinned before replay. Exact-head Actions and release review are pending.

### Next steps

- Replay the unchanged frozen pair and Eshu recoveries from the candidate. Run the existing checked-partial preservation tests and full exact-head checks.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
