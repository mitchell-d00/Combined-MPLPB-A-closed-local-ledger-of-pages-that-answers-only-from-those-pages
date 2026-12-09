# Repository handoff

Last reviewed: 2026-12-09.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `91e8472f053aab414283ef84edcb763fb56bb161` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `b729c12046b3f405fc55c17db94f4032bf27fd99625212998412a71e5ad2e1cf`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Can we fix all the parts on the list that need it test the python version etc all the loose ends

### Implemented scope

- Keep Betty’s citation-budget repair separate; no native reader edits here.
- Correct the Python support claim to 3.10, fix the archive helper’s newer-only hashing call and add required minimum-version regression plus installed-wheel/desktop checks.
- Reconcile current status, preserve both M notes, archive the exact CED PDF and comparison guide, and close three superseded README proposals without merging their old trees.
- Add and qualify a selected desktop ZIP without removing research/evidence history.

### Validation recorded

- Original CED PDF SHA-256 and 158981-byte length verified; title page read back. Comparison guide recovered byte-identically from its pin.
- Retained Python3.8 import failure and first Python3.10 full suite (2021 tests, 3 errors in archive helper, 3 skipped).
- After the streaming SHA-256 fix, six focused archive/desktop tests passed on Python3.10. Installed wheel import/CLI passed outside the checkout; Python3.8 installer rejects the corrected >=3.10 metadata.
- First extracted desktop HTTP qualification passed after separately retained checker-envelope failures. Final committed candidate and full retest remain separate.

### Limitations and blocked checks

- No merge or deployment claimed; final-head CI remains to run.
- #106 historical exposure remains open under the existing private-custody/provider recovery plan; no destructive change or erasure claim.
- All study/release holds and original outcomes remain; #160/#163/#237 stay open.

### Next steps

- Freeze the maintenance candidate, qualify its extracted desktop/native wheel and rerun the Python3.10 suite.
- Publish a verified outbound evidence ZIP and draft PR; inspect exact-head CI and return to Mitchell.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
