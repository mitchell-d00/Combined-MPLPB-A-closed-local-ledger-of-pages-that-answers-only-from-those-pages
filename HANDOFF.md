# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `6b302f8a8b46ab468fdfcaad901700f56215241d` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `536665acec068f1ada64dbb8d5e6a1da971469653013a613fc976462e90f6782`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run one authentic-source Concordance test, then merge the verified lab work. Freeze one small archival packet. Compare three paths. Merge #149 first, then #150.

### Implemented scope

- [Original-byte Betty Note](evaluation/archival-inspection/connected-collection/byte-readback/BETTY_NOTE.md).
- [Connected collection Betty Note](evaluation/archival-inspection/connected-collection/resume/BETTY_NOTE.md).
- [Connected collection first result](evaluation/archival-inspection/connected-collection/resume/RESULTS.md).

### Validation recorded

- Verified existing Concordance and Argus PR pins and froze original bytes, exact witness ranges and detached expected outcomes.
- First readback matched both exact original and canonical witnesses. Wrong occurrence and same-visible-text stale revision withheld, revised receipt was checked, and d157 TEI remained fragment-only.
- Pinned both passing original-byte witnesses and froze separate connected collection case inputs, stages and budgets before implementation.
- All nine connected cases passed. Fresh processes revalidated exact raw witness dependencies. Pointer ambiguity and changed snapshots stopped. Chronos kept date roles separate. Actual interruption and simulated effect denial passed with zero executor attempts.
- Active dependency-byte verification retained 9/9 on unchanged inputs. A changed adapter with identical eligible sources withheld at checkpoint_dependency_changed before native proof.
- #149 at 5970b75a passed all 12 exact-head checks. The original-byte receipt reproduced exactly. The merged tree at 7d63e55f matched the checked source tree, with 21 remote paths verified.
- Separate authentic transfer missed its discovery threshold. Released ranking 6/6; both chunk arms 3/6; all native outputs claim-free. Both synthetic late-duplicate routes passed.

### Limitations and blocked checks

- Lab only. Authentic transfer remains open. #147 fresh stays sealed and NOT_RUN. Flat reader and production dispatch are outside this change.

### Next steps

- Reproduce both archived scores and fresh-process resume from a clean checkout of #150 after retargeting to main. Verify exact-head checks and all changed remote bytes, then merge if they pass.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
