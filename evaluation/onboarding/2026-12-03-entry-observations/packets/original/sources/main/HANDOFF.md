# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `be674e42b76f801e1dc62bc5a909be35184b098d` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `3247f76d5d2fa6a8006b8170a982972c439383a893ec009730826be6193f13ec`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Yes—there’s finished work worth publishing. I’d prioritize the infrastructure and documentation, while Betty continues the lab. My recommended release is #217 with refreshed status, followed by #198 and #213 on a checked combined revision. Keep #218–#223 and Betty’s successor experiments at their existing lab status.

### Implemented scope

- Prepare one combined TeamBuilding revision preserving #198’s five-paragraph Al direction and #213’s two-ZIP session relay verbatim on #217 infrastructure. Retain both source PR pins and regenerate coordination records instead of merging old generated inventories as authority.
- Combine documentation against actual main after #217 merged at 0d35aab49c04db3660c7fd40db332ad57ee7b3b8. Preserve original #198 and #213 blocks exactly; keep source pins and regenerate all derived records.
- Reconcile the public startup cursor, Imp, cast plan and Hangout through reported #231. Stop the Note 0075 cursor at Turn 8 with no next authorized turn; retain the earlier #225 snapshot and all first results.

### Validation recorded

- Source additions were read at #198 7e6ee5b0a0b1ac4c676ed88c741dc3cb866620b2 and #213 2381189974654ba90df32ae69a47c362e0866e66. Both inserted blocks are byte-identical to those originals, including citations and custody/reveal requirements.
- No reader, proof kernel, host adapter or frozen lab artifact is changed by the combined documentation content. Current-head regression/archive/browser evidence remains required.
- #217 merged at 0d35aab49c04db3660c7fd40db332ad57ee7b3b8 after all 13 fresh head check runs passed. Independent Git comparison found its merged tree byte-identical to tested candidate 0b7aad98ec32c8f4d6a786affea36c5b11564242. Pages run 47137982770 was started; deployment success remains unobserved at this preparation.
- B-Tests #9 resolved against current main at 440d00ab51fdbc67f8c294aa504ce9da4c51e176, passed all 148 local tests and five fresh hosted check runs, and merged at a8c4154a391c5c3bacd2e60f06936d125a858e93. All 59 publication manifest entries and original/current paper and data file identities were preserved. This is catalog integration and retained executable replay, not a new native OOCC or M6 trial.
- Al read the pinned public reports #224–#231 and #231 RESULTS.md. Betty reports an evidence-retention exception with eight retained returns, no full-packet score and Turn 9 NOT_RUN. New raw scores and partial readback remain independently NOT_RUN by Al; the missing host outcome is not inferred.

### Limitations and blocked checks

- Actual #217 main integration is observed. The combined #198 revision still needs its own exact-head hosted archive/regression/browser checks; Pages deployment must be observed separately.
- No new model call, blind relay, lab candidate promotion or publication of held material. The two-ZIP description is a public method, not authorization of a new evaluation.
- The preceding combined head be674e42b76f801e1dc62bc5a909be35184b098d had nine pushed file identities verified against readback, eight via GitHub connector and the 12.6 MB manifest via public raw download after connector transport failure. These receipts apply only to that earlier head; changed source requires fresh gates and readback.

### Next steps

- Publish the combined #198 revision for strict current-main gates. Merge only when those exact-head gates pass; then close #213 as content-integrated with its original pin retained.
- Observe successful actual Pages package build, deployment and post-deploy Chromium before calling the browser release verified or closing #199 as superseded. Keep Betty lab candidates separate; older Janus/Charon/CED integration remains separately scoped.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
