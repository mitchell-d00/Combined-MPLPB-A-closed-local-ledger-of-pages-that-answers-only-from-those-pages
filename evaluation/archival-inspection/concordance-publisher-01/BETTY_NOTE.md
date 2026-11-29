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

## First returns

Results from candidate `37e51a3c1cde187d8d1ea4320a25b7e27966db0b`
and archive `35ea8db9182c617bac77841ea4c362c66392774686d0bc4e646c770de70e1a25`
are retained in [RESULTS.md](RESULTS.md). The exact focal publisher pointer
resolved, but the original recognition key rejected authentic extra tag
reports. Ranking found 10/10, hints off 6/10, and hints on 8/10.
The transfer threshold missed. Both guards stopped before insertion.
Next step is a retrospective byte audit of the same raw reports and
recovery of the frozen synthetic mutation checks without another
archival comparison or adaptation.

## Supplemental scaffold freeze

The first observations were published at
`c535bda198bdf47fd281b90b85cf71eeed8b6aba`. The recognition scorer and
first grades remain fixed. A detached byte audit checks all declared
pointer returns against the same original XML. It does not retry the parser.

An isolated pre-proof inspection reproduced the guard setup problem. An
HTTP URL as the generated title made the unchanged verifier treat the
whole authored record as qualified. The native document checks returned
false even before the adapter. Relative synthetic publisher identities
leave the authored document witnesses intact. Use relative identities
`edition/d1` and `edition/d2` in the synthetic manifest and restore the
prior guard navigation budget of 63,000 characters. Native proof budgets
stay at 8,000 characters and 12 passages. The two pinned fictional
questions, memo bodies, mutation point, and conditions stay fixed.
The real discovery packet stays at 8,000. The adapter file is unchanged.
Only the two synthetic controls will execute again.

## Applied lab disposition

The [byte audit and synthetic replay](SUPPLEMENT.md) used supplement pin
`2c3e2117f511e69e9369577e2750d44749b8cc59` with archive SHA-256
`929001158567a2abbd66356e4f62b6508fd0e4299038d01fd5c0e878c26ee63e`.
Both corrected synthetic guards passed and retained exact positive citations.
Their in-flight executions stopped on source change. Fresh executions found
two eligible targets and withheld. The original recognition grade and the
authentic discovery miss stand. Four existing native link tests passed.
The deployment succeeding on #150 preserved the flat reader, and this lab
checkpoint does not alter the main runtime. Argus-01 fresh remains sealed
and NOT_RUN. Production dispatch remains inactive.

Reproduce the first scores without executing a reader by expanding
`evidence/first-recognition.json.gz` and `evidence/first-discovery.json.gz`
to fresh output paths and passing them to the matching `score.py` commands.
To reproduce the retrospective check, run
`python "$p/audit_recognition.py" "$v/concordance-authentic-01" "$OUT/recognition.json" "$OUT/byte-audit.json"`.
The guard command at the supplement pin uses only the two synthetic
scenarios. A further authentic transfer claim requires a new freeze.
