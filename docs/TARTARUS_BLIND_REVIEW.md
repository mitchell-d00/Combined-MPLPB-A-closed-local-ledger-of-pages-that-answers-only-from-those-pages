# Blind Tartarus

Last reviewed: 2026-12-01.

Use this lab method for comparisons that need first returns, an independent
blind score, and a separately authorized reveal. Phrase Eye · Stop at
Support supplies the worked example. [Draft #187][pr] · [Frozen study][freeze]
· [Verified seal][seal]

```mermaid
flowchart LR
  F[Freeze cases and gate] --> D[Rehearse with dummy packets]
  D --> S[Seal first subject returns]
  S --> J[Give judge the neutral package]
  J --> K[Seal and read back the score]
  K --> M[Wait for Mitchell to authorize reveal]
  M --> G[Join assignments and report the frozen gate]
```

## Roles and custody

| Role | Receives and retains | Action |
| --- | --- | --- |
| Betty as preparer and runner | Frozen inputs, assigned capsules, receipts, assignment mapping and read logs. The key is kept in the judge area. | Prepare and meter the review, verify the first seals, assemble the neutral packet, and update HANDOFF and the PR. |
| Subject | One assigned capsule, its separately supplied SHA-256 and the assigned role endpoint. | Claim, check, run, submit the first return and read back its receipt. |
| Judge | One neutral ZIP with its own digest, inputs and traces, frozen key and rubric, neutral first returns and score template. | Verify, grade each first return, hash the exact score bytes and submit under the assigned judge ID. |
| Mitchell | Public checkpoints, integrity receipts and private materials Mitchell is authorized to route. | Decide whether to authorize a submission relay, a later reveal, or a release. Record each direction separately. |
| Al and the team | Public freeze, documented scope, receipts and the latest Betty Note. | Review the method and evidence. After an authorized reveal, compare results against the original gate. |

Keep the source pin, baseline, case IDs, conditions, witnesses, rubric,
gate, budgets, assignment plan and publication boundary frozen before
opening cases. Publish the freeze and hashes. Use neutral labels in judge
materials. Retain exact return bytes, read logs and mode mapping in runner
custody. Keep held keys and reconstructible generation material out of
public Git. Record who saw which artifacts and when.

## Two-ZIP method

Mitchell starts the subject chats, and each subject opens only its assigned
package for its turn and submits directly to Tartarus. When a separate
judge chat needs a relay, Mitchell forwards one ZIP each way without
unpacking either.

1. **Betty → judge.** After every first return is sealed, Betty prepares
   one neutral judge ZIP and prints its SHA-256 separately. Mitchell starts
   the judge chat with that ZIP and digest. The judge verifies the outer
   digest before opening, checks the manifest and member digests, and grades
   the neutral returns against the frozen key and rubric.
2. **Judge → Betty.** The judge packages the exact score file in one return
   ZIP with a manifest binding the run ID, judge ID, input judge ZIP
   SHA-256, and score-file SHA-256. The judge prints the return ZIP's SHA-256
   separately. Mitchell forwards that ZIP and digest to Betty. The return
   ZIP carries the score and its manifest. The key stays in judge custody.
3. **Lock, then wait.** Under Mitchell's relay authorization, Betty verifies
   the outer digest before opening the return ZIP, checks its bindings and
   complete grades, and submits the unchanged score file to the original
   judge turn. Betty reads back the persisted score receipt. The mode
   mapping opens only after Mitchell separately authorizes reveal.

The #187 worked example used the judge ZIP and a standalone, hash-verified
score file. The second ZIP documents how to repeat that relay with two
archives.

## Provision and rehearse

Reuse the [Tartarus-01 turn gate][gate], the pinned [role transport][transport],
and the study's [review gateway][review]. Create an owner-only store and
endpoint per subject and a separate judge turn. The trusted launcher binds
the actor to the endpoint. Request fields carry operations and hashes. The
host account controls the underlying processes and files.

For this adapter, use a separate `TurnGate` manifest for each endpoint.
Include the planned case IDs under `questions`, `arms: ["retained"]` for an
individual subject, and the role names under `roles`. Pin the canonical
artifact digests with `turn_gate.digest`. Bind the subject ZIP hash in
`packet.archive_sha256`. Provision the judge turn after the subject seals,
bind its ZIP hash in `key.archive_sha256`, and put the neutral labels under
`arms`. For the two Boolean grades per case, use `CASE:judgment` and
`CASE:citation_set` in `questions`. During the judge turn setup the runner
seals the neutral first returns under those dimensions. Keep the actual
answer key in the judge ZIP.

The trusted local serve config takes `endpoint`, `database`, `pin` (manifest
digest), `actor`, `archive`, `pins`, `run_id`, and `questions`. Start the
transport with the same code pin and private config:

```sh
python "$TARTARUS_CLIENT" "$TRUSTED_LOCAL_CONFIG" serve
```

Exercise a dummy subject and judge through the **actual intended
environments** before opening any real packet. Verify claim and digest,
submit once, close the client, then recover the same receipt with a fresh
client. Keep failed attempts. Two fresh sessions sharing a Cloud instance
test same-host reachability. A judge operating in a different workspace
needs a separate reachability check from that workspace.

If the target cannot reach the endpoint, record where it failed before
opening a real packet on that route. A repository mount can supply source
files. A local Unix socket remains attached to its original host. Keep
the private store and socket on that host.

## Run, lock and resume

1. Give each subject its own archive hash and endpoint. Claim the archive
   through Tartarus and verify its hash before opening it. Use one metered
   gateway for both modes. In the worked example, two matched pairs used
   opposite case orders, one link varied between arms, and every trace
   opening spent one of three reads. Each subject sealed its first return
   once and read back the receipt.
2. After all subject seals, verify the stored return digests. Package one
   judge ZIP with the frozen evidence and rubric, neutral first returns,
   key, score template, manifest, and internal checksums. Print the outer
   ZIP SHA-256 separately. Keep the mode mapping, order by reviewer,
   receipts that identify reviewer assignments, and trace logs in runner
   custody.
3. The judge verifies the outer hash and member checksums, grades every
   neutral return, and preserves the exact score file and its digest.
   Seal that file through the judge endpoint. Confirm with a fresh
   `resume` read that the actor, run binding, content digest, and receipt
   agree. Keep the exact submitted file and receipts in private custody.
4. If an acknowledgment is lost, inspect the persisted receipt first.
   A matching seal establishes completion. If the verified store still
   awaits this turn, use the exact preserved artifact under the existing
   role. Missing or damaged custody blocks recovery. Record the
   missing prerequisite before any replacement attempt.

```sh
python "$TARTARUS_CLIENT" "$ROLE_ENDPOINT" claim "$PRIVATE_ARCHIVE" --sha256 "$ARCHIVE_SHA256"
python "$TARTARUS_CLIENT" "$ROLE_ENDPOINT" submit "$RETURN_FILE" --sha256 "$RETURN_SHA256" --archive-sha256 "$ARCHIVE_SHA256"
python "$TARTARUS_CLIENT" "$ROLE_ENDPOINT" resume
```

### Authorized relay when the judge is on a separate host

In #187, separate same-Cloud dummy sessions and all four real subject
sessions completed the direct path. The actual judge verified the ZIP and
authored the score from another chat. That workspace lacked the original
client and socket. The original host's store remained at version 2,
awaiting the judge claim.

Mitchell expressly authorized Betty to relay the preserved judge-authored
file. Betty matched its SHA-256, checked the run ID, judge ID and all 32
Boolean grade fields against the frozen template, used the original
`judge-a` endpoint, and read back the version 3 seal. Document this route
as **judge-authored, maintainer-authorized relay**. Direct submission from
the separate judge workspace remained blocked. This demonstrates recovery
while the original host and private custody survive. [Seal receipt][seal]

For a repeat, record the connection failure, the original store state,
the judge-authored digest, the exact scope of the maintainer grant, and
the subsequent receipt. Use the unchanged score from the judge, with the
claim hash and original role endpoint. Preserve any lost acknowledgment or
rejected submission in the working record.

## Reveal and report

Version 3 `reveal` means the score seal is ready for a reveal decision.
Wait for Mitchell's separate instruction to open the mode mapping. Then
join the locked grades to the original assignment and read logs. Record
correct judgments, exact citation sets, premature stops, extra citations,
first full decisive read, and total reads separately. Apply the frozen
gate to the first grades. Report release decisions in their own turn.

[pr]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/187
[freeze]: ../evaluation/sweeps/phrase-eye-stop-at-support/PROTOCOL.md
[seal]: ../evaluation/sweeps/phrase-eye-stop-at-support/SCORE-SEAL.json
[gate]: ../evaluation/comparative-tests/tartarus-01/turn_gate.py
[transport]: ../evaluation/sweeps/phrase-eye-stop-at-support/tartarus.py
[review]: ../evaluation/sweeps/phrase-eye-stop-at-support/review.py
