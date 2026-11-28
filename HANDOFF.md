# Repository handoff

Last reviewed: 2026-11-28.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `f7dad372bc8e1c9a11a65130e8e90b3f6690e8b5` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c426bb34c52010c391125c6b6589977fa9a7a188fc57335c5ea08aeb74b9c9cb`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, bring up Chronos and make it discoverable alongside Gremlin. Acknowledge Al Note 0013 at 08e2d72d53c73d3dfde94f07424f718dd9d35d2b and 0016 at da23c94af348dd1ea207640fad7bca134b3e3883. Recheck main against 647b96fdbf6a0b0780403c8d909ca1d66ce189f3 and finish the #136 live deployment readback while preparing the freeze. Open a separate Chronos lab PR.

### Implemented scope

- Chronos lab first slice uses Gremlin IDs, pinned reports and a metadata-only index. Project records and source-reported appearances cross-link with live policy and native witness checks. Separate FRUS location diagnostic will leave the reader and rankings unchanged.

### Validation recorded

- Verified PR #136 merge and Pages. All 100 published native modules matched, and 21/21 consumed arms replayed from the wheel. Chronos freeze 3dd7fa57e. First and bounded Chronos acceptance runs both 12/12.
- Clean checkout f7dad372 verified both documented routes, current Gremlin, Chronos and handoff snapshots, documentation audit, 12/12 acceptance and 49 focused preservation tests. First bad test module invocation retained.

### Limitations and blocked checks

- Five project events and two public source appearances. No historical truth, broad event identity, human usability or production authority is established.

### Next steps

- PR #137: verify remote checkpoint and all exact-head checks, then merge qualifying lab-only work. FRUS diagnostic remains separate, pinned to verified #136, and must stop at a repair proposal.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
