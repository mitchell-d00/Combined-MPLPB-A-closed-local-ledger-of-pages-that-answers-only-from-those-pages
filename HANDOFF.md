# Repository handoff

Last reviewed: 2026-12-09.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a94deac76153efe215103de02f45f36fe0690f92` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `66f382eb8623fec34fc2641f5669619000fa55e5a9a0e2a9b100f095c31cfb14`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Paper as claim, proof and teaching, from introduction through merge; preserve all original evidence and publish matching paper/history in both repositories.

### Implemented scope

- Bounded status fix283 already merged after13 exact-head checks; native file hashes and merged-tree identity verified.
- Publish original paper, structured empirical revision, exact initial prompt, both original operator ZIPs, original wheel, guided and sandbox results, source pins and offline replays in papers/history in both repositories.

### Validation recorded

- First cold report recovered3/3 selected histories with resolving D/F/S pins; later coached diagnosis and repair retained separately.
- Sandbox20/20;103 focused checks;900 positives,200 withholds,900 exact field/value checks; first missing-fixture setup error preserved.
- Original published-wheel replay matches all six CLI outcomes and900/200 known packet.
- Integrated head462f5739c81073efea1ab458b9adf88144220aa3 passed13 checks; full Python2022 tests reportedOK with1skip. Merge c1ea47d632a667f9ba5a3ecef4e7df96f80bc31f matches tested tree.
- Final PDF rendered identically twice; paper packet manifest, nested archives and saved results verified.

### Limitations and blocked checks

- One model worked case with human-directed continuations; no general usability/causal advantage or unseen semantic claim.
- Pages deployment is a separate receipt; all existing held experiments and failures remain.
- No changes to other open repair/maintenance PRs; #160/#163/#237 remain open.

### Next steps

- Publish and read back matching paper/history packets in both repositories.
- Run applicable exact-head checks and complete the requested artifact publication.
- Give Mitchell the PDF for PhilArchive/Academia.edu; external archive submission remains his action.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
