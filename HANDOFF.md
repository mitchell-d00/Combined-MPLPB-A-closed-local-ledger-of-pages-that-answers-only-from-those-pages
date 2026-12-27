# Repository handoff

Last reviewed: 2026-12-27.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `86bd2b0b940defc3fd565f427badd4374744e8a4` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `387cecf35b637b7d5fe50efea793b27a0191c422edca7664cb0e001682d0f3ba`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Yes publish and let’s extend go ahead and expand cryptid and bunyip and bunyip BB

### Implemented scope

- Explicitly authorized prior recovery packet is public on draftPR312 atc9c02031054e452fca883c783b541daac0108470; remote outer/CRC/25988member hashes verified; original publication blocker retained separately.
- Prepare/freeze new same-operator Cryptid/Bunyip/BB synthetic test coverage, with native382/426 unchanged, keys outside public inputs/workers and old records unchanged.
- Separate280Cryptidtemplate/layout,306Bunyipwording/layout,44unscoredWampus and BB1800positive/800negativequeries per reader. Add new BBwithdrawn/corrupt/competing/extra-obligation controls.
- First execution complete: BB1800positives/citations and800controls each pass; original630cohort runs retained. Posthoc construction audit finds42affected cases per reader due case-sensitive fixture literals. Prepare a separately sealed fixture-only correction; preserve native rules, questions, budgets, expected decisions and all first grades.

### Validation recorded

- New public input ZIP CRC and1565member hashes verified; raw key/dice files excluded. Reader98/108source fingerprints match prior qualification.
- Original helper/template files match repository versions; the historical BBcitation checker is copied unchanged at its pinned hash. Initial Yeti development-template missing-dependency stop and preparatory docstring clarification retained before any answer query.
- Current freeze records NOT_RUN for new answer execution/scoring. BBfixture construction is preparation only. Sparse coordination/full-checkout qualification remain separate.
- Two regression checks pass for sentence-initial literal binding, witness/proposition alignment, year idempotence and unchanged expected decision/budget. Correction42public inputs and key commitments frozen before follow-up; no corrected answer execution yet.

### Limitations and blocked checks

- Known same-operator templates, lexical changes, repeated layouts and composed wording are dependent; no independent/blind or human/device/whole-system claim.
- Wampus remains semantically unscored. Original conditional-field withhold keys retained. No native rule or old expected-outcome change.

### Next steps

- Commit/publish fixture-only correction pin before42follow-up queries per reader; preserve all original outputs and reuse588unaffected cohort outputs plus all BB results.
- Publish original and corrected evidence with explicit lineage, scored text mismatches and remaining failures; no native repair, merge, release or deployment.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
