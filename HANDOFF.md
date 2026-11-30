# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `d058beb1127df5b6fabc58ea71c9ab413844053d` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `0f427281c99bea543426c5dc39066cea6be7c576a98c3ccd398d5d20a45a7487`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Record the supplied first read-only Betty Charon recovery report.

And note outside is meant to be outside so it’s fed over etc is meant to expose weakness outsides are never the same really but they do same thing external stress

O I ask them to read it don’t assign roles don’t tell the, I’m working on it and have them test it critically

It’s from the outside humans or external Ai can be outsides like Ben and my own critical views of Ai etc I like boundaries

But make it method not a way everything breaks it only the method breaks it a neutral review or knee jerk don’t and it promotes ballanced fairness

### Implemented scope

- Al Note 0042 retains the first read-only Betty prompt and response. The entry link opened the default repository. Betty reported finding the candidate through PR #163 and its pinned README.
- Al Notes record Outside as external stress. Mitchell asks for a critical test without assigning a team role or disclosing his involvement in the prompt. Mitchell chooses the materials and decides what to relay.
- Record human and external AI reviews as possible sources of Outside critique. Attribute Mitchell’s own critique to him and preserve the exposure and independence boundaries.
- [Outside stress-test method](handoff/al-notes/README.md#method-for-a-fair-stress-test) defines the claim and fair criteria before checking, keeps the first result, and weighs favorable evidence alongside failures and uncertainty.

### Validation recorded

- Verified the current #160, #162 and #163 heads and preserved the first return and its evidence boundaries.

### Limitations and blocked checks

- Al and Betty used different entry links. Outside remains NOT_RUN. The test return does not establish product deployment or reader transfer.

### Next steps

- Preserve any neutral-prompt Outside stress review separately from Al and Betty orientation, including the supplied materials and observed exposure.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
