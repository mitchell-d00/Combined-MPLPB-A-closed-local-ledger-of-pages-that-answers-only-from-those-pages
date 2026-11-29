# Repository handoff

Last reviewed: 2026-11-29.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `45e0b3966b2ce7f65bf43404709e7112ed4179cc` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `13a5016f77a2918922b24c44e401379233c17bda7f6cf3409e18c5bc497f2322`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Give her her next spin.

Imo     Record Pantheon as shipped and Argus as a recoverable, unmerged experiment that missed its efficiency gate.
* Inspect where Argus spent its time before proposing another optimization.
* Reconcile note 0028’s Concordance proposal with these results. Its witness-discovery benefit needs its own comparison; it cannot inherit a speed claim from Argus.
* Keep fresh NOT_RUN; the prerequisite failed, so opening it would add no qualifying release evidence.

### Implemented scope

- Al Note 0029 records the shipped Pantheon-03 runtime and recoverable, unmerged Argus-01 checkpoint. It calls for timing diagnosis before further optimization and a separate Concordance witness-discovery comparison.

### Validation recorded

- Verified main 024f22fb, PR #146’s merge, PR #147’s open draft head a4613fc4, the results, and the timer and source-recheck paths in the pinned code.

### Limitations and blocked checks

- Retained Argus warm timings are combined. Phase costs and Concordance witness-discovery benefit remain unmeasured. Argus-01 fresh stays NOT_RUN after its efficiency gate failed.

### Next steps

- Betty measures native phases in a separate diagnostic and freezes a matched Concordance discovery run.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
