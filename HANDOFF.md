# Repository handoff

Last reviewed: 2026-12-09.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `c1e54cbe2593a2bb5b3cb495379a5e7a26cd623c` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `f2c7b675c51e02a675a9d4ea531c654189ae8949a64cb547513591b73c411785`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make a M note “
In a system built for checkable continuity, failure is not the opposite of progress. It is the retained material. The first miss, the wrong return, the CI failure that still expected the old order, the held-out questions that still break; those stay. They become the pins, the FIXLOG entries, the ZIPs that later heads sit beside.

Without that, you only have claims that something improved. With it, you have a stack of exact earlier states. Someone else can see what failed, what was changed, what was retested, and what still fails. That stack is what lets the next layer be built on something solid instead of on a cleaned-up story.

The “mountains of poop” are the retained failures. The height to touch sky comes from not burying them.”

### Implemented scope

- Record Mitchell’s three-paragraph M—User statement verbatim, with an explicit author/date and source/evidence route.
- Link the preserved note from the existing M section of the User Comfort Map; leave the already-merged #278 unchanged.

### Validation recorded

- Quote reconstruction exactly matches the user-supplied UTF-8 statement; both source and statement hashes are retained.
- Documentation and handoff checks are recorded after execution; no runtime or test changes.

### Limitations and blocked checks

- The M note is a preserved method statement and metaphor, not an execution receipt or numerical progress measure.
- All existing holds and historical outcomes remain; no new study or Betty feature.

### Next steps

- Publish the note and verified outbound packet in a separate follow-up from merged main c1e54cbe2593a2bb5b3cb495379a5e7a26cd623c.
- Record actual CI and source publication; return to Mitchell with exact note link.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
