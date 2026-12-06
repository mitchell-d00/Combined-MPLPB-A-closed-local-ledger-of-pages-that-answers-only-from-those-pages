# Repository handoff

Last reviewed: 2026-12-06.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `c54bb1d190d4103c9c6e1dc682cae3470db7f9e1` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `96200a76735bfe8deaf30e22aee3e03c39cc85771ca90eb104df49662c647530`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Yeah I’m building a cohesive doc in Nabu so it becomes a modular product catalog for the system and users Nabu can help users construct the tools they need or select from my growing catalog of modules

### Implemented scope

- Make the approved public description explicit under Combined MPLPB / Nabu in README, current guides and discovery metadata.
- Document local ledger/evidence continuity, modular Nabu discovery and separately adoptable deterministic calculator with pinned public sources and runtime conditions.
- Retain the exact approved conditional-success principle, six research goals, original snapshot and all historical papers/results.
- Clarify Nabu as a cohesive modular product catalog and guide from user needs to module selection, combination and construction planning.

### Validation recorded

- Read the pinned calculator README/API/testing and HTML; no external script-src references and both API/CAS markers present. Captured public Nabu catalog points to the same calculator commit.
- Shared public-description/overview/JSON files and snapshot match across MPLPB/B-Tests; publication checks and remote readback follow.
- Existing JavaScript API regression first hit sandbox child-process EPERM/empty stdout; the original failure is retained and an unsandboxed run is recorded separately.

### Limitations and blocked checks

- Static/source documentation checks do not rerun calculator/browser/model benchmarks or establish whole-system truth.
- Existing API globals, package/repository identities and held-study states remain; no merge, release or Site deployment claimed.

### Next steps

- Validate affected metadata/docs, update the two existing documentation drafts and verify exact published snapshots.
- Report actual exact-head CI separately from prior heads and historical results.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
