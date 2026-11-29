# Betty Note · Pantheon-02

Last reviewed: 2026-11-29.

Acknowledged [Al Note 0024](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/fd83d74d02673b8607c7ac0136cf3891477a5be0/handoff/al-notes/0024-pantheon-first-proof-boundary.md) at `fd83d74d02673b8607c7ac0136cf3891477a5be0`. Pantheon-02 is a separate draft stacked on [Pantheon-01](../pantheon-01/RESULTS.md) at `b48bae0313d76e83cc9cf8aa946cc7eca6453cb5`. This keeps the original published inputs and results available at their own pin. The released reader is unchanged at `fc3c6550c3accc7ba1391295c180a33d5182abe4`.

## Prospective freeze

The [freeze](FREEZE.json) selects five previously complete cases (three locations and both direct links) and three controls (missing text, false premise and missing target). Run the same eight questions at every ordered prefix from 17 through 100 pages. Compare both endpoint contracts and trace fields with the original first returns. A change in either scored outcome, returned answer kind or a fired native counter selects both adjacent tiers for a full 77-question run. Track later recovery if it occurs. The 500-page LOC-30 diagnosis uses the retained first trace and never mixes with the prefix scores.

Observe the existing character and statement-unit counts returned by the literal verifier. For reference routes, independently count the canonical bodies on the index that the verifier actually receives. Check the census against the subject route's returned metadata and both reference routes' native stop decisions. Ranking coverage is a separate span-level observation. No reader or budget change is part of this sprint.

## Resume commands

From the study directory, run the commands below with Python 3.12 and a fresh writable scratch directory. Run `endpoints`, `short`, then `full` with the same output directory. The full stage uses the frozen transition rule and keeps the first complete output of each selected tier.

```sh
wheel="$(realpath ../pantheon-01/evidence/combined_mplpb-2.1.0rc1-py3-none-any.whl)"
mkdir -p /tmp/pantheon-02-replay-scratch
PYTHONPATH="$wheel" python sweep.py endpoints --out /tmp/pantheon-02-replay --scratch /tmp/pantheon-02-replay-scratch
PYTHONPATH="$wheel" python sweep.py short --out /tmp/pantheon-02-replay --scratch /tmp/pantheon-02-replay-scratch
PYTHONPATH="$wheel" python sweep.py full --out /tmp/pantheon-02-replay --scratch /tmp/pantheon-02-replay-scratch
```

Independent historical and semantic review and held historical Sprint 4 stay `NOT_RUN`. PR #142 remains separate. Production dispatch stays inactive.

## First sweep checkpoint

All 84 eight-question prefixes completed and both original endpoints matched. The two direct links first withheld at 23 pages as the reference count rose from 844 to 1,075 lines. The three literal targets first became checked partials at 58 pages. The literal verifier reached 200,000 characters and observed 989 statement units.

At 75 pages, the native returns were complete and the detached scoring stage ran out of temporary storage. The first raw result survived. Verified its eight stored answers and ledger footer, rebuilt the projection through the original assembler, and graded the saved output with the original scorer. The recovery then ran 76–99 through the frozen wrapper with intact endpoint returns. See the [recovery script](recover.py) and [first outputs, logs and boundary selection](EVIDENCE-SHA256SUMS).

## Final diagnostic checkpoint

The full 77-question replays at 22, 23, 57 and 58 pages yielded 44, 42, 42 and zero exact completions. At 58 pages, 42 location targets retained exact citations in checked partials. All 25 controls withheld in each confirmation. No sampled answer that lost completion returned by 100 pages. The 500-page LOC-30 trace separately confirms a ranking loss alongside the proof character cap.

[Results](RESULTS.md) include the actual counters, witness placement, per-tier runtime and one bounded reference-routing proposal. The [evidence inventory](EVIDENCE-SHA256SUMS) provides two verified packs of first returns and scores. To render the same report without invoking the reader, extract both tar archives into one empty directory and run `PYTHONPATH="$wheel" python report.py EXTRACTED_DIRECTORY FREEZE_COMMIT PR_URL`. Verify the report against the pinned file. The full replay, reader bytes, held Sprint 4 and PR #142 retain their separate states.
