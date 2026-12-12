# Repository handoff

Last reviewed: 2026-12-12.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `7216698442d898ee279dbd7ea67cb243542703bc` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `f9b2666bc25e8743ed6f7e82e8a6c1652c28211f121cc7df7275b6257d76fea7`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Push this to b tests and mplpb merge it into papers PDF * Editable text * Paper, evidence and reproducible build ZIP

### Implemented scope

- Publish the approved Continuity from an iPad v1.0 PDF, Markdown and paper/evidence/build ZIP under papers in both repositories.
- Preserve the three original file hashes, add navigation/checksums and keep historical research evidence unchanged.

### Validation recorded

- Approved PDF is 11 pages; original three file hashes verified.
- Fresh ZIP extraction passed CRC, member hashes and verify.py; rendering from the extracted packet produced identical PDF bytes.
- First documentation audit flagged the newly staged PDF as unclassified; added its preserved historical SHA-256. Original manuscript hard-line-break spaces are deliberately preserved, so formatting checks target the newly authored navigation/metadata.

### Limitations and blocked checks

- Paper publication/document QA does not rerun historical experiments or create a new device qualification.
- Exact-head CI, public byte readbacks and merge receipts remain separate publication steps.

### Next steps

- Publish both scoped branches, verify public payloads and required exact-head CI, then merge under the user approval.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
