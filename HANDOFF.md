# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `1cb56aef937bc1cbbc9adb83b81a1e9d35508175` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `ba6f63fe3db0c029734cd207de35528ff20846eb6175cf6c3d224e1d50e13d01`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Argus is a good example of it alone it’s useful just failed my pin but from it I made eyes and now we are testing its seams in parts of mplpb with built shipped parts

### Implemented scope

- The README explains how Mitchell’s linked public papers and Continuity Without Memory relate to the earlier MPLPB repositories and the present Combined MPLPB modules. It links the original paper, the book manuscript, and the preserved implementations.
- The README describes how Gremlin maps the seams and dependencies that let people use, combine, or omit modules while retaining the link to the public research record. Argus’s missed efficiency target, the merged Gremlin watcher, and the separate Eye trials illustrate the design.

### Validation recorded

- Verified the pinned original paper, both local history links, and the linked Argus and Eye pull requests. All 13 native quickstart checks passed using a fresh install from the published download.

### Limitations and blocked checks

- The quickstart check is software verification. Human onboarding is not measured by this run.

### Next steps

- Review the README wording and the hosted checks for PR #173.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
