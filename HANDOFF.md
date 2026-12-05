# Repository handoff

Last reviewed: 2026-12-05.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `4483fbac91a28e4882484c9fece6f6e6a30a3041` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `9395a0557f5ee20e85ac3eaf567fc055c32c3994eff2dc0a0f73f120b1f27b82`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make central engineering idea: make a claimed outcome answerable to retained evidence, and preserve the mismatch when they disagree. Explicit in research overview goals etc

### Implemented scope

- Add a canonical research overview and five explicit goals, with a matching machine-readable record.
- State the central principle in the main introduction, full environment, Experimental Lab and TeamBuilding shared purpose.
- Mirror the overview/goals in B-Tests and surface the same principle in Nabu home, Nisaba method and CED pages.
- Keep historical papers, frozen protocols, raw evidence, original grades and study/release holds unchanged.

### Validation recorded

- Nabu built all 74 existing project pages and passed all 14 existing tests.
- Central principle verified in generated home, three project pages, AI index and catalog JSON.
- B-Tests passed all 148 existing unit tests; MPLPB passed six focused snapshot/documentation tests.
- The mirrored documentation ZIP passed CRC and all 13 member checksums.

### Limitations and blocked checks

- Documentation and content clarification only; no new experiment, native runtime change or independent certification.
- Byte identity, correctness, outside-world truth, overlapping views and independently checked evidence remain distinct.
- Repository publication/readback and hosted CI, plus actual Nabu publication status, are recorded in final PR receipts.

### Next steps

- Validate the updated documentation and generated handoff.
- Publish focused draft PRs with a checksum-bound documentation packet and update the existing Nabu public site.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
