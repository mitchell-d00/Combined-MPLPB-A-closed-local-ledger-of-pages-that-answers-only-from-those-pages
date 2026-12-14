# Repository handoff

Last reviewed: 2026-12-14.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `878341967a86c9cc7d46718d821c7f752886c57c` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `75d0d39c29cf90036d39a8c2031f7e5dff30bd5317e1007c3d4637166247c750`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Very good push it to b tests and mplpb papers with its zip. Update the papers and files push the new one give me a pdf. And it’s zip too when you are ready. Call the critic human external critical tester; do not name his separate framework, describe its generic class. Include both human external pressure and the separate Outside worked example.

### Implemented scope

- Publish Externalizing Critical Pressure v0.2 PDF, editable Markdown and exact reproducible paper/evidence ZIP in the dated papers collections of Combined MPLPB and B-Tests.
- Correct actor attribution: unnamed human external critical tester supplied critical reports; later AI-assisted Outside worked example is a separate encounter. Describe the separate framework only by generic class.
- Update paper catalogs, documentation classifications, result navigation and open publication coordination; no runtime rules or existing study dispositions changed.

### Validation recorded

- Fresh retained-fixture replay completed on Python 3.12.14: 16/20 before the additional wording repair, 20/20 after, zero incorrect supported answers; both public packets preserve 150 canonical supports, 750 known paraphrases and 200 negative withholds.
- Separate 8001-byte structural probe reconstructed all bytes with original source and native graph unchanged. Historical results and unavailable private experiments keep their separate scopes.
- Corrected nine-page PDF rendered identically twice; all extracted text bounds checked and cover/reference pages inspected.
- Corrected ZIP readback passed CRC, exact 128-member inventory and 127 payload hashes; fresh extraction rebuilt the identical PDF and complete ZIP.
- Three resupplied human-authored reports match the previously supplied PDFs by SHA-256; the separate 900-row CSV matches the archived public copy.
- First publication documentation audit stopped on the old generated HANDOFF review marker before regeneration; corrected the generation order. This preparation stop was not a runtime test failure.

### Limitations and blocked checks

- Known authored/public fixtures are not an independent human cohort, untouched holdout or private-benchmark replay.
- The earlier historical 0/750 baseline, 7773-character result and full 2083-test CI job were not rerun for this publication.
- Repository exact-head hosted gates and public artifact readbacks are separate from the already completed local paper/reproduction checks.

### Next steps

- Push scoped draft publication PRs in both repositories and verify immutable public file/ZIP bytes.
- Review exact-head hosted checks before any normal merge; retain existing holds.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
