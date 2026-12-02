# Repository handoff

Last reviewed: 2026-12-02.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `bde0221e75423f16ddcf426c5b80e079ade58bd1` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `2bad405cbe930c5025c3769868ebe961b63d87d539a75d589b79ffdd2b36dc29`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Ok let’s get Betty spinning she’s finished

### Implemented scope

- Publish Al Note 0063 reviewing draft PRs #200–#203 at their exact heads, with the completed four-test sprint’s original grades retained.
- Assign Betty three sequential lab studies: evidence-bound terminal projection and closure, two consumed model integration trials, and fresh transfer. Each ends in a separate draft PR; no merge, deployment or new three-way comparison.

### Validation recorded

- Verified all 189 listed hashes across nine study freeze/candidate/evidence inventories, and reproduced all four archived scores byte for byte with no inference or action execution.
- Matched raw responses to recorded actions and final proposals for all six model sessions. All three ready-session audit files match their retained audit-event hash and readback content.
- Read the gate, recovery host, progress runner, prompts and scorers. Existing first_checked_action_s selects the first verified read, not the audit; historical fields and grades remain unchanged.
- Documentation audit passed for 1,504 documents and 68 indexed evaluation families. Historical metrics were not rerun.
- Gremlin refresh and freshness check passed on 77,634 tracked paths.

### Limitations and blocked checks

- The prior study outcomes remain 6/6 deterministic admission, 0/4 full progress contracts, 3/3 process-boundary recovery and 0/2 full transfer contracts. Their ready audits and missing-task no-write outcomes are reported separately.
- Al changed coordination documents only. New terminal-state runtime work and the three follow-up tests are NOT_RUN. System-generated reporting/closure cannot establish improved model judgment or independent semantic evaluation.

### Next steps

- Betty acknowledges Al Note 0063 at its exact published commit, recovers #203 and her applied state, and executes the three bounded tests with separate freezes, first results, draft PRs and remote readback. Stop after three dispositions; retain blockers without retry or silent policy changes.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
