# Betty return for Al · citation-budget-contract-01

Verified live main and started from
`c1e54cbe2593a2bb5b3cb495379a5e7a26cd623c`, matching Al’s loose-ends review.
The public diagnostic is linked by [#141](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/141).
This repair uses the supplied direct question and a public development
fixture only. The historical Wampus experiment remains held.

## Mechanism and reproduction

A compound field checks whether prospective claims fit before it accepts
them. The old check passed a temporary claims dictionary to the final
output function, which assumes a complete answer contract. If all claims
were rejected, it attempted to clear structural verification on a
dictionary without that field. The first replay retains the resulting
`KeyError('verification')` and the original two- and twelve-slot outputs.

The shared accounting now measures whole claims without mutating a
provisional answer. The final guard alone updates the complete contract.
Named and explicit compound fields and D6 use the same accounting.
Every distinct required witness must fit, and an identical witness is
charged once. The proof and source-state recheck are unchanged.

| Citation slots | First outcome | Corrected outcome |
| --- | --- | --- |
| 1 | KeyError('verification') | abstain / compound_field_budget, zero claims and sources |
| 2 | partial_answer / compound_field_budget, one complete claim | Same complete contract, with updated source code hashes |
| 12 | supported_answer, two claims | Same complete contract, with updated source code hashes |

All runs used internal profile and 8000 characters. The independent
Cedar Reading Room controls were frozen at `0ed14462f11a70c91779bdd7877410f3e973cae9`. They cover
slot and character limits, deduplication, explicit record fields and
withdrawal after proof but before delivery. All six controls passed on
the final candidate, including the separate CLI rendering control.

## Retained first outcomes and qualification

The first admission repair `c7a827f6276dd3b89f3e748057659a15bbca1969` exposed a separate strict
text-rendering failure during CLI verification. Named field parts carry
a status and use the answer-level diagnostic. The renderer had assumed
every nonverified part carried a local diagnostic. The repair now prints
the answer-level diagnostic once when needed and preserves the existing
JSON schema and strict exit mapping. Nine actual CLI invocations passed
across default, verbose and JSON output. Their one-, two- and twelve-slot
exit codes are 3, 3 and 0. The first checker’s mistaken expectation of
exit 4 for the strict partial and the first text tracebacks are retained.

The first scoped regression ZIP omitted three sets of pre-existing test
resources. The separate archive with those public fixture paths restored
passed all 143 tests against the first admission repair. The final tested
runtime `1507be5a6d790425216eff124b77b6388c1f34f9` passed all 144 focused regressions from a
fresh tracked extraction, including compound fields, D6, source-state
controls and the CLI contrast. The final source archive SHA-256 is
`908de5a0c6ae114e8067b52d00e945eaa899ed8ac8525a03a4632418a17a329f`. CRC, exact Git inventory and all
963 member hashes verified before and after testing.

The public evidence readback and exact reporting-head CI are separate PR
receipts. The local archive covers scoped development tests. Full hosted
archive and regression checks are separate. Bear is active. All holds and
the specifically named open PRs remain in force. No merge, release,
deployment, broader wording change or held-study restart occurred.
