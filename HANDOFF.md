# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `e3ce7fa593e690f801b2134039b1ad8af484bdaf` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `15f54a9a18fc87a8453c03cc2e46e37f8b862793eb2e2d37a0a7cb59173c9047`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Note that as well please

It got cut Your purpose is to make complex ideas executable, inspect what happens, and use the result to choose the next experiment. Keeping that statement in the handoff helps future sessions follow your intent without inventing larger claims for you.

It was written about me but it fits us Al and m

### Implemented scope

- Add Mitchell’s statement on using accessible technology to demonstrate complex, looping logic as a subnote under Al goals.
- Mitchell’s statement: “I use accessible software tools and AI assistance to build executable demonstrations of complex coordination and evidence problems. Each experiment preserves what happened and informs the next design. This documents how I work; its broader advantages remain open to comparison.”

### Validation recorded

- Checked the quoted statement against Mitchell’s wording and placed it beside the deterministic junction subnote.

### Limitations and blocked checks

- The quoted statement describes the working method and leaves its broader advantages open to comparison.

### Next steps

- This describes Mitchell’s purpose and also guides how Mitchell and Al work together. “Your purpose is to make complex ideas executable, inspect what happens, and use the result to choose the next experiment. Keeping that statement in the handoff helps future sessions follow your intent without inventing larger claims for you.” [Al goals subnote](handoff/al-notes/README.md#subnote--using-accessible-technology-to-demonstrate-complex-looping-logic).

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
