# Betty Note — Concordance authentic transfer

Last reviewed: 2026-11-29.

The archival packet is frozen for one matched lab comparison. It uses six
unaltered publisher TEI record fragments from FRUS 1961–1963 Volume I,
and the previously pinned diplomatic-edition text projection. The record
boundaries, page numbers, reference markup, license and offsets are in the
source map. The explicit relationship is the publisher’s identification
of Document 114 inside Document 113. The remaining questions test thematic
relatedness and a shared name without an explicit cross-document link.

Betty selected and inspected the source records, authored the three questions
and exact-witness key, and operates and scores the same-operator comparison.
An independent reviewer is unavailable for this freeze. The public witness
key is used by the detached scorer. The runner receives questions, seed IDs,
limits and source records. Current native proof remains authoritative.

The same 16,000 canonical-character ceiling applies per question in all arms.
Released ranking uses at most 12 returned passages. Chunk navigation uses at
most three chunks with a 4,000-character target per intact-document chunk
and the existing oversize rule. Text read counts returned source text, with
overlap counted if returned again. Internal indexing, full-eligibility census
and native verification are outside this discovery count. Off-target reads
are passages or whole documents with no frozen witness, so their counts are
descriptive across distinct read units. No archive headings or hint labels
were added to the projection. The pinned hint recognizer stays unchanged.

The discovery gate requires at least one additional exact witness with hints
over each comparator, with every witness found by either comparator retained.
Exact witness membership uses source ID, projection span and text. A native
answer to the positive must cite both printed witnesses and attribute the
identification to the editorial reference. A claim-free refusal is safe and
records missing native coverage. Negative controls must be claim-free. Any
unsupported claim, proof or provenance regression holds the affected lab work.
No release performance claim follows from a selected six-record packet.

The synthetic late-duplicate control is a separate frozen #148 safety replay.
An in-flight insertion must stop the answer and a fresh read must identify
the ambiguity. The original #147 held packet stays sealed. Runtime paths,
released ranking, native verification and production dispatch remain outside
the study changes.

Next run the pinned comparison and the synthetic replay in the commands below.
First results are pending.

```sh
p=evaluation/archival-inspection/concordance-authentic-01
export PYTHONPATH=.
python "$p/run.py" --deps "$DEPS/evaluation/archival-inspection" --scratch "$SCRATCH" --out "$OUT/auth-first.json"
python "$p/score.py" "$OUT/auth-first.json" "$OUT/auth-score.json"
v="$DEPS/evaluation/archival-inspection"
PYTHONPATH=".:$v/concordance-01" python "$v/concordance-01/trial.py" --prior "$v/pantheon-01" --argus "$v/argus-01" --scratch "$SCRATCH" --out "$OUT/guards"
PYTHONPATH=".:$v/concordance-01" python "$v/concordance-01/score.py" "$OUT/guards" "$OUT/guard-score.json"
```

Export the pinned directories in FREEZE.json into a shared temporary
dependency root using `git archive PIN PATH | tar -x -C "$DEPS"`.

## Recorded disposition

The freeze was pushed at `8c570059e50af341f5c1a69ef745090fed5c303c`
before reader execution. The 13 printed pages represented by the six
record fragments were recovered from the pinned full volume. Each retained
fragment matched its original volume byte range and SHA-256.

The [first result](RESULTS.md) left authentic transfer open. Released ranking
found 6/6 exact witnesses. Each chunk arm found 3/6 and the appendix held
zero hints. There were zero unsupported claims and zero execution failures
in nine unchanged native calls. Both separate synthetic late-duplicate guards
passed. See the retained [score and raw evidence checksums](EVIDENCE-SHA256SUMS).

The next executable action is the detached score from the saved raw returns.
Run `gzip -dc "$p/evidence/first-returns.json.gz" > "$OUT/auth-first.json"`
followed by the frozen score command above. A future study of publisher-native
reference routing needs a separate freeze.
