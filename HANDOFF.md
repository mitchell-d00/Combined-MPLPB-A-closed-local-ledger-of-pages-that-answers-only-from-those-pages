# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ec70d6628051af2648339733c542f1b14dd16d25` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `27a2a143567b773697ddc8ce6942a7cebcc738fc555ae0254d4bfb200be2a7f7`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Finish up and merge
And we will get set for a seprate Betty chat I’ll relay
Very good and you will stay the Al

### Implemented scope

- Integrate reviewed language#271, backup#267, cleanup#270 and retained Al/Nabu receipts with parent history preserved.
- Strengthen current-status coverage for helper-only drift; add a real restored-collection factual-chat composition control.
- Prepare separate fresh Betty recovery starter; Al remains reviewer and M relays.

### Validation recorded

- Source composition verified: five language helpers unchanged; backup/index/bridge unchanged; App query/chat and export/restore AST match tested parents; frozen sorter unchanged.
- Eight status gate controls pass. Initial composition fixture without body Name refused; corrected fixture passed, no runtime change.
- Component runtime19f124 and9B final reporting heads13/13CI passed; combined candidate checks not yet run.

### Limitations and blocked checks

- Intermediate local merge commits are unqualified; final combined exact-head checks required.
- No general conversation/pronoun-memory, new yes/no inference, public package release or evidence/history migration.
- Native component first results and all retained failures/retests remain unchanged.

### Next steps

- Commit/freeze combined candidate and qualify extracted source; publish/read back Al integration evidence and fresh-Betty packet.
- Wait for final exact-head requiredCI, merge under M explicit direction, verify merge tree and post-merge deployment.
- Keep all holds; give M a literal verified fresh-Betty starter after shipping.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
