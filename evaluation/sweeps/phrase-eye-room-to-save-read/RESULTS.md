# Phrase Eye · Room to Save a Read results

Last reviewed: 2026-12-01.

**Frozen gate missed.** Both arms used ten trace openings to reach all
required witnesses. The link saved zero reads. All eight matched cases
tied on the first opening by which the full decisive witness set had
been read. [Freeze](PROTOCOL.md) · [Revealed mapping and results](RESULT.json)

| Measure | Traces alone | One pinned link |
| --- | ---: | ---: |
| Correct judgments | 8/8 | 8/8 |
| Exact citation sets | 8/8 | 8/8 |
| Premature stops | 0/8 | 0/8 |
| Extra citations | 0 | 0 |
| Total trace openings | 10 | 10 |

The link arm reached the full decisive set **earlier in 0**, **tied in 8**,
and **later in 0** matched comparisons. No matched comparison was
incomplete. In both pairs, each arm reached full decisive evidence on
reads 1, 2, 1 and 1 in case-ID order. Those positions equal the minimum
distinct witness counts for these cases. Although the packet offered
five traces per case and varied the positions of the decisive traces,
reviewers in both arms chose only required traces in this run.

Both arms met the frozen judgment, citation and stopping requirements.
The study missed the requirement for strictly fewer total reads with
the link. The finding applies to four synthetic cases and four fresh
model reviewers using the same useful trace titles and a blind judge.
The prior #187 packet remains consumed at its original results.

Mitchell explicitly authorized the reveal. Tartarus advanced to version
4 and returned the same receipt on readback. The scorer verified the
locked grade file against that receipt, then joined the committed mapping
to the retained first trace logs. A mechanical citation-set check agreed
with all 16 blind citation grades. The original score file, returned ZIP,
held key, raw returns and logs remain in private custody.
[Live two-ZIP score seal](SCORE-SEAL.json) · [Version 4 reveal receipt](REVEAL-RECEIPT.json)

Reproduce the aggregate from the retained private custody on the
original host. Use an unused output path.

```sh
p=evaluation/sweeps/phrase-eye-room-to-save-read
sha256sum -c "$p/FREEZE-SHA256SUMS"
(cd "$p" && sha256sum -c REVEAL-SHA256SUMS)
python "$p/score_reveal.py" "$TARTARUS_CUSTODY" "$LOCKED_JUDGE_SCORE" > /tmp/room-to-save-read-result.json
cmp /tmp/room-to-save-read-result.json "$p/RESULT.json"
```
