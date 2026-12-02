# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `fb1f3a3ac32848ac2795746f208a313d084f9368` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `6f6ffb2df5037b9b81f44d04d25f233574bb818dbb8ff11120c04bc2fac855f3`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Fix the composer for this specific literal-location ambiguity. Return documentary_scope_ambiguous with zero answer claims and zero claim citations. Keep the ambiguity evidence in the diagnostic trace. Preserve the one-owner answer and exact citation, both Eshu recoveries, and existing checked partials for other question types. Rerun the unchanged frozen pair in CLI and Chromium. Extend the existing duplicate-owner regression to check claim and citation counts. Keep the original failed returns and require both lanes and the exact-head checks to pass before reconsidering release.

### Implemented scope

- Keep verified literal-location ownership ambiguity in the documentary trace instead of creating answer claims.

### Validation recorded

- The Eshu-02 composer repair passed the unchanged frozen control in CLI and Chromium. The one-owner exact citation survived, and the two-owner ambiguity carried zero claims and citations with its diagnostic proof retained. Both Eshu recoveries and existing checked partials passed preservation.
- 145 focused tests passed. Original failed returns and frozen inputs still match their digests. See evaluation/archival-inspection/eshu-02/release-control/COMPOSER_REPAIR.md.

### Limitations and blocked checks

- Public synthetic replay. The earlier held transfer was unused in this repair. Release reconsideration requires the full hosted suite at the exact draft head.

### Next steps

- Watch the full hosted #191 checks against main. Return the release disposition to Al and retain the original failed returns.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
