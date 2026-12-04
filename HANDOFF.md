# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `4b6ef1e219117888f12e9c4b99358f8634f2dec8` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c4c374c987734e18f96e300acd5e28dde8d9c54e8a039632e620c6eb61b4b98a`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make the user comfort map explicit and explain the engineering choices behind the named paths in Combined MPLPB, using the reasoning I gave in the conversation with Grok.

Write or update a User Comfort Map with the short distinctive name, plain functional description, naming memory aid and self-explaining starter for the main paths and rest of the cast. Add Engineering Choices explaining short unique handles, existing dual labeling, prompts, optional/public learning and inspectability. Place it where readers of the paths or method guide will see it. Do not invent names or change mappings.

Me and Betty finished white rabbit too

We will get Betty back on The original Mnemosyne sprint since white rabbit was a test to see if old could be used easy

### Implemented scope

- Add a User Comfort Map for all eighteen existing named entries with their unchanged names, functions and starter strings, plus documented naming associations.
- Record Mitchell’s engineering reasons from the Grok conversation directly: distinctive handles reduce overlapping-term collisions; dual labels and help prompts explain the functions; basic use does not require learning the cast; a public map makes optional understanding accessible without employment or an NDA.
- Link the map from the product, lab, combined-environment, cast-help and Eleos guides and the documentation index. Expose it in machine-readable cast discovery. Keep the historical method paper unchanged.
- Nabu uses the shared map in a public page and JSON endpoint, dual-label cast cards, main-path links and the method guide’s Engineering Choices section. Publication is separate.
- Record the maintainer’s report that White Rabbit is finished with Betty without importing a new grade or rerunning that work.
- Retain Mitchell’s clarification that White Rabbit tested ease of reusing older work, and that Mnemosyne is the next Betty workstream. Do not restart execution or overwrite the closed Turn 9 results in this documentation task.

### Validation recorded

- Nabu build and all fourteen existing site checks passed. Readback verified all eighteen names, mappings and starters unchanged, all eighteen naming reasons, five path/help links and the method note. The frozen method paper matched HEAD bytes.
- All eighteen map entries matched the existing names, responsibilities, guide links and exact starter strings. An initial documentation check found the current HANDOFF review marker’s catalog date stale; synchronize that operational entry explicitly to December 4 before the final audit.
- The corrected complete documentation inventory audit passed for 1,523 documents (299 current, 1,211 historical, 13 vendor) and 72 result families. Twelve focused repository checks passed; Nabu’s fourteen existing checks passed. The catalogue fix concerns the current generated HANDOFF marker only; historical dates and bytes remain unchanged.

### Limitations and blocked checks

- This documents the maintainer’s stated design reasoning, not a new usability study or an external adjudication of his Grok conversation.
- No runtime, agent permissions, blind keys, frozen grades, source evidence or role mappings changed. Later White Rabbit completion was reported by Mitchell; no new execution result was supplied for this documentation update.

### Next steps

- Audit the affected operational documentation and regenerate maps/handoff. Commit and synchronize the existing PR without merging.
- Publish Nabu’s matching comfort map while preserving its public audience, then verify the live path, method, map and JSON routes.
- After documentation publication, recover Betty’s latest Mnemosyne handoff and identify a bounded continuation without reopening or regrading the original Turn 9 closeout.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
