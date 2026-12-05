# Repository handoff

Last reviewed: 2026-12-05.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `90716050e26e71323883589a91c862522ce3a6cc` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `16f3d8260ca660831b4022776455a1c9f5bca3315a4a743a96b8387b675557cc`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Merge it they look good I examine on outside
Also check for unmerged loose ends we will do a single tidy up too

### Implemented scope

- Merge the verified arc in both repositories, then consolidate the three completed public documentation/evidence drafts and their two B-Tests mirrors in one tidy-up per repository.
- Preserve the frozen paper, arc and research-principle packet bytes; reconcile guide insertions and refresh current coordination/maps/indexes.
- Record the complete open-PR inventory, distinguishing included work, retained research checkpoints and older tasks needing separate review.

### Validation recorded

- Prior arc heads passed all 13 MPLPB and 5 B-Tests check runs before merge; published merged-main archive readbacks verified unchanged ZIP and all member hashes.
- Integration imports original source deltas from pinned drafts and retains frozen packet bytes. Candidate and hosted validation are recorded in the integration receipt.

### Limitations and blocked checks

- Open-PR metadata inventory is not a complete source audit of all historical work.
- 76 research checkpoints and 10 older public tasks remain open; this cleanup does not release studies or execute old plans.
- Hosted checks on the new integration candidate and remote readback remain publication gates; no new experiment is authorized.

### Next steps

- Verify combined documentation, inventories, unchanged archives and repository requirements.
- Publish the two integration PRs, verify their exact remote packets and merge after green required checks under the user’s current authorization.
- Return merge pins, exact conclusions and remaining queue.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
