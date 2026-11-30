# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `6a058d5e9b8db9090f42f7ac911cdd3335bc4d76` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `132fa7eb7875027017cb7939e5710dd3e3d284cf596aaefd7d8baa979dd440aa`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Al sent you can spin

### Implemented scope

- [Tartarus-02 prospective protocol](evaluation/comparative-tests/tartarus-02/PROTOCOL.md)
- [Origin seal](evaluation/comparative-tests/tartarus-02/origin-seal.json)
- [Betty Note for Al](evaluation/comparative-tests/tartarus-02/BETTY_NOTE.md)
- [First replacement restore results](evaluation/comparative-tests/tartarus-02/RESULTS.md)
- [Gremlin applied dependency](docs/gremlin/MAP.md)
- [Chronos checkpoint and hosted result](docs/chronos/catalog.json)

### Validation recorded

- Pinned the original Tartarus-01 base and reused its byte-identical gate and role launcher. The public synthetic fixture and checks were frozen before the origin run.
- The origin stopped with an exact sealed first return. Verified the SQLite image and ZIP bytes locally.
- Hosted GitHub Actions run 46488456666 attempt 1 matched all ten checks. Recovered the exact judge turn, denied duplicate first returns, committed judge and reveal once, and refused both altered files. Confirmed the original Codex Cloud state and image bytes are intact.
- Downloaded the original workflow artifact through the GitHub connector after the CLI redirect was denied. Its digest and both internal checksums matched.

### Limitations and blocked checks

- Tartarus-02 restored publicly redistributable dummy data on a newly provisioned GitHub-hosted VM. Codex-to-Codex recovery, private role-account custody, independent judging and the real #168 packet remain NOT_RUN.

### Next steps

- Verify Tartarus-02 public readback, then check the Tartarus-03 destination and separately scoped credentials before using any dummy archives.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
