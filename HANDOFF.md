# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `d29270364728eee0a727806240ac73543ac17000` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `15fb81a152fc13277bd5f34714953d86e59c7f809e4f195d5dc9a942fa040f9d`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Next cast member Eleos it is a dedicated help and user comfort aid it can explain things kind of like a smart FAQ

### Implemented scope

- Add Eleos as a dedicated help and user comfort role, with a source-linked FAQ, optional help index, plain-language explanations and patient teaching at the user’s pace.
- Register short role-and-address starters in AGENTS, TeamBuilding, public discovery metadata, llms.txt, cast plan and documentation navigation. Keep the Al/Betty runtime API and existing role responsibilities unchanged.
- Recognize Eleos as an Imp receipt actor; help remains read-only and manual relay does not infer write or execution authority. Keep observation packets and tomorrow’s Google repeat separate.

### Validation recorded

- Twenty-six focused Imp, documentation, handoff, Gremlin and department-navigation tests passed. The HTTP Al/Betty metadata check initially could not bind loopback under the default network sandbox; it passed unchanged with network capability enabled. Total: 27 focused checks passed.
- Static repository infrastructure synchronization passed. Eleos guide discovery resolves; the Al/Betty metadata role keys remain unchanged, and an Eleos neutral receipt validates locally without publishing the example.
- Gremlin and Chronos refreshed successfully; generated handoff freshness and documentation audit passed. No new model call, user study, experiment or website deployment was performed.

### Limitations and blocked checks

- This is a documented help role, not an embedded FAQ engine or deployed website change. Short-prompt reliability and user comfort have not been evaluated.
- The current Nabu site and main are unchanged by the draft. No full local extracted-source release check is possible within available disk space; hosted archive-first remains separate.

### Next steps

- Publish a separate draft PR after maintenance checks; verify exact head and remote source bytes. Require hosted exact-head archive/release gates before any separately authorized merge.
- Let the user try Eleos for an actual question. Retain any later onboarding observation separately; finish the Google repeat before drafting the paper.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
