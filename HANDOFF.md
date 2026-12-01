# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `428b7dd4b536a74b37f579769774724660894a36` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `61df472037b372f9bd7190200ae4cda2b10ff14ec7601a5e79412b6deb507b60`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make sure and co is updated as well as Betty we can call this a milestone event if you think it deserves it

### Implemented scope

- The Shamash browser and desktop entry adds a Sort documents panel with excerpts, optional proposed links, a downloadable review and a direct route to the existing explicit source import.
- The UI reuses the native sorter on temporary copies of the selected source bytes. The review carries candidate context and precise source hashes and coordinates. Source admission and cited answers use the existing gates.
- Gremlin maps Shamash’s dependencies and live follow-up. Chronos records SHAMASH-SORTER-CANDIDATE with source commit 428b7dd4b536a74b37f579769774724660894a36. The evidence guide and this handoff point to the same verified product candidate.

### Validation recorded

- The currently published browser bytes loaded in a fresh Chromium context and passed the existing import, citation, partial and inspection journey. The published app had no Sort documents entry.
- Candidate Chromium with actual Pyodide verified excerpts, proposed links, exact input-byte hashes including BOM and CRLF, JSON download, explicit import, unsupported-file handling and the existing cited-answer journey.
- 65 focused native sorter and browser bridge tests passed. Desktop HTTP preserved input bytes and rejected unsafe names and invalid UTF-8. Static UI, transport, infrastructure and documentation checks passed.

### Limitations and blocked checks

- The product candidate supports UTF-8 text and Markdown. Browser acceptance used synthetic records on a tablet-sized Chromium viewport. Human onboarding, iPad Safari and the on-main deployment are unmeasured at this checkpoint.

### Next steps

- Betty owns the merge of qualifying completed lab records. Keep the first blind Argus score and the separate raw-return audit. Carry proposed Argus runtime changes on their own release decision.
- Review the Shamash draft and all hosted checks at its current head. After a qualifying product merge, verify the deployed GitHub Pages workflow from sorting user files through source review and cited answer.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
