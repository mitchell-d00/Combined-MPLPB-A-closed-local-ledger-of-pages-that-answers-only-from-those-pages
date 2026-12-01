# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `615fa536c89579060f037cbc172fc6b9d08c68be` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `330b0b2ccbb472b185b642ee1e5b8819ebaa2d5640094d2833d4795a65bc89af`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Sorry had to check, Betty, the old merge hold is lifted. Merge completed work once the required checks pass on the exact revision. Preserve Argus’s missed gates in the lab record. Shamash can ship after its product checks pass, then verify the Sorter → import → citation path on the live site.

### Implemented scope

- The Shamash browser and desktop entry adds a Sort documents panel with excerpts, optional proposed links, a downloadable review and a direct route to the existing explicit source import.
- The UI reuses the native sorter on temporary copies of the selected source bytes. The review carries candidate context and precise source hashes and coordinates. Source admission and cited answers use the existing gates.
- Gremlin maps Shamash’s dependencies and live follow-up. Chronos records SHAMASH-SORTER-CANDIDATE with source commit 428b7dd4b536a74b37f579769774724660894a36. The evidence guide and this handoff point to the same verified product candidate.
- [Eye sprint 07 first results](evaluation/eye-sprint/07-one-link/RESULTS.md)
- [Argus Deep 13-source first results](evaluation/historical-experts/argus-deep-source-cap/RESULTS.md)
- [Argus Deep 12-source retention miss](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a6438c4ef65d3f6bab75313a0634d557f902c752/evaluation/historical-experts/argus-deep/RESULTS.md)

### Validation recorded

- The currently published browser bytes loaded in a fresh Chromium context and passed the existing import, citation, partial and inspection journey. The published app had no Sort documents entry.
- Candidate Chromium with actual Pyodide verified excerpts, proposed links, exact input-byte hashes including BOM and CRLF, JSON download, explicit import, unsupported-file handling and the existing cited-answer journey.
- 65 focused native sorter and browser bridge tests passed. Desktop HTTP preserved input bytes and rejected unsafe names and invalid UTF-8. Static UI, transport, infrastructure and documentation checks passed.
- Combined the two completed evidence records with Shamash. The integration preserves each frozen study tree and the tested Shamash product files byte for byte.
- The original 12-source Argus trial recovered both requested dates and lost four verified spans. The separate 13-source study recovered both dates and retained 61 of 61 in both modes.
- The full Chromium preview passed with a shared synthetic file used for sorting and explicit import. The smoke checked that its cited accession date opens the imported source. The hosted Pages smoke will run the same journey on the deployed revision.

### Limitations and blocked checks

- The product candidate supports UTF-8 text and Markdown. Browser acceptance used synthetic records on a tablet-sized Chromium viewport. Human onboarding, iPad Safari and the on-main deployment are unmeasured at this checkpoint.
- The 12-source Argus experiment and runtime remain on #182. The release integration preserves the measured history and adds no Argus runtime option.

### Next steps

- Check the exact Shamash head and prove its tree matches the prospective merged tree after #183 is on main.
- After the Shamash merge, match the successful Pages workflow to its merge SHA and verify sorting, explicitly importing the same file, and opening its cited answer in a fresh live browser context.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
