# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `292e643b7dc1428fb25ed9fa46847205872c195e` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `8b3b8f04bdd950ed1dcd04338f92b6aff58700ec1589d7673875e1cceab2b4d3`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Report?

User supplied five product recommendations and mplpb-conversation-prototype.zip with reported35/36 and20/23 scores.

### Implemented scope

- Review finished9B in#267 and reproduce supplied conversation prototype without integrating it.
- Retain original attachment, exact replay results, fresh withdrawn-page false-ambiguity diagnostic and recommendations assessment.

### Validation recorded

- 9B outer ZIP/CRC/inventory/58 hashes; saved-evidence verifier and four runtime pins pass; final head13/13CI success.
- Prototype32-member ZIP verified and supplied result rows reproduced exactly against main292e643 on Python3.12.14.
- Fresh alias collision guard passes; withdrawn conflict page yields incorrect wrapperAMBIGUOUS despite native refusal for withdrawn candidate.

### Limitations and blocked checks

- No prototype integration, general conversation support, new independent evaluation, public package publication or Python3.8 execution.
- Original9B22/24 retained separately from25/25 retest; original Journey9/10 and other holds unchanged.

### Next steps

- Mitchell selects separate bounded conversation or README/status cleanup job.
- No evidence/history migration, release, merge, Journey10 or held-study change under this review.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
