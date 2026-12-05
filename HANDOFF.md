# Repository handoff

Last reviewed: 2026-12-05.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `4483fbac91a28e4882484c9fece6f6e6a30a3041` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `4a5fb7d323a017f13c6adf88f3b77cc2aae15f0fe652a5f173f3eeb2415e2873`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Search web back it up with repos and time stamps make an arc package in b test and mplpb
Public mplpb test 001 & 002 search it
Use my google scholar
My medium is early stuff too and Phil
My arc and even the arc everything I do is the method it’s just how I think and 2024 - today I’m formalizing it and empirically grounding it
Just as mplpb is a microcosm of it in code

### Implemented scope

- Publish an identical, source-linked 2024–2026 research arc package in Combined MPLPB and B-Tests, with papers/source snapshots, dates, claims, bibliography and offline verification.
- Make the continuing engineering method explicit: retained evidence, conditional outcomes, seam tests, diagnostic failures, self-application and test plus regression; separate prompt requests from bounded code mediation.
- Preserve all historical papers, grades and custody. Keep source/date discrepancies and unsuccessful preparation attempts visible.

### Validation recorded

- Fresh outer ZIP extraction passed CRC, all 57 manifest file hashes and 388 member hashes across 12 retained source archives.
- Offline parser replay matched all 193 captured Scholar entries; the complete public account inventory contained 53 repositories. Linked 34 sources and 32 dated events; reviewed 15 claim dispositions.
- Negative byte-change control rejected the modified README. All 12 native source archives remain byte-identical to those in the retained failed first package.

### Limitations and blocked checks

- Selected dated witnesses and source audit; not independent scientific replication, a day-by-day activity log or proof of one universally gated runtime.
- Several original archive downloads and direct Medium retrievals returned 403. Accessible metadata, public text compilations and captured source roles are distinguished.
- No new model, physics or held-study trials; no old grade changes. Hosted CI and remote readback are separate publication checks.

### Next steps

- Run documentation, handoff, Gremlin, Chronos and repository checks; publish matching draft PRs and verify the remote ZIP at each full commit.
- Return exact-head hosted conclusions and the pinned next-review prompt. Merge, release and deployment remain separate decisions.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
