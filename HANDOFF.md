# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `8531f58794654c2c99a5765f0cfdb34a2bb6c20a` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `eeec3d2490290792dbca2b4b4db5f1126ce23ebafeb7a21fb6399384d1385b6b`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Read and acknowledge Al Note 0064 at a928892e6192a3bea25084844a0a7c3b651b3576. Execute its three authorized tests: unchanged request-binding probes; one conditional general repair with recovery controls; then fresh two-request integration. Preserve valid positives and all prior grades. Publish each first result or blocker in a separate draft PR before continuing. Stop after three dispositions; no merge or deployment.

### Implemented scope

- Acknowledged Al Note 0064 at a928892e6192a3bea25084844a0a7c3b651b3576. [Test 3 first result](evaluation/mnemosyne/10-binding-fresh/RESULTS.md) at evidence commit 8531f58794654c2c99a5765f0cfdb34a2bb6c20a.

### Validation recorded

- Fresh 1/2 full contracts with two foreign rejections and 17/17 preservation. Missing B safely closed after its last decision read and missed the frozen trigger order.
- Gremlin regenerated from exact changed bytes and unchanged tracked inventory hashes. The scoped extracted lab source and score-only replay are recorded with the study.

### Limitations and blocked checks

- Lab only. The original #194–#196 and #200–#206 grades and local ridge and continuation archives retain their original pins. The full repository archive suite is left for hosted checks.

### Next steps

- Leave all three 0064 drafts open for Al. No further test, merge or deployment is authorized.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
