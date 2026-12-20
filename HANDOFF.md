# Repository handoff

Last reviewed: 2026-12-19.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `b4b5da6bb8930331ab3e1b96c47a71dde33bbab4` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `09023fa33ded08f7e2626d8dc7477dfc4d6c9f6fc78a49482c099f1755e4a295`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Yes, I agree with that. We can call it the package, and I don't want it to be MPLPB as a portable modular ecosystem scope and evidence, and we can do actually MPLPB slash Nabu, because I like Nabu being part of the brand name with that, because I'm probably going to eventually either go with Nabu as one of the names for a product. So anyway, and I do like what we've done with the central statement, and I do like your idea with the native implementation, charts. I like everything you've got presented there. I like the research notes. Let's put it in both MPLPB combined and V-tests, okay? I mean, I think that's a good home for both entry points.

We can also put it in Nabu if you want it to have its own page so people understand the package of all the modular things in the catalog.

### Implemented scope

- Added The Package — MPLPB / Nabu as an architecture/evidence note and matching JSON map, mirrored in Combined and B-Tests with a Nabu page rendered from the same map.
- Mapped ten native software/method parts, five runtime routes and six retained result families; linked source pins, prerequisites, covered connections and open checks.
- Linked the note from README, documentation index, research overview and package guide; updated current-document classifications and generated Gremlin/handoff records. Runtime engines and frozen research artifacts are unchanged.

### Validation recorded

- Read the current source contracts, package/review guides, four audience orientations and the v4 synthesis; checked 40 pinned source/evidence paths against the retained repository trees.
- Repository Markdown and JSON copies are byte-identical. Nabu source/output JSON matches the same map; 32 local links on the new page resolve, discovery and sitemap routes are present, and README remains below 180 lines.
- Nabu built 81 project pages and 77 archive checkpoints; its existing 42 tests passed before final publication preparation.
- Source checks run in the sparse checkout; exact-head full-checkout and archive-first CI are required before merging.

### Limitations and blocked checks

- This is a documentation and navigation update, not a new whole-package comparison, independent evaluation, timing run or general superiority/uniqueness claim.
- The 32 GB workspace has limited free space. Expanding the new handoff copy stopped on disk capacity; that duplicate was removed and the selected checkout restored. Omitted unchanged historical files use their previously retained base hashes only when preparing derived inventories; unmodified full-checkout CI must check the complete candidate.
- Initial preparation checks stopped on the unstaged new note and omitted optional browser assets; after staging, the whole-documentation audit stopped on omitted evaluation/themis-acceptance/README.md and infrastructure checking stopped on omitted assets/ai/runtime-parts/webllm.000.b64. These sparse-checkout limits are not passing full checks; unmodified CI must verify the complete candidate.
- Repository merge, Site deployment and public readback are separate subsequent records; this premerge handoff does not claim them.

### Next steps

- Run the complete candidate checks in GitHub Actions and merge only the verified head.
- Publish the matching Nabu package guide and verify its public bytes. Preserve the original papers, protocols, grades and held-study boundaries.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
