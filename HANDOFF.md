# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `a8d1ff86ddd8a87805fd7a8fd9f2c41668f3dd1d` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `0e32e82414eb6913012ac3d7e102fa330b82fd20c37e65b7abca736a58001e96`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Billy also is outside use note that too. Recruitment of Billy was DM I don’t know them

### Implemented scope

- [Al Note 0054](handoff/al-notes/0054-billy-outside-shamash-cli.md) records Billy’s Outside use of the released CLI, Mitchell’s account of the DM recruitment, and the preserved first score.

### Validation recorded

- Reproduced all eight outcomes and 61 reader-module digests from a fresh install of the published native ZIP. The extra admission contrast isolates the unsupported wording with explicit eligible admission evidence present.

### Limitations and blocked checks

- The first report covers eight questions on three synthetic documents. The preparation and recruitment context is reported. The replay recreated the ledger and verified the recorded CLI behavior.

### Next steps

- Use the Outside result and admission contrast as pinned inputs when selecting a follow-up Shamash wording repair. Keep Billy’s first 7/8 under his original rubric.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
