# Repository handoff

Last reviewed: 2026-12-23.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `672beb745384f458a55e5c98d8999527144d18f6` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `49a8c9d5204ad449a6ac9825b0da8361843c576939041a32ec3101702bda025d`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Smoketest these as a user both are stalling on load

### Implemented scope

- Component startup smoke of the two explicitly requested live apps. No whole-system score, new model study or independent-human claim.
- Improve standalone failure feedback, unique storage probe isolation, safe reload retry, initialization deadline and worker-before-lock cleanup. Preserve durable storage, one-writer, source and integrity gates.
- OneOwner is changed separately at its own pinned engine/product boundary. Supplied private screenshots/browser state are not published.

### Validation recorded

- Both live apps opened separately in shared Chrome. Concurrent opening hit the expected same-origin writer guard. OneOwner source inspection and strict Ask responded after the other tab closed. Exact iPad denial cause is not established.
- Real isolated Chromium candidates preserve a pre-existing storage marker, refuse denied/full preflight without starting workers, retry into the actual native runtime after access returns, refuse a second writer and recover after its tab closes. Baseline screens and candidate results retained separately.
- Node transport controls pass including existing ordering/integrity/fail-stop probes and new denial/quota/deadline/lock-release controls. No volatile save fallback.
- Separate OneOwner 14 Python tests, eight Node test files, five native overlay checks and existing24-check current-product journey passed locally. These do not substitute for hosted release qualification.
- First hosted infrastructure/regression checks at672beb745384f458a55e5c98d8999527144d18f6 found HANDOFF.md reviewed2026-12-23 but its catalog entry still said2026-12-21. Corrected that review entry; runtime code and the first published packet remain unchanged. First CI log retained.

### Limitations and blocked checks

- No physical iPad or WebKit qualification. Browser storage policy/quota cannot be inferred from a screenshot or changed remotely without the operator.
- Sparse local full documentation/fixture checks remain limited by unchanged omitted history; exact-head hosted full-checkout/archive checks qualify the candidate separately.
- Some first setup attempts found missing sparse assets, sandbox socket restrictions, stale tracking refs and an edited older engine checkout. Those states were preserved; current public source pins and a clean isolated immutable engine were used. No user workspace or browser data was cleared.

### Next steps

- Verify the published scoped packet and exact-head hosted checks, then merge the two separate fixes under existing authorization.
- Wait for each independent Pages deployment; compare actual live bytes and smoke-test user flows. Do not describe the exact iPad fault as reproduced or fixed without its evidence.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
