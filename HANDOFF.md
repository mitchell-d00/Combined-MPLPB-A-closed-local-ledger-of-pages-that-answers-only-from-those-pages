# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `01d06e49aee34ecd18994069199a1b9bfcdec6b1` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `340bce71ed494d5c466330170673abc58484a5c1319b223bc7b3ea557c3a7773`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

New handoff

### Implemented scope

- [Tartarus-01 authorization](evaluation/comparative-tests/tartarus-01/AUTHORIZATION.md)
- [Tartarus-01 protocol](evaluation/comparative-tests/tartarus-01/PROTOCOL.md)
- [First and corrected results](evaluation/comparative-tests/tartarus-01/RESULTS.md)
- [Betty Note and exact resume](evaluation/comparative-tests/tartarus-01/BETTY_NOTE.md)
- [Gremlin lab component](docs/gremlin/MAP.md)
- [Chronos authorization, freeze and outcome](docs/chronos/catalog.json)

### Validation recorded

- Archived candidate 4b2a7f358ea2864576335a8055688414511d5529 recorded 39 infrastructure failures on reply and four matching checks. Preserved the first returns and stored-state observations.
- Archived candidate be0d47e184b6574daf8ffb9353671bcdef7659f8 matched 43/43 frozen checks. Both judge configurations reached reveal. Twenty prohibited-operation controls left state unchanged and the unavailable-store control failed closed.
- Fresh processes verified the exact committed return receipt and the rolled-back score state after two unacknowledged process exits. Only the uncommitted score could be retried.
- Reproduced the passing first-result and trace bytes from the published synthetic release archives.
- Refreshed and verified Gremlin and Chronos. Passed the documentation audit after synchronizing review metadata, nine Gremlin tests and twelve frozen Chronos controls.

### Limitations and blocked checks

- Same-operator synthetic study. The host administrator can override the experiment. Recovery after host loss, independent private custody, independent judges and live #168 transfer remain NOT_RUN.

### Next steps

- Use the Betty Note reproduction command. For actual blind custody, first verify a private destination with distinct identities from a replacement Cloud environment. Keep production dispatch inactive.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
