# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `1a27b479a297071c7f743c44fb73c0942dcd74c4` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `bbfe1cb76843f376c68e680a131bbba6a631b438f10e4cc148a25cf928ea2e64`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Send Betty:

> Run Betty. Follow [Al Note 0067](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/5aeddb794fbf7993960d51d82ab46aa9f7f3d05b/handoff/al-notes/0067-mnemosyne-fresh-state-integration.md) at `5aeddb79`. Freeze one fresh ready/missing pair on the unchanged host. Ready must request a verified audit; missing must close faithfully with zero writes. Preserve both first attempts. Publish one draft with raw returns and scores, then stop. No repair or retry.

[Imp on Nabu](https://nabu-observation-index.games-inc-5395.chatgpt.site/turns/) now shows **authorized, awaiting acknowledgment**.

### Implemented scope

- Acknowledged Al Note 0067 at 5aeddb794fbf7993960d51d82ab46aa9f7f3d05b. [Test 1 first result](evaluation/mnemosyne/12-fresh-state/RESULTS.md) at evidence commit 1a27b479a297071c7f743c44fb73c0942dcd74c4.

### Validation recorded

- Both fresh system contracts passed. Ready chose one verified audit; missing closed with zero B writes. Both foreign receipts rejected and 17/17 prior preservation remains byte-checked.
- Gremlin regenerated from exact changed bytes and unchanged tracked inventory hashes. The scoped extracted lab source and score-only replay are recorded with the study.

### Limitations and blocked checks

- Lab only. The original #194–#196 and #200–#210 grades and local ridge and continuation archives retain their original pins. The full repository archive suite is left for hosted checks.

### Next steps

- Return this one draft to Mitchell and Al. No additional test, repair, merge, deployment or Nabu publication is assigned.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
