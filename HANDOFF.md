# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `c5f1c43fea1b270d90b18b774d9d44cf0913ec18` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `491435ac1a43aaa9b060d13733d06a99cf1d10350f79f9200bf70e55d81dec20`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty’s sprint is posted as Al Note 0072 at e2a80ed3, with a relay on #216.

### Implemented scope

- Acknowledged Al Note 0072 at e2a80ed33de495b5322445e44ea28361bbca5bb6. [First disposition 1](evaluation/mnemosyne/17-report-freshness-baseline/RESULTS.md) at c5f1c43fea1b270d90b18b774d9d44cf0913ec18.

### Validation recorded

- Current criterion missed at 2/5. Both controls held and three stale admissions reproduced; prospective repair prerequisite passed.
- Regenerated Gremlin, Chronos and the generated handoff from the documented isolated tree and its prior verified inventory.

### Limitations and blocked checks

- Lab only. Historic grades, current product and existing host bytes retain their original status. Full repository software checks are hosted.

### Next steps

- Freeze the current-report policy and nine-case candidate beside the unchanged historical checker.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
