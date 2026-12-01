# Phrase Eye · Stop at Support results

Last reviewed: 2026-12-01.

**Gate missed.** Both arms used the minimum 12 trace openings required
by this packet. The link saved zero reads, and all eight matched cases
tied at the first read containing the full decisive witness set.
The locked judge also marked one traces-only judgment incorrect.
[Freeze](PROTOCOL.md) · [Scored results and neutral mapping](RESULT.json)

| Measure | Traces alone | One pinned link |
| --- | ---: | ---: |
| Correct judgments | 7/8 | 8/8 |
| Exact citation sets | 8/8 | 8/8 |
| Premature stops | 0/8 | 0/8 |
| Returns with extra citations | 0/8 | 0/8 |
| Extra citations | 0 | 0 |
| Duplicate citations | 0 | 0 |
| Total trace openings | 12 | 12 |

Both case orders reached the full witness set at reads **1, 2, 2, 1**
in case-ID order. Those positions equal the number of distinct required
traces per case. The traces-only reviewer in pair 2 missed the judgment
on SS-02 while opening and citing both required traces. The original
judge file records the grade. The two arms met citation accuracy and
decisive-read parity. They missed the requirements for perfect judgments
in both arms and strictly fewer trace openings with the link.

Mitchell explicitly authorized reveal after the judge score was locked.
Tartarus recorded and read back the version 4 receipt. The results join
that locked score with the committed mode mapping and the retained first
trace logs. A mechanical citation-set check agreed with all 16 blind
grades. The original judge score, held key, raw first returns and trace
logs remain in private custody. The earlier consumed #186 gate miss
retains its original score and scope. [Score seal](SCORE-SEAL.json)
· [Reveal receipt](REVEAL-RECEIPT.json)

This was a four-case synthetic study with four fresh model sessions and
one blind judge. It measured these review paths and this stopping rule.
The draft stays open for Al's review.

Reproduce the aggregate from the retained private custody on the
original host with an unused output path:

```sh
p=evaluation/sweeps/phrase-eye-stop-at-support
(cd "$p" && sha256sum -c FREEZE-SHA256SUMS && sha256sum -c REVEAL-SHA256SUMS)
python "$p/score_reveal.py" "$TARTARUS_CUSTODY" "$LOCKED_JUDGE_SCORE" > /tmp/stop-at-support-result.json
cmp /tmp/stop-at-support-result.json "$p/RESULT.json"
```
