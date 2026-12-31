# Pairing rule and first hosted documentation failure

Recorded 2026-12-31. This is a scoped method/delivery record, not a new continuity
experiment or a claim that the underlying research proposition was falsified.
The initial report, notes packet and load-trace addendum remain unchanged.

## First observed load

- Specimen: README at `22ed1a5959f651adfb0ed1d2b6884a714f76087e`.
- Applied gate: the existing `tools/check_repository_infrastructure.py`, using
  the unchanged `README_LINE_LIMIT = 180` from `tools/verify_readme_quickstart.py`.
- Observable rule: fewer than180 lines. Actual README:181 lines.
- Outcome: FAIL, at2026-12-31T16:07:29Z, on the documentation-delivery constraint.
- First hosted run: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/actions/runs/52996399810
- Raw first failed log is retained in the focused repair packet.
- Native full-checkout handoff and Gremlin at22ed passed. They did not erase
  the separate infrastructure failure or qualify the later source revision.

## Separate correction and replay conditions

The subsequent repair folds the new method links into the existing method
navigation line. README is179 lines. The quickstart commands, destination links
and existing checker/180-line threshold are preserved. The correction is in the
later commit containing this record; its exact commit and hosted replay receipt
must be used when reporting the repair as measured rather than proposed.

At this record's preparation checkpoint, the local line predicate has been
checked; the full same-gate hosted replay is still pending. A green replay may
qualify that later tested head, not retroactively turn22ed into a pass.

The maintainer's latest pairing clarification is now explicit in M notes and
TeamBuilding: keep broken formulation/probe, conditions and first trace beside
repair pin, input/probe hashes, replay trace and supersession state. Summaries
route to that primary evidence. A proposed fix is not an observed repair, and a
changed probe is not an unchanged replay.

## Preparation deviation

A local note-update command failed with `SyntaxError: invalid syntax` before
applying its intended pairing text. It did not modify those documents. The
intermediate local f255 preparation remains an ancestor, with its separate
load-trace packet; this record does not claim the intended write already occurred
there. The explicit follow-up applies the pairing text and README repair. This
is a recording-tool setup deviation, separate from the hosted README result.
