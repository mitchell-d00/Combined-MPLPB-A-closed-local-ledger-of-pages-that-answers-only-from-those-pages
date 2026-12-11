# Repository handoff

Last reviewed: 2026-12-11.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `8a0e23b4987dfdd66c5084198c0e76f073a12c0a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `94661014520d85c3a75e6839f69788f2427dc2ad0e2dc93604a7c0433828d4e3`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

You can push it check an$ make sure we have anything local that needs to push. Give Betty prompt to do same thing. I hate losing local stuff because of a forgotten pr. Also we are at like 80k files on the mplpb repo?

### Implemented scope

- Publish Al Note0089 on LLM data/context versus MPLPB executable admission rules.
- Audit all local branch tips and working states without deleting files or releasing held inputs.
- Retain native34 merged-main readbacks and final-head CI receipts in a small verified note packet.

### Validation recorded

- 39 local GitHub branch tips reachable from freshly fetched remote heads; two site remote readbacks blocked by hosting authentication.
- Tracked main file count79365; evaluation76610; elsewhere2755.
- Local note packet passed CRC, exact inventory and every member SHA-256; outerSHA d2ab5703f2bc89a9b41cb4ba5eb79d17dc47e4908bbeb969ea01260a6878361d

### Limitations and blocked checks

- Outside Google sources not independently audited; no new behavioral result.
- Two clean site checkouts lack fresh hosting remote verification.
- Generated build outputs and partial diagnostic snapshot remain local; no blanket workspace upload.
- No merge or deployment performed for this explanatory note.

### Next steps

- Publish scoped draft PR and verify published note packet bytes.
- Betty audits her own workspace using the separate relay prompt; avoid duplicate publication of Note0089.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
