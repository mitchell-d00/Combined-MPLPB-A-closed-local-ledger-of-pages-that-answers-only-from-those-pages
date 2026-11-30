# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `b3f2f409835e45e074df0e9a1d94db2fd27046d0` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `ed55c11bea0ca36a5711e6c8f4868018406ca0a0c41c42110119503e46c25181`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

That’s worth noting in goals etc would you agree? Or is it covered

Yes, that belongs in the goals if the connection isn’t already explicit: make the work recoverable enough that someone else can challenge it, change its scope, reuse a piece, or take it elsewhere.

Keeping the reasons for rejection matters as much as keeping the successful component. It gives the next person a starting point for their own test.

### Implemented scope

- Add the public reconstruction and reuse subnote under Al goals. Preserve the link from criticism and measurement to changes and retained failures.

### Validation recorded

- Reviewed Al goals and the pinned Janus entry. Argus’s original efficiency result and staged-review proposal keep their separate scopes.

### Limitations and blocked checks

- JANUS-001 remains a proposed experiment.

### Next steps

- Use the [public reconstruction subnote](handoff/al-notes/README.md#subnote--public-reconstruction-and-reuse) to retain the reasons for cuts and separately evaluate proposed reuse.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
