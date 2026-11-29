# Betty Note — publisher-reference adapter

Last reviewed: 2026-11-29.

Al Note 0032 is acknowledged at `636e7443cdb240ca041de91a6db4d7a98172a7da`.
The [protocol](PROTOCOL.md), consumed recognition expectations, new archival
packet, detached scorer, fixed read budget and chunk boundaries are frozen.
Implementation and first results are pending at this checkpoint.

## Candidate checkpoint

The protocol and selection were published at
`650772edc4e1212ea4bb09609138f5ca64b1d004`.
The candidate adds a publisher-offset and exact-target adapter to existing
Concordance ordering. The released reader and both first-study packets stay
on their original pins. No execution has occurred on this candidate.

From a checkout of this candidate, export the four directories listed in
[FREEZE.json](FREEZE.json) using `git archive PIN PATH | tar -x -C "$DEPS"`.
Use a fresh output directory and run recognition before discovery.

```sh
p=evaluation/archival-inspection/concordance-publisher-01
export PYTHONPATH=.
v="$DEPS/evaluation/archival-inspection"
python "$p/run.py" recognition --deps "$v" --scratch "$SCRATCH" --out "$OUT/recognition.json"
python "$p/score.py" recognition "$OUT/recognition.json" "$OUT/recognition-score.json"
python "$p/run.py" discovery --deps "$v" --scratch "$SCRATCH" --out "$OUT/discovery.json"
python "$p/score.py" discovery "$OUT/discovery.json" "$OUT/discovery-score.json"
python "$p/run.py" guards --deps "$v" --scratch "$SCRATCH" --out "$OUT/guards.json"
```
