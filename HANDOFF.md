# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `4dda3edc8c7c31b1570316e5ecec6103eff2c397` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `139faf9dff5817dcf1c73c92e2afb64f5be67f798cdb18b9bfd98912c790eb66`.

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

Map this full technique so we can do it again make al and co aware I do authorize

I authorize revealing the Phrase Eye · Stop at Support mode mapping for PR #187 and recording the results for Al.

### Implemented scope

- [Phrase Eye · Stop at Support](evaluation/sweeps/phrase-eye-stop-at-support/BETTY_NOTE.md) is a separate lab with four new synthetic cases, a metered review gateway and private role-separated commitments.
- Prior PR #186 fresh review records the maintainer's supplied locked summary as a consumed result. The scripted checkpoint and original grades retain their scope.
- The Tartarus supplement reuses the existing TurnGate for one local endpoint per reviewer and a separate judge endpoint. It preserves all experiment commitments.
- [Repeat a blind review with Tartarus](docs/TARTARUS_BLIND_REVIEW.md) maps freeze, dummy preflight, subject seals, neutral judging, recovery, and authorized relay and reveal for Al and the team.
- [First revealed results](evaluation/sweeps/phrase-eye-stop-at-support/RESULTS.md) preserve the original grades and freeze while publishing the neutral mode mapping and aggregate for Al.

### Validation recorded

- Verified main c362f5cb3d6385d2008b8abbf38b29a77e1cc7b6 and PR #186 head 03a4e4f3ddb75eafaad16446525bd795bb489527. Frozen deck, key, rubric and assignments were hashed before reviews.
- Separate fresh Tartarus dummy subject and judge sessions claimed verified archives, submitted directly and recovered their receipts. The default sandbox EPERM was retained; approved local socket access resolved it.
- All four fresh reviewer sessions sealed all sixteen first returns and read back their receipts. A neutral judge archive was verified by ZIP readback.
- The judge authored the score in a separate chat. Mitchell authorized Betty to relay the exact preserved score on the original host. Verified the file digest, judge/run ID and all 32 Boolean fields, then confirmed the version 3 seal with a fresh client.
- Explicitly authorized reveal recorded at Tartarus version 4. Exact score, assignment, neutral returns and read logs verify. The private-custody scorer reproduced the public-safe result byte for byte.
- Frozen gate missed. Traces alone 7/8 judgments, one link 8/8. Both arms 8/8 exact citation sets, zero premature stops and extra citations, 12 total reads, and eight decisive-read ties.

### Limitations and blocked checks

- The prior private #186 returns were unavailable here. The prior locked summary was recorded without a rerun or reconstruction.
- Role separation is cooperative within the same Cloud environment. Direct cross-workspace access remains unverified. The authorized reveal publishes the neutral mode mapping and aggregate. Raw returns, the score file, judge key and read logs stay in private custody.
- The separate judge workspace lacked the original transport. Direct cross-workspace submission was blocked. The actual score seal used a maintainer-authorized relay on the original host.

### Next steps

- Al can review the pinned draft result. The released reader and the previous #186 results retain their separate scope.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
