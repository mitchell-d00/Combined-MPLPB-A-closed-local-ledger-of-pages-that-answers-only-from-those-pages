# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `824d28ce71aafeb69abed1d615cb6081c7aaf365` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `92aaa899bc8ac056881623bf794615973bebc75e399ff3c3fe940b9abbd33a1d`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Push a copy of the paper to papers too tell Betty and co

### Implemented scope

- Archive Mitchell D. McPhetridge’s Continuous Empirical Development v1.0 in papers/ and register the original PDF in the papers catalog and provenance manifest.

### Validation recorded

- Matched the supplied PDF’s SHA-256 to the digest pinned in Al Note 0038.

### Limitations and blocked checks

- The author-supplied paper and PR #158’s later diagnostic retain separate evidence records.

### Next steps

- Verify GitHub’s stored PDF against the supplied bytes and share the pinned archive and Al Notes with Betty and the team.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
