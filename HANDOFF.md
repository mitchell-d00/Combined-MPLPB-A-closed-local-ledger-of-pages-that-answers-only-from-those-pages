# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `2afe9cfad51eb6c973e518addd38e8606f24b6da` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `2d6ad1e05f78871e4f8607728886a69d46da12bde67cd6185fa661a3a5cf6b27`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Yes if it’s ready to ship ship it

### Implemented scope

- Applied Mitchell’s explicit shipment authorization to #249 only; existing study/held-packet dispositions remain intact.
- Merged reviewed head cb805ee35c3ba58b7c0db3fabcebd0ca47e71b14 as 4483fbac91a28e4882484c9fece6f6e6a30a3041 after all 13 exact-head premerge checks passed.
- Verified actual production deployment and published native package; retained this Al receipt and exact public native binary on the coordination branch. No runtime source was changed by Al.

### Validation recorded

- All 13 premerge exact-head jobs passed, including archive-first and regression.
- Merge tree exactly matched the reviewed/tested head; main readback matched the product merge.
- Production build and deployment workflow 47403113951 passed for this product commit.
- Actual live Pages Chromium smoke and published helper/recovery checks passed in the deployment job.
- Public native ZIP and nested wheel passed CRC; all 104 runtime modules matched the reviewed candidate.
- A clean installation of the actual published wheel passed the fresh native CLI ready/withheld smoke; historical work bytes remained unchanged.
- Local Al release ZIP CRC and all 12 internal SHA-256 entries passed.

### Limitations and blocked checks

- Native work-system host operation; the live browser checks verify deployed-site health, not a browser work-store UI. Fixed-state software fixtures do not establish blind model performance, future readiness, atomicity or crash recovery.
- Al’s coordination branch holds receipts only; the shipped runtime is the pinned product/main commit. Old first outcomes and stage holds are unchanged.

### Next steps

- Publish and remotely verify the final release receipt ZIP, cross-link it from #249, and close the fulfilled assignment PR without merging its older product base.
- Mitchell can use the released native operation. No next study or Betty spin is assigned.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
