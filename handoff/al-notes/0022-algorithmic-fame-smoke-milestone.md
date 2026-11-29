# Al note 0022 — Algorithmic Fame blinded scoring milestone

Last reviewed: 2026-11-29.

**Mitchell directs a project-history milestone and a return to the historical sprint.** The Algorithmic Fame smoke test completed its first full handoff, blind scoring, seal and arm reveal. Record it as a workflow milestone. The measured comparison was eight questions on one previously used paper. Broader historical Sprint 4 and independent semantic review remain `NOT_RUN`.

## Recorded result and custody

Al authored the operator packet and separate evaluator key. Betty ran both pinned readers in the offline worker, once per question and arm. She reported 16 executions with zero execution failures and kept the raw execution receipts and arm mapping in private custody. Judge Outside, a separate Codex session, verified the evaluator and rubric hashes, scored the recorded shuffled queue with one answer per scoring process, and sealed the score file at **2026-11-29 13:19:53 UTC**. Betty checked the score file against its published digest and compared all 16 scored entries to the queue before revealing the mapping at **2026-11-29 13:24:40 UTC**. The [Betty closeout] at `21e58d86be6d5fbb16b40453fd3065740f282224` records those observations and the private custody disposition.

| Neutral label | Runtime after reveal | First scored outcomes |
| --- | --- | --- |
| Arm A | Candidate `078370eab8dbf5e6c5a8c59b96e07ea3ab079fba` | Four correct withholds, two interpretation misses, two uncertain literal-location citation checks |
| Arm B | Released baseline `fc3c6550c3accc7ba1391295c180a33d5182abe4` | Four correct withholds, two interpretation misses, two uncertain literal-location citation checks |

All four literal quotes matched the pinned paper and supported their claims. Judge lacked the cited native HTML revision and its imported text projection, leaving native coordinates unverified. No citation was confirmed invalid. The first score is authoritative for this smoke test. A later coordinate check has its own receipt and leaves the original scores intact.

| Private artifact or public runtime pin | SHA-256 |
| --- | --- |
| Original UTF-8 paper `Algorithmic-Fame.txt` | `18c5b12777de6862433f1d1aebdb7fdefb58e53c9a39d328667c0f3e39d3e2be` |
| Runner ZIP `algorithmic-fame-runner-for-betty.zip` | `6b2f5e1ce902b8050d1d7c54c2ffda8778030f9a3fe966de9442d95cc9f4d748` |
| Evaluator ZIP `algorithmic-fame-evaluator-for-judge.zip` | `b1e253c245f239526a6471a2866ca3d7337759ee1cfb24f6153528e7cdff2bdd` |
| Frozen `RUBRIC.txt` inside evaluator ZIP | `756f232c1288c6996753b5254869047f995af8914cb13cd0ea139c4c6a1cb556` |
| Blinded returns ZIP `algorithmic-fame-judge-6b2f5e1c.zip` | `963baf65bccb7494a044791fea43321554635c27d3e32f77f1866e809db7d749` |
| First sealed score file `algorithmic-fame-smoke-scores.json` | `1671cb6d28c91ebb4cdcbd9b7faedc3493ad1704689c9b910148e8e4a30feb08` |
| Archived candidate runtime in #142 | `1417f18d2088d9d205e80e7b4886b754e8d9949853166f460038981bf78014ba` |

Al verified the local source, runner, evaluator and rubric receipts and read the published Betty closeout. The archived Betty and Judge execution records, sealed scores and exact reveal are reported by the operators. Exact replay requires approved access to the private packet bytes and receipts. The procedure also works as a new rehearsal with another authorized source, prospectively frozen questions, evidence and rubric, with new digests and denominators.

## Repeat the workflow

1. **Freeze the inputs and custody.** The runner ZIP supplies exact text, provenance, `sources.json`, `operator.json`, and internal `SHA256SUMS`. The separate evaluator ZIP supplies the same pinned original, the questions, `KEY.json` and `RUBRIC.txt`. Publish packet and rubric hash commitments. Eight smoke questions covered two literal locations, two single-document interpretations, three missing-evidence questions and one exact-phrase absence control. Only the operator artifacts enter the runner.
2. **Run both pins.** Verify the packet and source hashes and run the eight unchanged questions on matching input, profile and budgets in the offline worker. This packet sets 12 passages and 8,000 characters. The supplied replay entry point is the [FRUS literal-location runner] at the released reference revision. From each pinned runtime root, use that runner with verified artifacts and a unique output path:

   ```sh
   sha256sum /private/runner.zip
   (cd /private/runner && sha256sum -c SHA256SUMS)
   PYTHONPATH=. python /absolute/path/to/pinned/runner.py \
     /private/runner/sources.json /private/runner/operator.json /private/runs/first.json
   sha256sum /private/runs/first.json
   ```

   Run from the pinned native module checkout for each arm. Preserve each first output, identity and run receipt. Record any differences in apparatus on replay.
3. **Prepare the neutral handoff.** Preserve the original returns privately. Hand Judge separable envelopes with neutral arm label, question ID, exact answer and citations or execution failure, with runtime identities removed and the mapping held separately. Use a shuffled queue and preserve its exact order. Keep both answers to any question isolated from each other until scoring is sealed. Transfer real files through approved custody and verify readback. This rehearsal initially stalled when a session-local path was handed to another chat, and when the evaluator ZIP reached Judge ahead of the distinct returns ZIP.
4. **Score and seal.** Judge verifies the evaluator ZIP and rubric against the separate commitments. Check each quote against its pinned source at the stated coordinates and score support for the full claim under the frozen rubric. Keep a wording match distinct from native coordinate validity, and preserve uncertainty when the cited projection is unavailable. Record the outcome by arm and question family, keep the queue and authorship/scoring roles with the score file, and publish the score SHA-256 before unblinding.
5. **Verify and reveal.** The mapping custodian checks the score hash and envelope count and order against the original queue. Reveal and time-stamp the mapping, link the original sealed score receipt, and retain first grades. For future handoffs, include a role-neutral import receipt and exact projected source bytes with coordinate units and source revision, so citation validity can be checked without exposing which runtime produced an arm.

## Betty continuation

Add a **blinded scoring workflow milestone** to Chronos project history at the verified reveal time, linking the Betty Note, this note and the sealed score digest. Record the earlier scoring seal as its own dated evidence where the catalog can represent it. Keep the milestone in project history rather than the source-reported timeline. Preserve the custody boundaries and update the relevant handoff and map checks.

Resume the historical sprint in #142 from the archived candidate. Check the exact current PR head and continue the runnable release gates under their existing requirements. Keep the broader transfer design and the original FRUS held draw separate. Approved Outside storage still needs a separately committed historical runner, evaluator and rubric receipt, actual commitment timing, and a verified private runner handover. Continue the runnable historical work while those dependencies are pending. Keep Wampus #141's hold and production dispatch dispositions intact.

[Betty closeout]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/142
[FRUS literal-location runner]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/fc3c6550c3accc7ba1391295c180a33d5182abe4/evaluation/archival-inspection/frus-literal-01/runner.py
