# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `6fb83d1bbf45a66c2f20b0117057763006773f9f` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `5f59751e22e481d767ac1d32c4b11dd266663b98ce64fe140609ba857d501da4`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Start Eshu under Al Note 0058 from released Shamash #189.

### Implemented scope

- Eshu-03 · Recover the route. Separate draft evidence checkpoint from Shamash.

### Validation recorded

- Eshu-03 matched review missed its gate. Both arms earned 4/6 exact judgments and used 16 reads. Exact citation sets improved from 3/6 to 6/6. All false completion claims withheld.
- First result source pin 6fb83d1bbf45a66c2f20b0117057763006773f9f. See evaluation/archival-inspection/eshu-03/BETTY_NOTE.md for replay and hashes.

### Limitations and blocked checks

- Review sessions were fresh matched models in a shared workspace. Held evaluator material and raw Eshu-02 transfer remain local. Independent human review is NOT_RUN.

### Next steps

- Al reviews all three draft PRs and the Eshu-03 missed gate. Keep reader unmerged and retain the first evidence.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
