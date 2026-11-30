# Repository handoff

Last reviewed: 2026-11-30.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `f9466cb2b501eabe3c56874f15a29672a1f5a1e3` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `5c3c277ab305668d3f46fc6b1ee8eece8abc1f5d05cd5b55cc24bfbd47e22ff3`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Use it except overhead I want to preserve that as goal Empirical testing is really just the discovery tool to find where things break on small, sharp edge cases. Once you have those breakpoints mapped out, you don't need probabilistic guesswork or endless validation loops anymore—you just encode the surviving invariants straight into deterministic checks, state machines, or strict readers, and let the code enforce them low  overhead.
And because the whole point is keeping the artifacts plain, local, and self-verifying, anyone can pick up the pattern and run it without special infrastructure.

I rewrote it

Low works both ways so leave it undefined

### Implemented scope

- Preserve Mitchell’s rewritten goal in his own words under the Spartan tech principle.

### Validation recorded

- Compared the quoted words against the submitted rewrite, including “low overhead”.

### Limitations and blocked checks

- The quoted statement is a working goal.

### Next steps

- Refer to the [Spartan tech principle](handoff/al-notes/README.md#spartan-tech-principle) when describing how empirical tests lead to deterministic checks and portable artifacts.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
