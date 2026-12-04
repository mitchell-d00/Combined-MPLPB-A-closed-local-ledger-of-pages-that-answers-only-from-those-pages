# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `4483fbac91a28e4882484c9fece6f6e6a30a3041` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `6175bc4ff58b4b2c202a547a9c883c00279933534aeb800fbd32604ccbab2ad0`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Make my distinction explicit and the names are only memory aids they all are shipped things so it’s not world building make sure everything has it’s literal function name too as well as the memory fluff

shipped modular components though mplpb combined is a demonstration of full system being used to build mplpb

### Implemented scope

- Nabu is the hub for shipped roles, tools, games and methods; users choose as much or as little as needed.
- Combined MPLPB demonstrates the full system being used to build and maintain MPLPB under human direction.
- Preserve established names and mappings; pair memory aids with literal function labels in guides, catalog cards/pages and API records.
- Keep published artifact, deployed service and tested behavior statuses separate; role starters do not spawn runtimes.
- Updated the primary route, product, component, method and contributor guides plus repository machine discovery; no runtime behavior changed.

### Validation recorded

- Nabu build generated 74 project pages; all 74 have literal functional_name/dual_label fields and visible Literal function sections.
- All 18 cast records retain their existing identities and have literal function fields and self-explaining starters.
- All 14 existing Nabu tests passed; artwork and starter integrity checks remained intact.
- Documentation audit passed after staging the new canonical map.
- Outbound documentation ZIP CRC and all four internal SHA-256 entries verified.

### Limitations and blocked checks

- Browser visual QA NOT_RUN for this content update.
- No new experiment or semantic result; no original report, label, first outcome or study hold changed.
- Adoption follows each component’s actual dependencies and permissions; this does not assert every artifact is an independently installed service.
- Site publication is pending at this freeze; final public PR receipt records its actual deployed version.

### Next steps

- Validate and publish the focused repository documentation PR and pinned packet.
- Publish the matching Nabu source with the immutable repository-map pin, verify native Sites deployment and HTTP readback, and return the result to Mitchell.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
