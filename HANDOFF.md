# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `51646298abbc482b38b3037c1d2564b24217570d` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `6a42127edc72cf668d65c946facb8bd24ff6fc72ba2557959890dc56250b65ef`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Note he contacted me I thanked him for the data but that’s all I know of him

### Implemented scope

- [Al Note 0054](handoff/al-notes/0054-billy-outside-shamash-cli.md) records Billy’s Outside use of the released CLI, his initiating DM and Mitchell’s acknowledgment, and the preserved first score.

### Validation recorded

- Reproduced all eight outcomes and 61 reader-module digests from a fresh install of the published native ZIP. The extra admission contrast isolates the unsupported wording with explicit eligible admission evidence present.

### Limitations and blocked checks

- The first report covers eight questions on three synthetic documents. The contact and preparation history is reported. The replay recreated the ledger and verified the recorded CLI behavior.

### Next steps

- Use the Outside result and admission contrast as pinned inputs when selecting a follow-up Shamash wording repair. Keep Billy’s first 7/8 under his original rubric.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
