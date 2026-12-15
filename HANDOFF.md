# Repository handoff

Last reviewed: 2026-12-15.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `9534de9f98179ffce608c5b63ce0a29c15c0fb07` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `5a350d19baedcbe4213a20c9e6809eff145191a8b10387bef612be3e7fb33db0`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s bring oneowner up to date with mplpb/nabu and make sure combined mplpb nabu repo totes it as the everyday product for anyone collecting organizing etc data. Give oneowner an api setup and have it check mplpb in real time for updates. And let it be usable by standard Ai Ui like grok ChatGPT copilot meta Claude Gemini etc. So a user can use my Ui or an ai as guide into the project neowner they build.

### Implemented scope

- Promote OneOwner as the everyday collection/organization workspace in README, user/install/public-description guides and machine discovery.
- Document UI and user-chosen AI guide routes, page-local API prerequisites, native source support and separate product release status.
- Keep Combined engine/research UI unchanged; OneOwner code/pin/backup/API/update implementation is a separate product branch.

### Validation recorded

- All 53 affected agent/API/documentation/handoff/map/department tests passed.
- Infrastructure synchronization passed after reflowing the README to satisfy its existing fewer-than-180-line quickstart gate. The first limit rejection is retained in the validation record.
- Documentation audit, Gremlin refresh/check and handoff freshness passed before this small scoped evidence handoff; regenerate them after staging this addition.
- OneOwner has independent local evidence: 37 JavaScript, 11 Python, native chat26/26, learning20/20, source capture10/10, and new Chromium/WASM24/24 repeated from extracted interface ZIP; its full product release gates are separate.
- Supplemental review packet retains the prior navigation ZIP, includes the exact OneOwner v4 source packet, shared outbound handoff contract, return format and public byte readback. Product candidate4b28db7 has green fast/browser controls; its full extracted archive and Hub qualification are separate and still running at packaging.

### Limitations and blocked checks

- Navigation publication does not establish that the refreshed OneOwner engine candidate is deployed.
- Hosted chat clients require user-selected context or actual authorized browser tools; no universal remote-provider connection is claimed.

### Next steps

- Run affected documentation/discovery/handoff/map checks, publish scoped draft PR and read back its artifacts.
- Review OneOwner’s separate current-engine archive/WASM/browser and 2000-message gates before product release.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
