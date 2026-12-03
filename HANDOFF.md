# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `0d35aab49c04db3660c7fd40db332ad57ee7b3b8` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `f201544d57237101eb527db24bfa86fe0ae7fb52796e4bf6006319d84e63ff41`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Note the two Mitchell to Betty spins as an Outside ran by M

### Implemented scope

- Add the [M-directed Outside coordination note](handoff/M_OUTSIDE_BETTY_TURNS.md) and link it from M_CONTINUITY.md.
- Record the Turn 8 successor that Betty acknowledged and returned, and the Turn 9 prompt Mitchell requested for direct relay.

### Validation recorded

- Outside previously verified the two #231 inventories and reproduced the partial readback byte for byte.
- Read back #232’s pinned handoff and 10/10 result, observed two passing hosted handoff checks, and reviewed the original Turn 9 contract.

### Limitations and blocked checks

- The note records roles and evidence. At the time of the relay preparation, the public record had no Turn 9 acknowledgment or first result.

### Next steps

- Recover the latest applied Betty report to check the actual Turn 9 disposition.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
