# Repository handoff

Last reviewed: 2026-12-13.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `876be55246cf92a2413da3001efe57c0844f04c2` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `0f990e30b852235b1889cbc07a92590ba62724cf389a30c92288ece537d7edd0`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Go through all my repos make sure games have the browser site in read me everything is MIT and all place holders in Readme are filled in with site link etc; make sure Nabu links to live sites for all games and tools that have them.

### Implemented scope

- Standardize the original Combined MPLPB code and documentation under the MIT License at Mitchell’s explicit direction.
- Preserve the exact earlier root license and all third-party, imported corpus, vendored and frozen artifact license bytes.
- Add a concise README license pointer and current scope guide; no engine, test, workflow or held-study changes.

### Validation recorded

- Current source audit found53 public owned repositories and26 HTTP200 GitHub Pages sites; the Combined README already links its actual browser site.
- Standard root MIT text is taken from Mitchell’s existing Adventure Seed MIT license, retaining the existing Combined copyright.
- Previous root license copied verbatim to legal/prior-license-2026-12-13.txt; matching SHA-256 recorded in LICENSE_SCOPE.md.
- First local map refresh correctly stopped on unmapped new LICENSE_SCOPE.md/legal paths. Their delivery-operations ownership was explicitly added before regeneration.
- An attempted extra full worktree ran out of disk space; Git removed that incomplete checkout. The existing clean checkout is used, with original branches and audit files retained.
- 20 documentation, handoff, department and Gremlin tests passed; infrastructure, documentation inventory, current-status, Chronos and whitespace checks passed.
- The first focused command named two nonexistent test modules; the corrected invocation used the repository’s actual test filenames. No source check failure was relabeled.

### Limitations and blocked checks

- A new grant for original material does not relicense third-party works or remove previous grants. Historical byte-pinned artifacts remain unchanged.
- Cross-repository and Nabu publication results are recorded separately; hosted exact-head checks are not yet claimed.

### Next steps

- Publish the scoped MIT license PR; require exact-head archive-first and regression checks before merging.
- Publish and verify the companion repository fixes and Nabu live-site links with separate receipts.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
