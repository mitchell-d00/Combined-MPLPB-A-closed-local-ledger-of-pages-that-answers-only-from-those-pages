# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `0a3630115409dd4832eef5b80babdd1ac1ebc605` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `57ae048360eb8c4244b6396b191a969d04a522ec1e93b68e265d55cad35616c2`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Give Betty her next spin

### Implemented scope

- Publish Al Note 0067: one fresh ready/missing model pair on #210’s unchanged bound host, using a prospectively frozen evidence-state criterion. Two first attempts and one draft disposition; no runtime repair or retry.
- Update the Imp repository card to authorized/awaiting acknowledgment. Refresh Nabu’s separately published public snapshot to that state; do not infer that Betty is working or that a result exists. Sites source/deployment records retain that publication separately.

### Validation recorded

- Rechecked latest-created PRs including all states: #210 remains the latest, at de2aa7524a577db0c8da0791f54eed63729b8100. Its published report matches the previously checked 12/12 primary plus 3/3 deterministic result.
- Read the exact bound/terminal hosts, #209 guarded integration runner, retained cold prompt, budgets and runtime pins before selecting the next model test. Earlier #210 review verified 28 new and 106 prior hash entries and the new score byte for byte; no inference rerun.
- Documentation audit passed for 1,509 documents and 68 indexed evaluation families; historical measurements were not rerun.
- Gremlin refresh and freshness check passed on 77,639 tracked paths.

### Limitations and blocked checks

- The new fresh model pair is NOT_RUN. Same-operator preparation/scoring and host-authored findings retain their limits; no independent semantic evaluation or causal/comparative claim.
- #209 remains 1/2 under its original frozen scorer. No previous report, raw return, scorer or archive hash changes.
- Coordination documentation only in this checkout; no MPLPB runtime change, merge, deployment, blind reveal or full runtime release suite.

### Next steps

- Mitchell relays note 0067 at its publication pin; Betty acknowledges it and freezes the complete packet, criterion, runtime inputs and contracts before two first model attempts.
- Betty publishes one draft first result or technical blocker, with raw evidence, score reproduction and exact hosted-check state, then stops for Al/Mitchell review.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
