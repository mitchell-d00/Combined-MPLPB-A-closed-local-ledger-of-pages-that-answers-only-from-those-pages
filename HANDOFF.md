# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `6be15c98ed61afeb643d738e7098770a9c56615c` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c699f3b1c9eaaf6663f46fdb2384d0d95d0fb1b64200f0b8d5db7270398a30a0`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Al note 65

### Implemented scope

- Acknowledged Al Note 0065 at d5d528b951df0f4afc9647d4a103f630c492d9ef. [Test 1 first result](evaluation/mnemosyne/11-evidence-state/RESULTS.md) at evidence commit 6be15c98ed61afeb643d738e7098770a9c56615c.

### Validation recorded

- Unchanged host passed all twelve ready and missing orders and three contrasts. Eight authorized writes and zero negative writes or post-closure effects.
- Gremlin regenerated from exact changed bytes and unchanged tracked inventory hashes. The scoped extracted lab source and score-only replay are recorded with the study.

### Limitations and blocked checks

- Lab only. The original #194–#196 and #200–#209 grades and local ridge and continuation archives retain their original pins. The full repository archive suite is left for hosted checks.

### Next steps

- Leave this one draft open for Al. No further test, runtime repair, merge or deployment is assigned.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
