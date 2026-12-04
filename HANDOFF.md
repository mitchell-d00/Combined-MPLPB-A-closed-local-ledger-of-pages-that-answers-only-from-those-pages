# Repository handoff

Last reviewed: 2026-12-04.

Read AGENTS.md before the next update. This is development coordination, not source-ledger evidence.

Base commit: `7592e8359ed1190d177ead665ae27f843cb1bcb7` (ancestry, not the final self-containing commit).
Source inventory SHA-256: `b6d4fac92ed2a7f8b62006f692ee43b2f35b6a34da31592def0a1bde64a2a320`.

[Track work and evidence](docs/TRACK_WORK_AND_EVIDENCE.md) with Gremlin and Chronos.

## Betty report for Al

Run the Betty implementation step first, then the Al review step in a separate chat. Both inspect the repository and the public API manifest, confirm their step, then read the last Betty report on the newest PR by creation time. A specific PR link selects that PR. The maintainer pastes Al’s response and direction to Betty, who tests and updates that PR. Resume from the last applied state after a pause.

### Latest user update instructions

Each cast does a PR edit with Timestamped turn

Note the patches we do as we do them for BT

Example takes questions ansewers them pr, Betty releases key to judge pr and gives m prompt to give judge

Judge pr and Al reads results

So it’s Al Betty reader Betty key judge Al

And readers can be a bunch reader 1 reader 2 and we can do separate judges too Al and Betty are the loop

Those checks do not resolve the missing-ZIP delivery failure was not a failure Betty just misunderstood zip vs pr

Tell her to push her zip to the pr draft for the next instance to access

All instances need to understand they must edit draft with the zip of what they are sending then give user prompt to next cast

Seems to work now lock it in

Very good patch BT push it all merge I’ll keep Betty idle

### Implemented scope

- Record the canonical Al → Betty → Reader → Betty key release → Judge → Al route, with M authority/manual relay and temporary reader/judge fan-out.
- Require a timestamped own-turn PR record and addressed next prompt from each cast within actual write/visibility scope; read-only participants return exact records for an authorized recorder.
- Add a shared versioned BT patch log, recording changes while preserving original handoff stops and case grades, prior grades, active freezes and private custody.
- Review #241’s pinned public nonblind evidence: all 75 manifest entries, independent 28-case dummy reproduction and nine exact public runtime source hashes; no live/held packet or model execution.
- Publish matching Nabu machine-readable turn/patch guidance without adding cast members or an execution service.
- Adopt M’s clarified interpretation: a PR-versus-attachment method misunderstanding, not a failed BT/Mnemosyne case; preserve the original missing-input stop without an answer or score.
- Require every authorized work/handoff instance to publish its outgoing ZIP to the approved draft, verify the remote bytes, timestamp/pin its turn and provide the user the next-cast prompt; include the contract in every packet.
- Demonstrate the contract in this Al documentation turn with a public nonblind method ZIP. The current dummy PR transport check does not release the live study.
- Pin the first blocked dummy locator card, the corrected literal URL/commit/path/hash and the public verified Reader receipt; distinguish the receipt comment from an untested Reader return-ZIP upload.
- Lock in the literal-card PR transport pattern and the propagated outbound-ZIP contract, then push and merge the complete BT documentation update under M’s explicit direction.

### Validation recorded

- #241 archive CRC, outer SHA-256, Git blob SHA-1, 75 manifest entries and exact helper hash verified.
- One independent supplied dummy suite execution passed 28/28 in a separate directory with no first error; interruption recovered one return seal and score version 3 remained unrevealed.
- All nine public runtime file hashes verified at pinned #233 source; no runtime execution.
- Al fetched the exact public dummy ZIP without an Authorization header: outer hash matched, both ZIP entries passed CRC, and SHA256SUMS verified DUMMY.txt. The two public receipt comments were retrieved and snapshotted with hashes/platform dates.

### Limitations and blocked checks

- M clarified the missing-input report as a PR-versus-attachment handoff misunderstanding, not a failed case; no question or score was produced. A local dummy worker is not a cross-chat attachment transport test.
- Public PR access must match the approved stage. Read-only roles do not gain writes; private activity and held payloads remain out of public records without specific release authority.
- Current protocol patches are prospective and do not restart or regrade the frozen active attempt.

### Next steps

- Validate documentation/freshness, push the focused BT patch PR and publish the Nabu update; retain immutable source/review pins.
- Betty separately records the first delivery block and prepares a verified destination route under M’s direction. This documentation turn starts no additional live subject, judge or reveal.

## Use this ZIP in your repository

Extract the full ZIP, including dotfiles, into a clean directory. Review its files and run `python tools/build_handoff.py --check`. Copy the source into your existing checkout while preserving its `.git` directory and personal saves. Review the diff, commit on a branch, and push normally. Do not replace your Git history with a new repository. The included Actions workflows then run their configured checks; a local ZIP is not deployment verification.

For the next change, update `handoff/update.json` from the latest instruction, stage intended files, run `python tools/build_handoff.py`, verify with `--check`, and include the generated handoff in the delivery.
