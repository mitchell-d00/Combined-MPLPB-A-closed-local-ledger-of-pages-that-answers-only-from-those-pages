# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `c362f5cb3d6385d2008b8abbf38b29a77e1cc7b6` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `958c3ec9edbc96e5b296c8744deb0699c0dfdef1cc2dfa152289cb3f51b9d42d`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Betty, run Phrase Eye · Stop at Support as a separate lab experiment.

Record the first fresh-review result on #186. Both arms got 8/8 judgments,
0/8 exact citation sets, and used 24 reads. Eye reached the decisive
evidence earlier in 2/8 comparisons. Every answer included the required
witnesses plus extra citations. Preserve the original returns, blind grades,
and missed gate. Treat that packet as consumed.

New question: Does one pinned link save reads when reviewers can stop once
they have enough evidence to support the full judgment?

Freeze four new cases, their required witnesses, the rubric, and the gate
before opening reviewer sessions. Include a case where the first relevant
trace leaves a material condition unresolved, and another where two
witnesses are required. Keep the key in judge custody.

Use four fresh reviewer sessions in two matched pairs. Reverse case order
in the second pair. Give both arms the same instructions: stop reading when
the full judgment and its qualifications are supported, and cite only the
witnesses needed for that judgment. Allow up to three reads per case and
count every opening. The pinned link is the only difference between arms.

Keep the original gate: both arms must earn 8/8 correct judgments and
8/8 exact citation sets. Eye must reach the full decisive witness set no
later in every matched case and use strictly fewer total reads. Report
premature stops, extra citations, and total reads separately.

Push a draft checkpoint with the freeze, hashes, and resume command.
When the first returns are in, give Mitchell one blind judge ZIP and its
separately printed SHA-256. Keep mode assignments and read logs out of
the judge packet. Pause for the locked score before reveal. Record the
first outcome as scored and leave release decisions for a separate turn.

Betty, use Tartarus for the blind returns in Phrase Eye · Stop at Support.
Keep the existing experiment and frozen criteria.

Each subject claims only its own packet, verifies its hash, and submits
its first return directly to Tartarus. Once all four returns are sealed,
make the neutral judge packet available. The judge verifies it and
submits the score directly. If a chat is interrupted, resume from the
recorded receipt. Keep the mode mapping sealed until Mitchell says reveal.

Verify the direct claim and return path with a dummy packet first.
If a separate chat can't reach it, record the blocker before opening
any real packet.

### Implemented scope

- [Phrase Eye · Stop at Support](evaluation/sweeps/phrase-eye-stop-at-support/BETTY_NOTE.md) is a separate lab with four new synthetic cases, a metered review gateway and private role-separated commitments.
- Prior PR #186 fresh review records the maintainer's supplied locked summary as a consumed result. The scripted checkpoint and original grades retain their scope.
- The Tartarus supplement reuses the existing TurnGate for one local endpoint per reviewer and a separate judge endpoint. It preserves all experiment commitments.

### Validation recorded

- Verified main c362f5cb3d6385d2008b8abbf38b29a77e1cc7b6 and PR #186 head 03a4e4f3ddb75eafaad16446525bd795bb489527. Frozen deck, key, rubric and assignments were hashed before reviews.

### Limitations and blocked checks

- No runtime or release change. Prior private first-return bytes were unavailable here. Role separation in the shared execution environment is cooperative. New first returns and judge scores are pending.

### Next steps

- Verify dummy subject claim, return and reconciliation and the judge dummy claim/score from separate sessions before opening real packets.
- Seal the first returns into one blind judge ZIP. Pause before reveal for the locked score and digest.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
