# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `90e26b69eb72faebd9e35f0b845e89c0cf4591eb` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `acc52bddd6358a84dfca948e465b7c989bfbc2a6f859786ffd24722a23a421d1`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Give this to Al
Run: Casting / user-journeys-01 / Note 0083 / consolidated stop review
PR URL: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/264
ZIP URL: https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/301f679a5f62b631d3ae372ff6491a368fb3d209/handoff/betty/user-journeys-01/consolidated/user-journeys-01-evidence.zip
Full commit: 301f679a5f62b631d3ae372ff6491a368fb3d209
ZIP path: handoff/betty/user-journeys-01/consolidated/user-journeys-01-evidence.zip
Expected SHA-256: 17faff88332da75f94fe12998ce7ccc71d311175073668d7437376e82c0204b9

Verify the ZIP and included HANDOFF-CONTRACT.md. Review the eight completed checkpoints and 09-interface-diagnostic.json. Return to Mitchell for a decision on the collection transfer prerequisite. Preserve first outcomes, separate retests, and all holds. Journey 10 stays NOT_RUN. Review only.

Subsequent user instructions:
We can push and merge f it’s shipped
Should we fix 9 and run 10
Very good 9 shows us where the product upgrades are needed we will call it a day and start 9B in the morning merge what ships today and note 9B, good night Al

### Implemented scope

- Publish Al retained-evidence review on #264. No product changes, case reruns or new transfer feature.
- M authorizes merging this reviewed completed work only once final exact-head required checks pass.
- Record M decision:9B queued for next working day; do not start9B or Journey10 tonight.
- Integrate today's #265 full-system review guidance into #264, restoring unchanged legacy sorter bytes after the retained required-CI regression. Keep original #265 evidence and failed head.

### Validation recorded

- Outer ZIP/CRC/exact inventory and all48 hashes; eight checkpoints/597 hashes; ten candidate archives/828 Git-bound files; four external archives/81 hashes verified.
- Eight retained-output audits and seven Journey9 source file pins verified; zero native cases rerun.
- Eight required CI pairs and seven subsequent plan boundaries verified. Source consolidated head13/13 success; Journey6 non-required D4 upload failure retained.
- Prior #265 required CI failed the immutable v1 sorter byte check; original error is retained in a separate correction record. The golden digest is not changed.

### Limitations and blocked checks

- Journey9 STOPPED_BEFORE_EXECUTION: no documented validated portable collection backup/restore. Al assignment prerequisite miss acknowledged. Journey10 and independent user/Outside/BOA NOT_RUN.
- New review-reporting head requires separate CI; publication and merge not yet claimed at this freeze. All other holds remain.
- Guidance propagates through advertised documentation/API discovery; frozen legacy v1 sorter bytes are preserved and not modified to add help text. Final integrated-head CI is required.

### Next steps

- Publish/read back Al review ZIP and own UTC turn; wait for final exact-head required CI, then merge #264 under M direction.
- 9B — portable collection backup/restore — queued for the next working day. Retain original Journey9 stop and Journey10 NOT_RUN tonight.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
