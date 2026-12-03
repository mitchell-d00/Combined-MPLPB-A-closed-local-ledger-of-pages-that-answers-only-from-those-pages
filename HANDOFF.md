# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `178a98c0e580ddc7240ccd1bd660157700f311cf` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `140eecf4cefc63308f32d022356549aeb8344fd37fea3b47ab68037f4a878562`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Explore B tests and add it to team building notes so everyone and cast is aware

### Implemented scope

- Add a shared B-Tests entry to TeamBuilding for Al, Betty, Outside, Mitchell, the four Nabu paths and the built-in cast, with pinned scope, inventory, runners and custody routing.
- Publish Al Note 0070 and index it; distinguish Mitchell-authored external harnesses from target systems and third-party OOCC/CAD materials.
- Clarify that native gates enforce checked effects and regression suites detect exercised failures; no permanent mediation or universal parser/splitter/sorter CI coverage is claimed. Align Nabu’s public B-Tests description with this guide while preserving its illustration and dated repository snapshot.

### Validation recorded

- Read B-Tests README, COMPARISON_SCOPE, TEST_INDEX, MPLPB_NATIVE_COMPARISON, actual mplpb_seam_probe.py, evaluator tests, executable-gates reproduction and dispatch controls at 2b5edbb5e6ee7fd1d833332f072c63aaab224fd4.
- Recovered latest-created public PR #216 at 1073947d7fcf5ec4f9bd9c8f19420e65a8770519. Betty reports Note 0069 completed and stopped; this is report receipt, not an independent grade or score replay.
- Verified notes branch starts at 178a98c0e580ddc7240ccd1bd660157700f311cf; canonical roles, original experiment grades, held artifacts and #213 method pin are preserved.
- Documentation audit passed: 1,512 classified documents, preserved historical/vendor bytes and 68 indexed evaluation families. Corrected the inherited HANDOFF review-inventory date to match its explicit 2026-12-03 marker.
- Gremlin refresh and freshness check passed on 77,642 staged tracked paths. Checked all 11 shared-guide pinned references and the 16 team/cast participant routes.
- Nabu candidate built 70 project pages and 61 archived checkpoints. Five existing tests passed; checked 1,707 local HTML references and all 34 artwork paths/captions/sprite bounds. Preservation check retained all 70 project IDs/statuses/archives, old links, all 31 illustrations, the 2026-11-30 catalog date and unchanged dated Imp snapshot.
- Read tests.yml, mplpb-native-comparison.yml and current-mplpb-acceptance.yml at the B-Tests review pin. Actual native CI exists but its checked target commits are fixed; future MPLPB candidate coverage and new hosted run outcomes are not inferred.

### Limitations and blocked checks

- Documentation review only: no model call, native target run or historical result replay. Full MPLPB runtime release suite NOT_RUN.
- Native Gelhaus OOCC/CAD and M6 remain NOT_RUN in the inspected B-Tests record. CADLab is Mitchell’s evaluator-owned reference/control implementation.
- Shared routing is documentation, not automatic synchronization or proof that every cast component imported it. Exact adapter/CI invocation and effect-path coverage must be checked for each future claim.
- Betty’s #214–#216 first results remain ungraded by this Al; a public report is not readback of untouched returns and frozen scores.

### Next steps

- The next Al, Betty or Outside session should recover the TeamBuilding B-Tests section and acknowledge its publication pin before relying on it.
- For a future authorized B-Tests run, freeze target/harness/adapter revisions, packet, rubric, budgets and custody; retain first results and independently inspect actual effects.
- Keep Note 0069 and #214–#216 intact. Mitchell decides any next experiment; this note assigns none.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
