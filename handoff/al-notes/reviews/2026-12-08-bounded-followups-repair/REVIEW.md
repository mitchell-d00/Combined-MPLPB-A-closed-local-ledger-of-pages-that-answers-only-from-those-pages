# Al review — bounded-followups-01 / compatibility-repair-01

**No blocking issue found. Recommend the reviewed head for Mitchell's merge decision.**

Reviewed reporting head: `96ab15380bdeebd73196ecc237d513752a4fda48`.
Tested runtime: `323d515ecbdbc619abcb292aaa816b00a4b96c08`.
First failed reporting head: `a0a5e081806975a9958c9325e00f12869fb73c2d`.

## Evidence and unchanged history

The repair ZIP matched expected SHA-256, passed CRC, exactly matched its inventory and verified all 48 member hashes. Its retained original evidence ZIP also matched its original SHA-256 and all 87 members; the embedded Al stop review matched its original SHA-256 and all seven members. The frozen first outcomes, three native failures, saved-correction contrasts and earlier hosted logs remain separate. The first failed head and the prospective transition freeze are ancestors of the repaired runtime. All 1,825 code/configuration objects checked are identical between the tested runtime and reporting head. Existing browser tests and native proof code were not rewritten to make the repair pass.

## Why the compatibility repair is acceptable

The host retains the incoming session ID as request_sid before an authorized search can select a new destination. Immediately before writing the turn, it checks the original registered session against the saved frame. An unexpected mutation still rejects delivery and expires that anchor. An authorized destination transition retains the original transcript, consumes the original anchor and uses the existing native selection and delivery contracts. The guard remains active on ordinary turns, not just follow-ups. Scope/profile changes also consume the old anchor. This fixes the regression class rather than simply skipping all session changes.

The new follow-up adapter still uses an ephemeral, one-turn, one-session subject/field interpretation; it never carries an answer value. Raw and expanded source policy, native field proof, current eligible sources, final response validation and session/source race controls remain unchanged through this repair. Initial supported forms remain limited to the declared Sunday opening/closing follow-ups; no general conversation or yes/no inference is claimed.

## Al verification

- Re-fetched and verified the published repair archive plus both retained nested archives, including CRC, exact inventories and every member hash.
- Ran the complete unchanged browser-bridge module plus the four frozen transition contrasts on the submitted head: 27/27 passed (23 browser and four transition tests). This includes the three exact original regressions previously reproduced against a passing base.
- Replayed the published real HTTP harness: 7/7 development controls and 26/26 exposed same-operator cases passed with complete structured/citation grading. This is a repeat of visible development inputs, not a new independent result.
- Replayed the six host source/context/anchor/session mutation and isolation boundaries: all passed.
- Rehashed the scoped extracted tracked files after execution against the submitted Git objects; no product changes.
- GitHub reported all 13 exact-head checks successful, including required archive-first and regression. These hosted checks are separate from Al's scoped local tests.

The retained saved local correction passed the original three failures but failed two newly frozen mutation contrasts. The final repair passes those contrasts without deleting their first failures. This supports acceptance of the final repair rather than acceptance of the earlier bypass.

## Limits and next owner

This targeted engineering review does not certify arbitrary follow-ups, live Wikipedia availability, durable memory, cross-session security or independent-user usefulness. Browser acquisition tests use existing simulated source responses. Al did not repeat Betty's full Chromium/CLI qualification or the entire hosted Python suite; their published source pins, retained outputs and exact-head CI remain the respective evidence. No new study or held execution was performed.

Next owner: Mitchell for a merge decision. Confirm the PR head is still the reviewed pin before merging. All standing research/release holds remain, including #241, #182's first failure, original Journey 9, Journey 10, Asclepius12–14 and independent assessments. The failed first candidate remains archived. No merge, release, deployment or next feature is performed by this review. Al's review ZIP is published on a companion evidence branch linked from #274 so the reviewed green head is unchanged.
