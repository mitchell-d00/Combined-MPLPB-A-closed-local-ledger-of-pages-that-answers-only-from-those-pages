# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `34a182b075a767a1612ee4e18c28d716d5f08d42` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `edcb6949572540040df0f0a99da4d233c33b01d483ea59f76c8b10e52ea6089c`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s spin Betty to fix those issues Billy noticed and find a broader fix. Call the series Sweeps like in tv. Appointments would be good too. And resedulings replanning. Xaman Ek as a map to it

### Implemented scope

- [Al Note 0055](handoff/al-notes/0055-sweeps-relation-phrase-map.md) starts Sweeps with a bounded visitor-entry repair and introduces Xaman Ek, the proposed synonym map covering schedules, dates, addresses, appointments, and changes to plans.

### Validation recorded

- Read the existing synonym graph, exact-field aliases and ordinary question frames. Probed park, broadcast, presents and TV questions on the published CLI and retained their first diagnostics separately from Billy’s 7/8.

### Limitations and blocked checks

- The additional probes used inspected synthetic records. Sweeps implementation, independent transfer and appointment evaluation remain NOT_RUN.

### Next steps

- Betty freezes one visitor-entry packet for Sweeps-01. Record the broader relations and close contrasts in a separate phrase-map comparison. Keep the original Outside result at its own pin.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
