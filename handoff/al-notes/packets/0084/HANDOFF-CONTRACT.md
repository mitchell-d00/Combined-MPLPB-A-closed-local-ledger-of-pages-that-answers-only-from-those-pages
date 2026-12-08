# BT shared outbound handoff contract

Last reviewed: 2026-12-04.

This applies to every permanent or temporary **work/handoff instance**:
Al, Betty, each Reader and each Judge. It grants no extra access and does not
turn ordinary read-only help into an implementation assignment.

## Complete the handoff in this order

1. Make a ZIP containing the original output/task bytes, return format and a
   member SHA-256 manifest. Preserve first errors, returns and scores.
2. Push that ZIP into the assigned draft PR, in the path and stage view M has
   authorized. A workspace download link alone does not complete the handoff.
3. Fetch/read back the published bytes and verify their outer and member hashes.
4. Record your own timestamped PR turn: run/turn/actor, actual observed UTC time,
   full commit, exact ZIP path, hashes, previous seal, status and next recipient.
   Keep the original immutable artifact/receipt; do not overwrite first evidence.
5. Give the user **Give this to [next cast/instance]** with a copy-ready prompt
   containing the literal plain-text artifact URL, commit/path/hash, frozen scope,
   return destination, stop rules and this same handoff contract.

Include this contract in every outbound packet. Temporary readers and judges
must receive it too. Put the literal PR URL, literal ZIP URL, full commit, exact ZIP path and
complete SHA-256 line inside the copyable prompt. A rich-link label alone
may disappear during relay. Do not guess missing fields.

M should be able to relay the link/prompt without opening
held contents or narrating a private session.

## Stage visibility and real permissions

A public draft may carry a stage ZIP after M authorizes its **public release**.
Unreleased packets, private activity, key and mapping stay in approved custody
until the appropriate release. A ZIP is not permanently barred from a draft
because it was previously held. Key release still follows all required reader
seals; judges do not see others’ first scores before their own score lock.

A blind instance fetches only the approved exact commit/path. Do not inspect
the full draft/head or other answers/scores while publishing your own return.
If the available tool requires a forbidden read, or if write/access/visibility
is missing, state the concrete blocker and give the user the next addressed
prompt. Do not claim an edit or silently replace PR delivery with a local link.
A read-only guest returns its exact ZIP/entry for an authorized recorder;
identify the actor and recorder separately. Follow M’s allowed alternative.

## Current PR-route check

Use the nonsecret dummy delivery ZIP to test PR publication and destination
access. A Reader fetches its pinned ZIP, verifies the outer/internal hashes,
and posts the verification ZIP/receipt and next prompt. This checks the PR
route; it is not a live Mnemosyne answer or a new blind result. The earlier
missing-input message remains a handoff-method stop with no answer/score.
Keep live subject packets, key, judging and reveal at their frozen holds.

Do not silently restart, retry or regrade an already frozen attempt. A
transport/protocol correction requires its own recorded M direction.

## Copy-ready next-instance clause

```text
Give this to [next cast/instance]
Run: [run ID and assigned role]
PR URL: [literal https://github.com/owner/repo/pull/number]
ZIP URL: [literal approved exact-commit file URL]
Full commit: [complete commit SHA]
ZIP path: [exact repository artifact path]
Expected SHA-256: [complete 64-character digest]

Read only that approved ZIP and permitted sources. Verify its outer hash,
inventory, member hashes and your run/role binding before the assigned work.
Perform only [authorized frozen turn]; retain the exact first result/error.
Package your original return and member checksums as [outbound ZIP].
Publish it to [assigned draft/path] within your authorized view/permissions.
Verify the published bytes, then record your timestamped own-turn PR entry.
Return “Give this to [next cast]” with the next literal prompt/link/commit/hash.
Include this same contract. If publication or input fields are blocked, report
the exact blocker and stop for the named owner; do not silently substitute a
workspace link, guessed source or rich-link label.
```

## Recorded dummy PR example

The [first blocked card](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/241#issuecomment-7412198280)
lacked a literal locator. The corrected card produced the
[verified Reader receipt](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/241#issuecomment-7412229802):
expected hash, two ZIP entries and the DUMMY.txt checksum matched. Al
independently retrieved and verified those public dummy bytes. Betty’s
acknowledgment was relayed by M. The original card asked for a PR comment;
it did not demonstrate a Reader return-ZIP upload. Apply the outbound-ZIP
contract to future turns without relabeling this first receipt.

This closes the dummy PR-delivery check, not a live case or judging step.
