# Eye sprint 04 — Charon first results

The navigation gate met its frozen criterion. Both arms used the same three-trace budget. Exact decisions 2/2 → 2/2. Decisive reads earlier for Eye in 2 matched reviews, earlier for traces alone in 0, and tied in 0.

| Arm | Decisive evidence | Exact citation | Judgment | Link | Scope | All three decision fields | Trace reads | Eye reads | Total elapsed seconds |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Traces | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 6 | 0 | 21.821 |
| Traces + Eye | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 2/2 | 5 | 2 | 27.278 |

The applicable pre-shipping document is the Horae-02B section of the pinned draft #175 handoff. It points to the replay for the tested routing candidate. The original 0/1 first fresh miss and later 1/1 held question remain separate at their original pins.

Elapsed time is measured independently of the two read counters and includes model and tool latency. These are first returns from four fresh Codex sessions. Two matched pairs saw the same public evidence and budget. Packet preparation, report authorship and grading were performed by the same operator using cooperative separation. The result is a scoped review comparison. Independent and human review were NOT_RUN.

## Per-review record

The decisive position counts trace reads only. The separate Eye counter records report overhead.

| Reviewer | Case | First decisive trace position | Exact citation | Judgment | Link | Scope | Trace reads | Eye reads | Elapsed seconds |
| --- | --- | ---: | --- | --- | --- | --- | ---: | ---: | ---: |
| traces-1 | C01 | 3 | yes | yes | yes | yes | 3 | 0 | 9.880 |
| eye-1 | C01 | 2 | yes | yes | yes | yes | 3 | 1 | 13.938 |
| traces-2 | C01 | 3 | yes | yes | yes | yes | 3 | 0 | 11.941 |
| eye-2 | C01 | 2 | yes | yes | yes | yes | 2 | 1 | 13.340 |

Retained artifacts include the [frozen cases and source manifest](cases.json), [Eye report](report.json), [first judgments](returns), [timed lookup receipts](lookups), [scores](score.json), and [checkpoint and resume command](BETTY_NOTE.md).
