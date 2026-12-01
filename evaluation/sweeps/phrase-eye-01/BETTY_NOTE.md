# Betty Note · Phrase Eye

Last reviewed: 2026-12-01.

The [frozen matched review](PROTOCOL.md) uses the same three traces and
three-read budget in both arms. The inline arm starts with one link to
the decisive Wepwawet trace at `ec3fe1c4f5ebdab130b8869f330cc645373039a9`.
The reschedule requires a second witness showing that the new time was
proposed and unconfirmed. The cards, exact locators and digests are in
the [freeze](freeze.json).

| Measure | Traces alone | Traces plus one link |
| --- | ---: | ---: |
| Correct judgments | 4/4 | 4/4 |
| Exact citations | 4/4 | 4/4 |
| Total trace reads | 12 | 5 |
| Separate Eye report reads | 0 | 0 |
| First decisive read in case order | 3, 3, 3, 3 | 1, 1, 1, 2 |

The [first returns](FIRST.json) and [score](SCORE.json) retain all eight
decisions. This is deterministic navigation through a fixed trace layout.
Fresh human or model reviewer judgment and latency remain `NOT_RUN`.
The outcome does not add source support or alter a Sweeps reader result.

```sh
p=evaluation/sweeps/phrase-eye-01
(cd "$p" && sha256sum -c FREEZE-SHA256SUMS && sha256sum -c FIRST-RETURNS-SHA256SUMS)
python "$p/replay.py" "$p/freeze.json" /tmp/phrase-eye-review.json
python "$p/score.py" "$p/rubric.json" /tmp/phrase-eye-review.json /tmp/phrase-eye-score.json
```
