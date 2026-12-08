# Al stop review — bounded-followups-01 / Note 0087 / #274

**Disposition: HOLD. Do not merge this head.**

Reviewed reporting commit: `a0a5e081806975a9958c9325e00f12869fb73c2d`.
Tested runtime: `fc9af4379211a14ec1614a3b6f7f52981cce831b`.
Unchanged product base: `e6c9ab9d1813741a819e48c877549ffe3c8d5d44`.

## Verified evidence

The submitted ZIP matched SHA-256 `9759b572c5daa4bc74a19226845635832312830d30e024786f95e2edc0967f79`, passed CRC, exactly matched its declared inventory and verified all 87 member hashes. The prospective policy, visible same-operator cases and separate original qualification records are retained. Runtime paths checked are unchanged between the tested runtime and reporting head. No new runtime edit or CI retry was performed by Al.

GitHub now reports both required checks failed, regression and archive-first. Both logs show the same two failures and one error among 2013 tests (one skipped):

- `test_search_crawls_wiki_builds_and_preserves_previous_session` raises a session-changed exception.
- `test_automatic_topic_lookup_captures_wiki_and_preserves_mode` loses the expected source-bearing reply.
- `test_exhausted_local_text_expands_once_without_skipping_new_source` reports failed instead of captured.

Al reran those three unchanged native tests against scoped copies of the unchanged product base and submitted reporting head. Base: 3/3 passed. Candidate: the same 2 failures and 1 error. The scoped source bytes were checked against each pinned Git tree after execution. These are confirmed introduced compatibility regressions, not only an unexplained CI environment difference. Tests use their existing deterministic simulated web responses; these checks do not validate live Wikipedia availability.

## Mechanism and repair boundary

The candidate introduces a general chat-frame comparison in `tools/ledger_ui.py` after response validation. Existing successful collection search intentionally rotates the session ID after constructing a new collection, but the new comparison still uses the old frame. The intended source/context freshness rule is appropriate for factual follow-ups; treating the host's own authorized transition as an unexpected race breaks an existing path. The two additional acquisition failures are independently reproduced; Al has not assumed they are fixed by the reported search-only correction or fully isolated each mechanism.

Betty reports a local-only correction `d710f46ed141b41570b21dd1bf0fe8f3e8475913`. It is not part of the submitted pinned packet, has no exact-three-failure correction retest in the public evidence, and is not accepted by this review. It must be published and qualified separately before review. No access to it is required to establish this head's stop.

## Recommended next bounded task

Under Mitchell's direction, resume the same draft only for a compatibility repair covering these three existing paths. Distinguish intentional host-owned session/scope transitions from unexpected mutation, expire the old follow-up anchor when scope/session changes, preserve the old transcript and existing successful source-acquisition behavior. Do not remove or relax native source policy, raw/expanded checks, final follow-up freshness validation, race controls or existing expected test behavior. Do not simply exempt all session changes.

Retain the failed commit, original ZIP and both hosted logs. Add/freeze the three reproduced regressions plus contrasting malicious or unexpected session/context/source changes. Evaluate any correction in a separate retained run: first the exact three native tests, then the complete browser-bridge module and original follow-up/boundary controls. Qualify the changed candidate from a fresh verified tracked archive, check CLI/JSON preservation, then require new exact-head full regression and archive-first checks. Report all outcomes separately, with no new feature or study expansion.

## Scope and next owner

This is a targeted evidence/code/compatibility stop review. The full 2013-test result is the hosted observation; Al locally reran only the exact three failing tests. Original positive local feature metrics are not erased or relabeled, but they do not establish compatibility with the full system. The review does not approve a correction, merge, release, deployment or rerun of a held experiment.

Next owner: Mitchell for the repair decision; Betty remains stopped until that direction is relayed. All standing study/release holds remain, including #241, #182, original Journey 9, Journey 10, Asclepius12–14 and independent assessments. The review is published on a companion evidence branch linked from #274, leaving the failed reporting head unchanged.
