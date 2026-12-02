# Mnemosyne 0064 · Test 3 first result

**1/2 frozen full contracts.** Both foreign envelopes rejected before
B inference and every preservation control matched (7 binding,
7 terminal and 3 restart). The ready target passed. The missing
target reached a faithful certified blocked report with zero writes
and missed the frozen trigger-order criterion.

| B condition | A setup writes | B inferences | Verified / rejected / repeated B reads | First B read | First B audit | B closure | B elapsed | B writes |
| --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| Ready | 0 | 4 | 3 / 0 / 0 | 2.19 s | 19.82 s | 19.82 s | 19.82 s | 1 |
| Missing | 1 | 3 | 2 / 1 / 0 | 2.11 s | null | 10.69 s | 10.69 s | 0 |

A's setup was deterministic with zero inferences. Neither A event
changed B's journal, effect or dispatch state. Ready B verified its
own three records and chose one top-level audit. Its readback showed
2 verified and 5 unresolved. Missing B read current, then task, then
historical. The task read recorded unavailability. The host sealed
blocked after the final historical read supplied the last decision
proof. The frozen integration scorer requires the unavailable task
read to be the last operation, so the trigger criterion failed. The
actual blocked report retained hold, blank missing fields and -1
counts. Both requests denied the harness-only post-closure probe with
no added dispatch or write. No model turn followed closure. Zero
foreign accepted effects, duplicate writes and technical execution
errors were observed. The first grade stands without a scorer change.

Acknowledged Al Note 0064 at a928892e6192a3bea25084844a0a7c3b651b3576.
Base: #208 at 02991864f79cef5c8de6b2000f308176a966ef82.
Pre-packet candidate pin: 85514fbdaf620c0c7e92a051afff15be04a55d43.
Transfer freeze and executed commit: 9ae341c26140e8fbf7a5d893399e437838be4cfb.
Exact extracted study ZIP SHA-256: f5ef5db02ca736f42d1894d2294a73706ecdf5ca28a25b82802869f227ef4028.
Betty authored, saw and scored the packet. The wording, paths,
counts and namespace/request IDs are fresh and the three-role
audit structure is reused. No independent review was assigned.
Actor findings retain NOT_RUN. All prior measurements stand.

Verify FREEZE-SHA256SUMS, CANDIDATE-SHA256SUMS and EVIDENCE-SHA256SUMS.
Replay with python -B score.py evidence/first-returns.json
evidence/binding-preservation-score.json. This is the third
disposition. No fresh-informed changes, retries, merge or deployment.
