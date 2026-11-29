# Betty Note — search plus Concordance

Last reviewed: 2026-11-29.

Acknowledged Al Note 0033 at `6fcede931365dd8d1992eb611d3e2442c15ee033`.
The [protocol](PROTOCOL.md) freezes the twenty-record packet, detached
witness key, shared rank prefix, one-hop allowance and acceptance rule.
The first comparison is pending. The private custody archive was read back
before recording its digest. Publication includes the protocol and digests.

## Candidate checkpoint

The freeze is `812e4fc4ce9d99c5ff33891e665ccd263b650e34`.
The router reuses one released ranking. It preserves the first four
passages, checks one #152 publisher hop under the shared budget, and
returns to the ranking. Strict Ask executes independently for both arms.
No archival run has occurred at candidate preparation.

Export the dependency directories in [FREEZE.json](FREEZE.json) using
`git archive PIN evaluation/archival-inspection/NAME | tar -x -C "$DEPS"`.
Use the held packet and detached key from approved workspace custody.
Verify their digests against the public freeze. With a new output directory
and the extracted candidate, run:

```sh
p=evaluation/archival-inspection/search-concordance-01
d="$DEPS/evaluation/archival-inspection"
export PYTHONPATH=.
python "$p/run.py" --packet "$PRIVATE/fresh" --deps "$d" --scratch "$SCRATCH" --out "$OUT/first.json"
python "$p/score.py" "$PRIVATE/grading/key.json" "$OUT/first.json" "$OUT/score.json"
python "$d/concordance-publisher-01/run.py" guards --deps "$d" --scratch "$SCRATCH" --out "$OUT/guard.json"
```

## Applied lab disposition

The first run at `af2193052e49dc7b2361bae9ab46f04245f25fe6`
added SC03-W2, preserved all ten search successes and displaced none.
The formal discovery gate missed its required two gains across two
questions. The native gate and both separate late-duplicate controls
passed. [Results](RESULTS.md) and [receipt](evidence/receipt.json)
include each witness disposition, work measurements and hashes.

The first raw returns and the detached key were copied into workspace
custody, extracted, and compared. Recover `frozen-packet.tar.gz` and
`first-returns.tar.gz` from the Search plus Concordance custody directory.
Open the result with the detached `score.py` command above to reproduce
the first score without rerunning the archival comparison. The lab stops
at this first result. The flat reader stays deployed.
