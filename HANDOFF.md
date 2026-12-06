# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `1adce431952a8bb7e3946c22e3b387cc145675df` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `cb316968e489e10e21a0333f1cdbdc8d8abda273e7ae66917930891a1381f67f`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run: Casting / casting-batch-02 / Note 0082. Verify the pinned ZIP, CRC, inventory, and member hashes. Follow the enclosed HANDOFF-CONTRACT.md. Review the ten checkpoints in order using CHECKPOINT-LOCATORS.json. Preserve the first outcomes, separate retests, and exact-head CI observations. Record the blocker and stop if verification fails. Return the review to Mitchell on draft #261. Preserve all existing holds, including original Mnemosyne’s closure, the r1 stops, Asclepius Turns 12–14 as NOT_RUN, and #241 custody. Independent Outside and BOA evaluation stays NOT_RUN. No merge, release, deployment, eleventh task, or further batch.

### Implemented scope

- Al review of the exact sealed Note 0082 return on draft #261; no product/runtime changes.
- Accept ten bounded engineering checkpoints, retaining original failures, separate retests and documentary/native distinctions.

### Validation recorded

- Consolidated 53 and checkpoint 451 member hashes; eleven source archives and 3,243 files bound to pinned Git; ten nested captured ZIP copies verified.
- Ten required gate pairs and all nine advance boundaries checked; submitted head has 13 successful hosted checks. Active main branch rules name archive-first/regression.
- Ten offline retained-output audits, eleven existing Python compatibility tests and JavaScript API suite passed. No native case or original study rerun.

### Limitations and blocked checks

- Independent Outside/BOA remains NOT_RUN; worksheets do not demonstrate enforced assistant behavior or participant independence.
- Review publication head CI and remote review-ZIP readback are recorded separately after publication.

### Next steps

- Publish review and verified outbound ZIP to existing draft #261; return to M for decision.
- Keep all study holds and #160/#163/#237 open; no merge, release, deployment, eleventh task or further batch.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
