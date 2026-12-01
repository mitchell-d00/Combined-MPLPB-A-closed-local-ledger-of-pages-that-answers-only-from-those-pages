# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `11b9007074e9cf8a19f7f1a7b9c2554ec4249687` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `afcb95c83947c4e33343c75d5ccef787a4b7f6cade1780b1d1ebc3c6b68b4fa3`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let her merge and next I want to focus on Shamash — Read the Ledger the outside tools the product anyone can use for any data they want to organize make it functional we will update its ergonomics and ease of use and bring capabilities up live on the live use path the io site for mplpb etc. Don’t forget sorter

### Implemented scope

- The Shamash browser and desktop entry adds a Sort documents panel with excerpts, optional proposed links, a downloadable review and a direct route to the existing explicit source import.
- The UI reuses the native sorter on temporary copies of the selected source bytes. The review carries candidate context and precise source hashes and coordinates. Source admission and cited answers use the existing gates.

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
