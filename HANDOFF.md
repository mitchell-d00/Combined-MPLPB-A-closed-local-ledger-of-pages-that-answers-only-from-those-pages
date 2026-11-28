# Repository handoff

Last reviewed: 2026-11-28.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `2c44aa61b6a897a1c294f382e1d1e1289aabc076` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `a995303ac7ac9813613c962498540e25db7f94a9117426950b72c5d305488faa`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

On a separate branch, freeze and trace the 15 original FRUS location and header misses alongside matched successful and false-premise controls. For each miss, record where it first stops: question recognition, extraction or indexing, retrieval within budget, native proof, or citation and output. Compare normal runs with a separate supplied-evidence diagnostic where useful. Preserve both Ariadne relationship gains and their withdrawal controls. Keep ranking and reader rules unchanged, leave held fresh sealed, and stop with one justified repair proposal or a precise blocker.

### Implemented scope

- Note 0016 at da23c94a. Separate evidence branch from released PR #136 and Chronos lab. No reader or ranking edits.

### Validation recorded

- 28 normal executions and 23 supplied verifier executions. All 15 misses reached the literal proposer within budget but spanned two statement units. All 15 supplied witnesses certified independently of normal scores. Five known exact citations, three false-premise controls and five relationship protections passed. Zero execution failures or unsupported completions.

### Limitations and blocked checks

- Consumed same-operator diagnostic. Original 77 grades and sealed fresh remain unchanged. Independent review, onboarding and native OOCC remain NOT_RUN.

### Next steps

- Stop at the documented proposal. Revisit only on authorization and a separate prospective freeze. The normal 15 misses still stand. Production dispatch remains inactive.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
