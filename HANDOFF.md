# Repository handoff

Last reviewed: 2026-12-27.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `e0308d9db3017b1736547bd52d985ca00f7c1675` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `c3316d9383da0bab666e92b75b70bfacaff8ce1bd4926f110d1cc28a6a7a803c`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Try again

### Implemented scope

- Recover the exact locally committed wording fix ba46c8dcbe7397eed976697ec535fc2f96f9ff5c after repeated workspace startup failures; latest direction continues the explicit authorization to merge the new wording fix.
- Push the committed fix first for custody; retain that intermediate checkpoint without claiming complete documentation or merge readiness.
- Share finite source-only parsing scaffolding while preserving original policy questions; stop conditional natural-time rewrites from bypassing typed unresolved evidence. Native source matches the already-tested commit.
- Preserve PR312 research, old sources/questions/keys/grades, first candidate/overreach, all raw replays and setup failures; publish a separate safe component evidence packet and scoped guide.

### Validation recorded

- Pre-change7methods had14failing subtests. Final8regression methods pass; first overbroad guard failed the noon contrast and remains retained.
- Focused210tests pass after restoring exact public fixture directories. Recovery replay initially had2omitted-fixture errors again; explicit sparse inclusion restores210/210, with both attempts preserved.
- Final630cohort and2600BBqueries: Bunyip274/306 (20positive misses,12frozen literal flags), Cryptid270/280; BB1800exact values/citations and800controls. Audit586scored cohort pairs finds58gained and0lost key matches.
- All12final flags audited as Yes-prefixed exact positive source quotes; frozen failed grades retained. Two conditional-field withholding violations become key matches.
- Committed native component kit extracted and8tests passed. Source maps bind108native Python files toba46; final native source unchanged during replay.

### Limitations and blocked checks

- Known same-operator dependent cases; nested wording and other misses remain. No independent/blind, device, context-controlled or whole-system claim.
- Original isolated-worker and trusted-hostBB regimes differ. Wampus44cases have no recovered semantic key. No score is assigned.
- Sparse local full-documentation/infrastructure qualification may remain blocked; hosted full-checkout and ZIP gates must pass before merge. Native component-kit success is not full archive/browser qualification.
- No deployment, release, new experiment, new expected outcome or broader native expansion is included.

### Next steps

- Verify outer/member/nested packet hashes; regenerate current status and coordination; publish final evidence and a scoped PR.
- Read back public bytes, retain exact pin/hash/UTC receipt, wait for required hosted checks, merge the unchanged approved head and verify main.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
