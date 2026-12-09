# Repository handoff

Last reviewed: 2026-12-09.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `dbbe2e009d70ac24c382b9216a17f69588c50c4f` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `b090b8cd87216b68c752bdb5f6768efb19fd61eb67cf165719bd964e4b410f18`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make that a M note as well

### Implemented scope

- Preserve Mitchell’s three-paragraph modular-method statement verbatim as a second M—User note.
- Keep Al’s accompanying clarification separately attributed; link the note from the existing user guide and Nabu’s M Notes card.
- Preserve the first M note, earlier packet and all held outcomes.

### Validation recorded

- Exact UTF-8 quotation reconstruction passed; source/statement hashes are recorded in the new packet.
- Documentation audit passed after staging the new tracked note; the earlier pre-staging inventory check reported it as unclassified/removed.
- Infrastructure synchronization and Chronos refresh passed; no unresolved Chronos items.
- Gremlin refreshed the staged inventory: 78,863 paths.

### Limitations and blocked checks

- The note explains modular intent; it does not newly execute or independently validate the cross-repository examples.
- No runtime behavior or existing study/release hold changes.

### Next steps

- Publish the second note and verified packet on existing draft #279.
- Update the public Nabu M Notes link and return the exact published source to Mitchell.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
