# Repository handoff

Last reviewed: 2026-12-08.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `fc9af4379211a14ec1614a3b6f7f52981cce831b` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `15f0b35f3f6e38df80a05068a491c9e9b53b1c42e3dbb9db683993c1d76b8f27`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, then use [Charon](docs/CHARON.md) to find the applicable Betty report. An explicit task or PR takes precedence. Leave selection open when several tracks fit. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Run Betty — bounded-followups-01 / Note 0087

PR URL: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/274
ZIP URL: https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/e35135f2ec69546aedbcfd84d16724188767a0f8/handoff/al-notes/packets/0087/bounded-followups-01-assignment.zip
Full commit: e35135f2ec69546aedbcfd84d16724188767a0f8
ZIP path: handoff/al-notes/packets/0087/bounded-followups-01-assignment.zip
Expected SHA-256: 35dfa936c80da69a6a6772f8dd9e1e4e9d7931b226a77d7c68472163c33fa94e
Product base: e6c9ab9d1813741a819e48c877549ffe3c8d5d44

Verify the packet, CRC, inventory, member hashes and all 14 source pins.
Read NOTE-0087.md and HANDOFF-CONTRACT.md; acknowledge the exact note pin.

Continue draft #274 on branch al/0087-bounded-followups.
Do not open a duplicate PR.

Implement bounded factual follow-ups within one selected collection and
session, carrying only one verified subject and field. Show the expanded
question and obtain fresh native evidence. Context is never evidence.

Example: “When does Riverside Museum open?” followed by “And on Sundays?”
requires an explicit Sunday field. Missing support, ambiguity, stale
sources or collection/profile changes must not produce a guessed answer.

Freeze the prospective interpretation/context/reset policy, baseline and
separate visible same-operator fresh batch before runtime edits. Preserve
first outcomes and separate corrections. Test the real host/API route,
session isolation and source/context changes before final delivery.

Preserve existing chat, stateless Ask, CLI/JSON/exit codes and native
verification. No model calls, yes/no or comparison feature, unrestricted
prose, durable memory or multi-collection inference.

Use Mitchell’s configured Git identity. Keep Bear active and all holds.
Publish and verify your evidence ZIP; return exact-head CI and results
to Al. Stop on required-check failure or technical blocker.
No merge, release, deployment or next feature.

### Implemented scope

- Retain one verified subject and opening or closing field for the next chat turn in the actual explicitly selected session, collection and profile.
- Expand only the declared Sunday forms. Use fresh raw and expanded policy, native explicit field proof and final delivery checks.
- Expose expansion and interpretation metadata in chat. Clear on scope changes, another turn, reset, resume and host restarts.

### Validation recorded

- Verified the assignment archive, all five member hashes and all fourteen source pins against corrected main and the assigned draft.
- Froze policy and cases at 5e81968496f13de556b668347ba11c553faeebdf. Executed the unchanged host baseline and retained its first outcomes and citation-grader correction.
- First development implementation passed 7/7 development and preservation cases, 26/26 visible same-operator cases, and separate HTTP source, anchor, session, restart, forgery and browser-scope controls.
- Corrected the Chromium locator after preserving its first setup failure. Desktop Chromium then showed the expansion and exact field, cleared context on a profile change, and passed the actual JavaScript API route.
- Committed runtime fc9af4379211a14ec1614a3b6f7f52981cce831b passed 7/7 development, 26/26 exposed same-operator cases, six session and source mutation boundaries, 215 regressions and fifteen byte-and-exit CLI comparisons.
- Verified scoped extracted sources before and after testing. Chromium and actual JavaScript API/bridge passed. The separate browser transport contrast admitted two verified independent host sessions and made zero remote requests.

### Limitations and blocked checks

- The visible wording batch is exposed development evidence. Independent user, Outside, BOA and onboarding remain NOT_RUN.
- No change to stateless Ask, CLI runtime, or native proof code. No models, additional weekdays, yes/no or comparisons, unrestricted prose, durable memory or multi-collection inference.
- Keep Bear and all existing holds. No merge, release, deployment or follow-on task.

### Next steps

- Publish on existing #274, verify returned bytes and report the fresh exact-head required checks to Al with all source pins.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
