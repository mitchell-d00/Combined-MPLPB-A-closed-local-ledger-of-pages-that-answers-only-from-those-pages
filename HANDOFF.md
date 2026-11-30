# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `3357dce8330c8db375243369b4795f6e2cfe53f5` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `feca688a3e14750c8ca0a12088f3a72cc936043ae032558d1034545fe3063657`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Mitchell authorizes continuing verified editorial-footnote blockers from #167 at 33b00620568f96fbd1a4a83f47d8e617d390d4fc. Push an initial verified resume checkpoint before edits. Freeze then reproduce the provenance mismatch and fix only packet preparation. Require verified receipt and exact spans on matching inputs and pre-native refusals on wrong revision and changed bytes. Continue straight to a separate frozen transfer when preflight and durable outside-workspace private custody pass. Preserve all first returns, required historical contracts, and earlier held material. Make every checkpoint recoverable, verify GitHub readback, and keep release and production outside the sprint.

### Implemented scope

- [Initial resume and custody checkpoint](evaluation/archival-inspection/editorial-footnote-provenance-01/BETTY_NOTE.md).
- [Prospective protocol](evaluation/archival-inspection/editorial-footnote-provenance-01/PROTOCOL.md).
- [Frozen fixture digests](evaluation/archival-inspection/editorial-footnote-provenance-01/FREEZE.json).
- [First public outcomes](evaluation/archival-inspection/editorial-footnote-provenance-01/RESULTS.md).
- [Artifact hashes](evaluation/archival-inspection/editorial-footnote-provenance-01/evidence/checkpoint.json).
- [Paused checkpoint, frozen pins and full preservation receipt](evaluation/archival-inspection/editorial-footnote-provenance-01/evidence/preservation-and-custody.json).

### Validation recorded

- Verified the base #167 head, checked its original result and asserted the native fresh stage was never reached.
- Committed new synthetic matching, wrong revision and single changed byte inputs and exact spans before execution.
- Reproduced both original fixture refusals before edits. Preparation now derives compatibility from the stock projector, verifies exact projection and raw bytes, and refuses wrong inputs before native execution.
- The matching packet yielded exact note binding and native citations on the unchanged candidate.
- Both pinned arms reproduced all thirteen published scope grades and thirty-nine earlier contracts. Both consumed operator sets passed exact preflight. Local preservation archive independently re-extracted and compared. Nineteen maintenance tests passed.

### Limitations and blocked checks

- Actual GitLab API read returned 401 and the browser reached sign-in. No authenticated private lab or off-workspace readback is established. Fresh packet opening and execution remain NOT_RUN.

### Next steps

- Recover pinned state from Betty Note. Resume after secure GitLab authentication, private visibility and sealed custody SHA-256 readback.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
