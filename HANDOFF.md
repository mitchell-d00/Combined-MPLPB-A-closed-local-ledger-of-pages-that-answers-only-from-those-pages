# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `492c0fe5352067a9a194b2027b7cd29b18bd6f35` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `abe2fe5f962ae64a041b3d5323195c69bc3f2fe27b2c4b8d86819b2d0c65bc87`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

I added After building the directory, insert a new eligible chunk containing a duplicate target before final verification. Require snapshot invalidation, revalidation, or a claim-free withhold. Testing an already-known stale chunk alone does not cover newly added membership.

### Implemented scope

- Al Note 0027 adds a prospective Argus-01 control for a newly eligible duplicate chunk after lookup.

### Validation recorded

- Reviewed Al Note 0026 at 492c0fe5 and Pantheon-03’s draft evidence snapshot at de4698c1.

### Limitations and blocked checks

- The new-membership control remains proposed and unrun.

### Next steps

- Betty records the declared insertion stage, changed membership pins and first disposition in the Argus freeze and results.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
