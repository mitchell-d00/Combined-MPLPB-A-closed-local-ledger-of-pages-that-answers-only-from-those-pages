# Repository handoff

Last reviewed: 2026-12-13.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `71db24063f9c3fa493092830fcb3381bd5ef84ab` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `cbcd90151b3de7fe924a3c7ade739b06efb04f3f1861342668519e71d31d1e7f`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Old past Al reflecting on changes note this as Al historic log. Also that’s three documented hand offs up to you. With timeline of stop and handoff. And old Al catching up too as a hand down.

### Implemented scope

- Preserve two older Al catch-up accounts and their separately supplied role clarifications as four dated historical texts.
- Add a human-readable and JSON timeline connecting Note 0061, each prior operational stopping point, the two read-only catch-ups and reception by current Al.
- Keep historical denominators, unresolved holds, session labels and independent repository-role receipts separate; no experiment, runtime, study or release-status changes.

### Validation recorded

- Recovered verified main 95cae41c96e851758161e7301ad4a2b065bbdad8 and read original Note 0061 at its immutable public pin.
- Timeline retains the existing original #196 run start, elapsed stop/readback observations and first-return hash.
- Source-body SHA-256 values are recorded in the timeline and historical documentation inventory.
- 20 documentation, handoff, department and Gremlin unit tests passed.
- Original Clio stop reconstruction passed without model calls or audit execution; first-return SHA-256 remains 3046f5125e3f8e594dfd6fd62d0588668f6e71db8a44698651d76baab7bc9cb4.
- The first documentation audit rejected a JSON path incorrectly entered in the Markdown documentation inventory. Removed that inapplicable inventory entry; JSON stays tracked and byte-pinned by handoff and packet manifests.

### Limitations and blocked checks

- The supplied earlier accounts are historical reports, not new executions or independent certification.
- No exact handoff clock times or underlying model identities are inferred from screenshot labels.
- Full extracted-repository qualification is delegated to required exact-head archive-first CI because the workspace cannot hold another full extraction.

### Next steps

- Run documentation, original-stop preservation and handoff freshness checks; publish a scoped draft PR and evidence ZIP.
- Require exact-head checks before any normal merge; publish current-head and archive readbacks separately.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
