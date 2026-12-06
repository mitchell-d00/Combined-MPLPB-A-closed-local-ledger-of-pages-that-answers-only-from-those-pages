# Al review — User journeys 01 / Note 0083

Observed UTC: 2026-12-06T22:19:11Z.

**Accept eight bounded engineering checkpoints and the Journey 9 prerequisite stop. Journey 10 remains NOT_RUN.** The missing portable collection backup/restore route needs a separately scoped feature and qualification; it is not a failed restore, a platform block, or permission to improvise a replacement test.

M subsequently authorized pushing and merging the completed work if ready. That direction supersedes the original no-merge instruction for #264 only. It does not authorize a release, deployment, held study, new participant, or silently restarting Journey 9. This review changes no product implementation or first result.

## Verified source and sequence

- Draft #264 submitted head: `301f679a5f62b631d3ae372ff6491a368fb3d209`.
- Packet: `handoff/betty/user-journeys-01/consolidated/user-journeys-01-evidence.zip`.
- SHA-256: `17faff88332da75f94fe12998ce7ccc71d311175073668d7437376e82c0204b9`.
- Assignment: `ab862d65ee87eba6adb3fe857173bfb2110e47b4`; original Note 0083 packet SHA-256 `f2e55ba7c394e5b70397f6f89c2769ad706a7f2220f65f3b3672b91e614a024c`.

The consolidated packet passed SHA-256, CRC, exact inventory and all **48 payload hashes**. All eight checkpoint ZIPs passed the same checks with **597 payload hashes**. Ten candidate archives passed CRC, manifests and tree identity; all **828 files** matched their pinned Git blobs. Four external input archives passed CRC and **81 member hashes**. Their 69 repository files matched fresh GitHub tree records at the pinned calculator/chess commits; the remaining catalog/pin/manifest records retain their separately declared origin.

All eight immutable required CI gate pairs match fresh GitHub job records. All seven subsequent plan commits occur after the prior required job completions and declared remote readback. These are inspectable reported boundaries, not independent proof that unpublished attempts never occurred. At the submitted consolidated head, **13/13 hosted checks passed**. Any subsequent review/merge head has its own CI and is not covered by that figure.

The currently observed main rule requires `archive-first` and `regression` under strict status policy. Both passed on every checkpoint. Seven checkpoint heads have all 13 jobs passing. Journey 6 has **12 successes and one non-required D4 acceptance failure**. Its native D4 score reported `strict_gate_passed: true`, zero graph obligation failures and zero graph budget stops. The job failed later finalizing the artifact upload with `ECONNRESET`. Betty's original gate receipt retains that failure. Al did not rerun the job or relabel it successful. Job: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/actions/runs/47692484521/job/146217894370

## Eight completed checkpoints, with first outcomes retained

| Journey | Retained result and correction | What this establishes |
| --- | --- | --- |
| 1 — Select a tool | Nabu — modular catalog/user guide — led to Mitchell Tech — standalone calculator. First managed browser file navigation was blocked. Separate loopback/offline browser retest returned 92 for `9^2+sqrt(121)`. | Actual pinned calculator operation; catalog choice and unsupported-sync contrast remain operator interpretation, not autonomous selection or fresh-user success. |
| 2 — Cited answer | Native write/validate, exact 1912-09-23 field answer, and absent-field refusal retained. A readback verifier's separator error was corrected separately without rerunning native cases. | The final bounded-field answer contract, exact source hash/quotation and body coordinates 20–46 support the declared field. Generic statement-support diagnostics are a separate subrecord; outside-world truth remains unverified. |
| 3 — Standalone calculator | Real browser returned 194, factorization `(-5+x)*(5+x)`, real-domain error for sqrt(-7), and unchanged default state/history. | Bounded arithmetic/CAS and offline API use on the pinned page; not general numerical correctness. |
| 4 — Standalone game | PGN c4/e5/Nc3 matched the known FEN and rendered board. Illegal Nc7 left board, FEN, move list and review unchanged. | Actual isolated game review and transactional invalid-input rejection; no strength/rating/tournament claim. |
| 5 — Sort, review, admit, read | First wrapper digest-format error, whole-page refusal, and selector-ret­est exit2 remain. A separately frozen operator admission of original UTF-8 bytes72–99 supports the exact 1937-06-28 excerpt. Missing-field and retired-graph controls refuse. | Native source-bound excerpt evidence after explicit human/operator selection. Sorter proposals do not grant eligibility, and narrowing admission does not erase the earlier failures. |
| 6 — Fresh-process recovery | Writer closed before distinct recovery worker; third stale-copy worker failed native validation. Original result/hash stays CLOSED_RETAINED, current verification becomes UNVERIFIED. | Process/state recovery under this fixture; not portable browser collection export/import. Non-required D4 upload failure remains recorded separately. |
| 7 — Saved-output readiness | Host CLI/API ready for matching file, bound receipts and two support revisions; changed/absent states withhold for exact digest/unavailable reasons. Seat denied; before/after snapshots equal. | Current verification is separate from historical passed execution; one preparation execution and no additional execution during observations. |
| 8 — Reader/calculator kit | First browser launch failed before arithmetic. Separate candidate returns cited 17+8=25 items. Unit/pin contrasts withhold with an unavailable browser path, before dispatch. | A reusable bounded example combines two unchanged modules with source/quote/unit checks. It does not supply unit conversion or arbitrary document understanding. |

Al separately audited all eight retained-output sets by reading/recomputing their values, pins, excerpt bytes, process ordering and before/after equality. **Zero native cases or browser journeys were rerun by Al.** Source archives, retained outputs, helper code and CI have distinct roles; checksum integrity alone is not semantic proof. Independent user, Outside and BOA evaluation remain NOT_RUN.

## Journey 9: assignment prerequisite missing

Al verified all seven full-file hashes in `09-interface-diagnostic.json` against Journey 8 head `8a68de32cbe9969821b49acdcad98eb7b88d19ef`, then inspected the actual browser descriptions/routes and host implementations. Captured line excerpts are exact lines or exact prefixes; the shortened exportChat line is not altered source evidence.

`exportChat` serializes a saved transcript and chain-integrity result. `importSource` imports caller-supplied text into a collection. `readPage` gives normalized text and selected record metadata. None transfers the complete original collection's raw-source and lineage store through a documented validated archive/restore interface. Internal persistence or a quiescent filesystem copy is not that public portable-collection contract.

`docs/USER_BUILT_COLLECTIONS.md`, lines106–110, already states there is no versioned, validated, user-facing portable collection backup format or restore UI. **Al's Note 0083 assumed that documented route existed without verifying this prerequisite. That is an assignment-preparation miss.** Betty correctly stopped instead of making up a transfer or rebuilding a new collection and calling it a restore.

Journey 9 is **STOPPED_BEFORE_EXECUTION**; no standalone build/browser transfer case started. Journey 10 is **NOT_RUN**. Keep those original dispositions even if a later feature succeeds.

## Decision for M — the directing user

Recommended next work: create a separately scoped portable collection backup/restore feature, then a new named transfer qualification. Define a versioned format containing original source bytes, record IDs/revisions/hashes and capture/lineage records; define its privacy boundary, complete inventory/checksums, validation and rejection behavior, collision rules and atomic restore. It must not gain source authority from an imported archive. Test intact transfer, changed/missing member, incompatible schema and conflict without overwriting the destination on rejection.

Only after that new transfer qualification and its published readback/required CI pass should Journey 10's toolkit maintenance/handoff work proceed under a new explicit assignment. Alternatives are to defer transfer or close this batch at eight. This review implements no new backup API and launches neither case. The reviewed completed work may merge under M's subsequent instruction once the final head's required checks pass; that is not a claim that the transfer feature ships.

Preserve #160/#163/#237 open, Charon and original Mnemosyne closures, all r1 stops, Asclepius12–14 NOT_RUN, #241 custody/study/key/judging/reveal holds, and independent user/Outside/BOA NOT_RUN. No unrelated merge, release, deployment, Site write or further batch.

## Review inspection diagnostics

The reviewer initially compared an excerpt as a complete line; full-file hashing and exact-prefix comparison resolved that inspection error. A first sequence verifier treated the multi-line plan pin record as a bare SHA; parsing its first line resolved it. A first contrast verifier expected “missing” in an executable path actually named “absent”; inspecting the preserved argv corrected it. An initial Git promisor read needed network permission. None reran or modified Betty's cases. These review-only corrections remain in `REVIEWER-DIAGNOSTICS.json`.

## M's end-of-day decision

M directed: “Very good 9 shows us where the product upgrades are needed we will call it a day and start 9B in the morning merge what ships today and note 9B, good night Al”. Record **9B — Portable collection backup and restore** as QUEUED_NOT_STARTED for the next working day. Do not start9B or Journey10 tonight. Merge only completed reviewed work with passing final required CI; all retained stops and other holds stay intact. See `9B-NEXT.json`.
