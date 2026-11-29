# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `812e4fc4ce9d99c5ff33891e665ccd263b650e34` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `8fcdad2c52c9a8dbe74b52a3da4dcde70bd6231c08cdd938f1147d20405c8e0d`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Freeze one matched comparison on a new authentic packet. Both paths start with the same ranked passages and share one total read budget. Score every exact witness added, retained, or displaced. Use the same native proof and citation checks in both arms, repeat the late-duplicate control, and preserve the first results.

### Implemented scope

- [Search plus Concordance freeze](evaluation/archival-inspection/search-concordance-01/PROTOCOL.md).
- [Routing candidate and replay commands](evaluation/archival-inspection/search-concordance-01/BETTY_NOTE.md).

### Validation recorded

- Verified the held packet archive and its detached key in workspace custody. Pinned the matched budget, one-hop rule, retention and gain threshold before implementation or retrieval.

### Limitations and blocked checks

- Lab only. Same-operator evaluation. Flat reader remains deployed. Argus-01 fresh sealed and NOT_RUN.

### Next steps

- Archive the pinned lab source, verify packet custody digests, execute one first matched comparison and the two supplemental #152 guards, then score independently.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
