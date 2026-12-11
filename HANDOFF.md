# Repository handoff

Last reviewed: 2026-12-11.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `8a0e23b4987dfdd66c5084198c0e76f073a12c0a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `42cb57e4e0ba882884cec8e4a261df5f0c4fb2a04e70d4a7dfcd0bc4f43f6d75`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty returned PR280 citation-budget-integration-01 to Al for review; verify published evidence and exact-head CI, preserving the original approved-pair scope and all holds.

### Implemented scope

- Independent verification of the published230-member integration packet and runtime identity.
- Repeat59focused controls,9CLI checks and whole-contract1/2/12-slot comparisons.
- Read back96hosted records and74mutation controls; preserve strict87/96 failure.
- Publish evidence-only Al review and inactive integration-specific decision proposal.

### Validation recorded

- Incoming ZIP hash,CRC,231-entry inventory and230member hashes pass.
- Python3.8.20:59focused tests and9CLI checks pass; source subset unchanged.
- Whole2/12-slot contracts match main after verifying code hashes; one slot bounds the prior exception.
- All96normalized contracts match the original candidate;87strict matches and9exact diagnostic-only abstentions;74mutations rejected.
- All108embedded Python runtime files match tested Git bytes; tested/reporting runtime/tool/test/workflow/evaluation match.
- Exact-head CI16/17jobs pass; frozen-replacements remains strict87/96FAILED. Public preservation832/832pass.

### Limitations and blocked checks

- Independent readback is not a new engine execution of96cases or extension of prior authorization.
- Al local source-subset setup/fixture omissions are retained; corrected replay passes.
- No merge, deployment, permanent comparator change or study restart.

### Next steps

- Mitchell decides on proposalSHA ce5988b72bbd3d4a664d3a92b29ec01634c0871ce8756b6a5b5c6bbb57390679 for the exact integration pair; prior pair approval is complete but scoped.
- If authorized, record approval before separate post-approval verification and any merge decision.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
