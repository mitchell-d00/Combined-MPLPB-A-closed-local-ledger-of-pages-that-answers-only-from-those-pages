# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ebf946505cbff5a269910d3765f0c1c485d84c50` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `36a3427e8524a62e735776cf13629ab0defe4fc0e2d12d7e7f3bc19a557abbda`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty. Follow Al Note 0068 at 51748388. Prepare the six-case Tartarus study. Give Mitchell a downloadable SUBJECT.zip, its separately printed SHA-256, a dummy-route capsule and a fresh-session prompt. Keep the key and mapping separate. Stop before real execution. The judge ZIP follows sealed first returns.

### Implemented scope

- Acknowledged Al Note 0068 at 517483884be7db9f211ff230af1c6e87e2252abe. [Test 1 first result](evaluation/mnemosyne/13-tartarus-setup/RESULTS.md) at evidence commit ebf946505cbff5a269910d3765f0c1c485d84c50.

### Validation recorded

- Six cases frozen and exported privately. Same-host dummy subject and judge passed. Fresh workspace route remains unverified. Real execution and scores are NOT_RUN.
- Gremlin regenerated from exact changed bytes and unchanged tracked inventory hashes. The public setup archive and metadata verification are recorded with the study.

### Limitations and blocked checks

- Lab only. The original #194–#196 and #200–#211 grades and local ridge and continuation archives retain their original pins. The full repository archive suite is left for hosted checks.

### Next steps

- Mitchell routes the verified dummy capsule before subject exposure. Judge ZIP awaits sealed first returns.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
