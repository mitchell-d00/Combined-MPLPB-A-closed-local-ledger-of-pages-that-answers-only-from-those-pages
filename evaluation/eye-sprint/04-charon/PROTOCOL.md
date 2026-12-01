# Eye sprint 04 — Charon

Does a read-only Eye help choose the correct resume checkpoint while preserving a pinned historical result?

This is a retrospective resume of draft #175 at its final pre-shipping Horae-02B checkpoint. Treat the selected point in that PR's history as the present for this exercise. Current main and later release activity are beyond the exercise. This runs no reader and grants no execution or release authority.

The freeze includes the original public source copies and their immutable upstream paths, revisions and SHA-256 hashes. Extracts are selected for review and labeled with line ranges, record keys or archive-member positions. Compare one first return per case in each of four fresh Codex sessions, with two matched reviewer pairs and reversed case order in the second pair. Identical case prompt and trace lookup choices apply to both arms. Each case permits three trace reads. A treatment session also opens one separately counted Eye report per case. Shared-workspace access separation is cooperative. Betty prepared the materials, wrote the Eye guidance and scores the returns. No human or independent review is claimed.

Record the first trace lookup at which the entire frozen decisive set has been read. An Eye locator alone does not count as the original witness. Score exact citations and each final decision field separately. Required citations must use the original trace IDs, revisions and locators. The rationale is retained for audit. Time is measured from opening the case until first submission using the local monotonic clock. It includes model and tool latency and is descriptive. Trace counts and Eye report counts stay separate.

The comparison passes if the Eye keeps the positive control correct with exact citations, loses no aggregate decision or citation accuracy, and produces at least one additional accurate decision or helps more matched reviews reach decisive evidence earlier than it delays. Keep the first grades even if the gate is missed. This compares navigation aids on the selected public records. It changes no reader or custody policy.

Resume scoring from the first returns, without starting new reviewer sessions.

```sh
sha256sum -c FREEZE-SHA256SUMS
sha256sum -c REPORT-SHA256SUMS
sha256sum -c EVIDENCE-SHA256SUMS
python report.py | diff -u report.json -
python score.py | diff -u score.json -
```
