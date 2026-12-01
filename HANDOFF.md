# Repository handoff

Last reviewed: 2026-12-01.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `bb1146d308b1438dd6c778ade1dd2e8255e01f65` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `119993549d88377c29ac6fba25bacbb2aefd1970cabcd8e345610e55addb3e67`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Update nabu and co as last thing for the day

### Implemented scope

- [Phrase Eye · Stop at Support](evaluation/sweeps/phrase-eye-stop-at-support/BETTY_NOTE.md) is a separate lab with four new synthetic cases, a metered review gateway and private role-separated commitments.
- Prior PR #186 fresh review records the maintainer's supplied locked summary as a consumed result. The scripted checkpoint and original grades retain their scope.
- The Tartarus supplement reuses the existing TurnGate for one local endpoint per reviewer and a separate judge endpoint. It preserves all experiment commitments.
- [Blind Tartarus](docs/TARTARUS_BLIND_REVIEW.md) maps freeze, dummy preflight, subject seals, neutral judging, recovery, and authorized relay and reveal for Al and the team.
- [First revealed results](evaluation/sweeps/phrase-eye-stop-at-support/RESULTS.md) preserve the original grades and freeze while publishing the neutral mode mapping and aggregate for Al.
- [Two-ZIP method](docs/TARTARUS_BLIND_REVIEW.md#two-zip-method) documents one blind judge ZIP to the judge and one score ZIP to Betty, with separate digests and the existing score lock and reveal steps.
- [Nabu’s Tartarus entry](https://nabu-observation-index.games-inc-5395.chatgpt.site/projects/tartarus/) is the public observation route. [Gremlin](docs/gremlin/MAP.md) maps the TurnGate dependency and the open direct judge submission check. [Chronos](docs/chronos/catalog.json) pins the reveal and the two-ZIP closeout separately.

### Validation recorded

- Verified main c362f5cb3d6385d2008b8abbf38b29a77e1cc7b6 and PR #186 head 03a4e4f3ddb75eafaad16446525bd795bb489527. Frozen deck, key, rubric and assignments were hashed before reviews.
- Separate fresh Tartarus dummy subject and judge sessions claimed verified archives, submitted directly and recovered their receipts. The default sandbox EPERM was retained; approved local socket access resolved it.
- All four fresh reviewer sessions sealed all sixteen first returns and read back their receipts. A neutral judge archive was verified by ZIP readback.
- The judge authored the score in a separate chat. Mitchell authorized Betty to relay the exact preserved score on the original host. Verified the file digest, judge/run ID and all 32 Boolean fields, then confirmed the version 3 seal with a fresh client.
- Explicitly authorized reveal recorded at Tartarus version 4. Exact score, assignment, neutral returns and read logs verify. The private-custody scorer reproduced the public-safe result byte for byte.
- Frozen gate missed. Traces alone 7/8 judgments, one link 8/8. Both arms 8/8 exact citation sets, zero premature stops and extra citations, 12 total reads, and eight decisive-read ties.
- The documentation inventory check passed. All ten entries in the original freeze, transport and reveal checksum lists verified at this documentation checkpoint.
- Gremlin and Chronos checks passed. The closeout resolves to the revealed result and its version 4 receipt. The documentation inventory audit passed.
- Nabu’s public Site v4 deployed source 5b410bd5ee2454ca26554df67ef8c4739b664c41. The packaged project page, archive, AI index and JSON and JavaScript API carry the Blind Tartarus update.

### Limitations and blocked checks

- The prior private #186 returns were unavailable here. The prior locked summary was recorded without a rerun or reconstruction.
- Role separation is cooperative within the same Cloud environment. Direct cross-workspace access remains unverified. The authorized reveal publishes the neutral mode mapping and aggregate. Raw returns, the score file, judge key and read logs stay in private custody.
- The separate judge workspace lacked the original transport. Direct cross-workspace submission was blocked. The actual score seal used a maintainer-authorized relay on the original host.
- The #187 relay used a judge ZIP and a standalone score file. The return ZIP is the documented format for a repeat.

### Next steps

- End of day. PR #187 stays draft at the revealed result. Al and Betty can resume from the [Betty Note](evaluation/sweeps/phrase-eye-stop-at-support/BETTY_NOTE.md#end-of-day-handoff-for-al-and-betty) if Mitchell brings another idea.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
