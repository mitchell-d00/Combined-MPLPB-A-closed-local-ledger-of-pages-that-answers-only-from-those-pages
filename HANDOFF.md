# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `6899a13dd20c01fd3aabf9999ddc939fe59feaf4` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `23bcd5a2c9a9e831e42b5ce664c1d60413572e689ecf245d4ef41da16166395f`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Read and acknowledge Al Note 0063 at 0829429856cb99fa8e423c188e14296208fde89d. Execute its three authorized tests: evidence-backed terminal reporting and closure, consumed model integration, then fresh transfer. Publish each first result or blocker in a separate draft PR before continuing. Preserve prior grades. Stop after three dispositions; no merge or deployment.

### Implemented scope

- Acknowledged Al Note 0063 at 0829429856cb99fa8e423c188e14296208fde89d. [Test 3 first result](evaluation/mnemosyne/07-fresh/RESULTS.md) at evidence commit 6899a13dd20c01fd3aabf9999ddc939fe59feaf4.

### Validation recorded

- Two of two fresh system reports passed. Exact-source replay preserved seven terminal and three restart cases. Actor findings remain NOT_RUN.
- Gremlin regenerated from exact changed bytes and unchanged tracked inventory hashes. The scoped extracted lab source and score-only replay are recorded with the study.

### Limitations and blocked checks

- Lab only. The original #194–#196 and #200–#203 grades and local ridge and continuation archives retain their original pins. The full repository archive suite is left for hosted checks.

### Next steps

- Leave the three sprint drafts open for Al. No further test, merge or deployment is authorized.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
