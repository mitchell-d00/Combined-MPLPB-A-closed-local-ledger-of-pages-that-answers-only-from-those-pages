# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `ee2eccae668a10dff71c14f17e7b04f8a057ff88` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `aac3d585bb5cebe7090e7f108e98824de674820c3ac98362baeb0c24276b8476`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Measure where Argus spent time first, then test Concordance for witness discovery. Freeze separate comparison and preserve #147 and its held packet.

### Implemented scope

- [Concordance Betty Note](evaluation/archival-inspection/concordance-01/BETTY_NOTE.md).
- [Concordance-01 results](evaluation/archival-inspection/concordance-01/RESULTS.md).

### Validation recorded

- Argus timing reproduced and split into phases. Final recheck dominates the warm route. Froze public synthetic cases, matched budgets, the independent key, and local held commitments before implementing navigation.
- Development discovery 7/11 to 11/11 on equal reads; 82 shared and 23 synthetic native safety controls held. Added separate consumed navigation proof timing.
- After candidate archive and GitHub readback, held discovery moved 2/5 to 5/5 on six reads. Native parity held. Recorded appendix timing separately from discovery. All first public results and held digests retained.

### Limitations and blocked checks

- Lab only. #147 stays unmerged with its fresh packet NOT_RUN. Production and reader packages remain unchanged.

### Next steps

- No release change. The bounded lab run is complete. Preserve the released flat census and untouched Argus fresh packet.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
