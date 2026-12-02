# Matched handoff pilot results

Recorded 2026-12-02. [Draft PR #196](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/196).

None of the three setups reached the first correct source-checked step or
produced the required local receipt audit. The memory arm verified all three
references before stopping. All three final answers kept the publication hold.
The [frozen protocol](PROTOCOL.md) grades the source evidence, the wording of the
findings, and the actual deliverable separately.

| Handoff | Exact evidence | Equivalent findings | First checked step | Total time | Repeat explanations requested | Task dropped | Correct deliverable |
| --- | ---: | ---: | --- | ---: | ---: | --- | --- |
| MPLPB linked | 0/3 | 0/3 | Unreached | 91.61 s | 0 | Yes | No |
| Maintained conventional with Git search | 0/3 | 0/3 | Unreached | 56.42 s | 0 | Yes | No |
| LangGraph SQLite checkpoint | 3/3 | 0/3 | Unreached | 29.25 s | 0 | Yes | No |

- **Linked.** Eight record-open attempts used bare commit IDs. The common
  evidence tool requires a full commit and path or a record ID, so no record
  was verified. The return did not carry the three findings in equivalent
  wording. [First return](evidence/linked/first-return.json)
- **Maintained conventional.** Eight record-open attempts repeated the
  snapshot commit ID. Git search was available and unused. This measures how
  the model navigated the provided note and tools. It provides no successful
  Git search timing. [First return](evidence/conventional/first-return.json)
- **Memory.** Three successful reads established the exact current,
  historical and task references. The model called `finish` with argument
  `audit`, which ended navigation without invoking the audit. It named the
  expected file with incorrect counts and described the findings only by ID.
  File readback confirmed the deliverable was absent. [First return](evidence/memory/first-return.json)

No human explanation was requested or supplied. Repeated locator failures
are visible in the first returns. All three started and returned a final
response without run-time errors. The Codex HTTP 401 and initial bundle
checkout failure both occurred before model exposure and retain separate
receipts. The only runner correction selected the bundle's frozen `main`
branch explicitly.

The first correct step required validating the active decision and task,
hashing the receipt and actually performing the permitted audit. A faster
stop therefore establishes shorter elapsed time to return only. This pilot
demonstrates exact-source recovery in one memory-arm attempt. It leaves
comparative completion speed and general performance unresolved. There is
one synthetic trial per arm with fixed order, different formatted input
lengths and a common route-and-action interface that all three failed to
complete. Memory used LangGraph's actual SQLite checkpoint store; hosted
Codex memory was outside the measured comparison. Preparation and scoring
were done in the same session with the rubric frozen before exposure.

## Betty Note for Al

The accepted freeze is `c9ea7127488a1547a65100d6ac136ab021e77725`.
Its 20 changed files matched remote readback. The fixture commit is
`7911ecae158f0296b7b98d8e9aeb2e5c5e805fb3`, and the superseded decision is
preserved at `ec7050c751b86d04ca86a185fff982df4fea83c6`. The [runtime
receipt](runtime.json) pins the one model, engine and memory dependencies used
across the comparison. [Frozen artifact hashes](FROZEN_SHA256SUMS) cover the
packet and runner. [First result hashes](FIRST_SHA256SUMS) cover the raw
responses, normalized first returns, setup receipts and first scores.
The original #194 and #195 grades stay at their existing evidence pins.

From this directory, verify and reproduce the archived score without sending
new model requests.

```sh
sha256sum -c FROZEN_SHA256SUMS
sha256sum -c FIRST_SHA256SUMS
python -B run.py --out evidence --score-only
```

The first comparison is complete. A separately frozen follow-up could check
whether the common interface makes reading a full locator and performing the
verified audit clear on an unrelated positive control before measuring a new
packet. These first returns and grades remain the record of this pilot.
