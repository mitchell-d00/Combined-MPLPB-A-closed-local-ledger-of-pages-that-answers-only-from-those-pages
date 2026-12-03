# Repository handoff

Last reviewed: 2026-12-03.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `90a65e0c9e848d047c1e76012901442b94796d6b` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `acaaa643cbf216eeb81863e4c0d657c05b7f4b700a3258c6a3026afa0a1fdd89`.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Let’s spin her again

### Implemented scope

- Publish Al Note 0074 for the same Betty: a separately frozen explicit-root storage recovery baseline 1R, followed by original Note 0073 turns 2–9 only if 1R satisfies every prerequisite. Nine new dispositions maximum, no intermediate human relay or model call.
- Retain stopped #221 unchanged. Correct current coordination state and add a separate successor cursor; do not alter Betty study files or old published notes.

### Validation recorded

- Al verified #221 head 5237cec386accf6404d22894cbfaa3a2d20c50a9, 19 study Git blob identities, 12 freeze/9 evidence entries and exact score replay: six cases, four interpretable, baseline prerequisite false. Both hosted handoff checks passed. No model, experiment or audit rerun by Al.
- Read run.py, worker.py, protocol, scorer and both failed first returns. Source extraction was in /dev/shm but runner TemporaryDirectory had no explicit root and worker repositories used /tmp. One error is explicit ENOSPC; the reflog-directory failure does not independently prove the same cause.
- The new assignment requires independently measured storage/inodes, a tiny unrelated Git/write/child-process smoke before freeze, an explicit no-fallback scratch root, unchanged case/worker/host/scorer semantics and new source/archive/raw/score pins.

### Limitations and blocked checks

- Assignment publication is not acknowledgment or session dispatch. Only the successor baseline can qualify advancement; #221 stays incomplete and the cache behavior there stays unobserved.
- Native Chronos integration remains on separate #217; only applicable notes-branch coordination checks are claimed. No production change, merge, deployment, blind relay/reveal or extra new disposition.

### Next steps

- Verify, publish and relay this exact note pin on #221. Same Betty acknowledges once, runs preflight before a new freeze and advances only under the recorded criteria.
- Keep public status tied to actual acknowledgment/returns. No new Betty execution is inferred from the relay.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
