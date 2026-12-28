# Repository handoff

Last reviewed: 2026-12-28.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a7bcc20e10e876ff9a0d032fc070a5420b6a0999` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `cc88853275fcd8627eb6dccfd13eb198414aef062950a6d6841430b505bb2338`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Yes let’s do that can we ?

### Implemented scope

- Implement reusable reading-comprehension rules rather than subject/question-specific exceptions: distinguish observation reports from habitation, preserve uncertainty/attribution/negation/time, and return locations with source-bounded counts and details.
- Continuing Al performs maintainer-authorized implementation in this chat; no fresh Betty/Outside or independent participant is claimed. Native proof, current source gates and unchanged budgets remain authoritative.
- Preserve all earlier source fixtures, scores, failures and held studies. The old startup task handoff at f6a9946460ac1b2e4e0a2c90971614032c8b439c is prior state, not this work.

### Validation recorded

- 124 cases and baseline frozen before engine edits; original36/124, first80/124 and successive124/124 outputs retained with unchanged inputs.
- Final108 focused Python tests passed, including25 new regressions and overlapping124-case replay. Typed observation/habitation CLI smoke and two new public JavaScript/native-bridge queries checked source count, spatial relation, possible status, unknown independent event total and citations.
- Later probes caught possible-negation rendering, reported-versus-presumed classification and malformed count parsing; repaired without changing the old matrix. Client test caught top-level citations overwritten by the empty legacy owner; general composition adapter repair verified. Earlier outputs retained.
- Existing UI-script, browser transport and crawler checks passed. First restricted JavaScript subprocess failed; permitted-process rerun passed. Sparse/full source setup issues and first driver errors retained.
- Complete source ZIP for a7bcc20e10e876ff9a0d032fc070a5420b6a0999 passed CRC but extraction ran out of Cloud workspace space. Only the task-generated partial extraction and reproducible archive were removed; source/evidence retained. The old broad checkout test was interrupted after additional native defects were found; no full-suite pass is claimed.
- An additional source-diagnostic probe exposed an over-budget unresolved quote. All unresolved witnesses now share the caller proof budget; the adverse output and prior unpublished build are retained.

### Limitations and blocked checks

- Finite English clause/question families, literal Unicode subject/location names, one source-local alias or adjacent reference. Not general comprehension, translation, arbitrary coreference or independent evaluation.
- Counts distinguish statements, source documents and source-stated counts. Independent real-world event count remains unknown; sightings do not prove habitation or identity.
- Exact first failed intermediate source was not committed; its retained receipt/code hashes do not fully reproduce that intermediate. Baseline and final source pins remain separate.
- Final full archive/wheel/browser/WebAssembly, hosted exact-head full regression, merge and deployment require their own receipts. This feature is not claimed live from component checks.

### Next steps

- Freeze and verify the candidate archive; run extracted-source and repository-required checks.
- Publish one component evidence ZIP in the draft feature PR, fetch/hash-check published bytes, and return the exact pinned review prompt. Retain any adverse result.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
