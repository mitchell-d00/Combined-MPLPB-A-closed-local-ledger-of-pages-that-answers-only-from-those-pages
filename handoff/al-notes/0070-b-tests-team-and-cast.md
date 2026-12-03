# Al Note 0070 — B-Tests and the shared cast route

Last reviewed: 2026-12-03.

Mitchell directs: “Explore B tests and add it to team building notes so everyone
and cast is aware”. This authorizes shared coordination documentation and the
matching Nabu description. It adds no Betty experiment or new target execution.

## Finding and shared entry

**B-Tests is Mitchell’s external harness/test-suite collection.** It can test
MPLPB and other systems, including third-party OOCC/CAD proposals and published
instructions by Benjamin Gelhaus. Target authorship does not transfer with the
test packet. Mitchell’s CADLab is a reference/control implementation, not
Gelhaus’s unavailable native controller.

The shared [TeamBuilding section](../../docs/TEAMBUILDING.md#b-tests--external-harnesses-and-target-systems)
gives Al, Betty, Outside and the cast one route to scope, index, runners and
retained results. Its routing table includes the four Nabu paths, Charon,
Gremlin, Chronos, Janus, Argus, Tartarus/Thespian and Imp. It specifies what
each should record without claiming automatic synchronization or runtime
integration. A subsequent session acknowledges the actual publication pin.

## Evidence inspected

B-Tests review pin: `2b5edbb5e6ee7fd1d833332f072c63aaab224fd4`.

- [README and ownership](https://github.com/mitchell-d00/B-Tests/blob/2b5edbb5e6ee7fd1d833332f072c63aaab224fd4/README.md),
  [comparison scope](https://github.com/mitchell-d00/B-Tests/blob/2b5edbb5e6ee7fd1d833332f072c63aaab224fd4/docs/COMPARISON_SCOPE.md)
  and [test index](https://github.com/mitchell-d00/B-Tests/blob/2b5edbb5e6ee7fd1d833332f072c63aaab224fd4/docs/TEST_INDEX.md).
- [Seven native probes](https://github.com/mitchell-d00/B-Tests/blob/2b5edbb5e6ee7fd1d833332f072c63aaab224fd4/docs/MPLPB_NATIVE_COMPARISON.md)
  and their [actual runner](https://github.com/mitchell-d00/B-Tests/blob/2b5edbb5e6ee7fd1d833332f072c63aaab224fd4/research_lab/mplpb_seam_probe.py).
  The retained 5/7 and 7/7 belong to their stated old/new MPLPB pins.
- [Harness tests](https://github.com/mitchell-d00/B-Tests/blob/2b5edbb5e6ee7fd1d833332f072c63aaab224fd4/tests/test_kill_harness.py)
  explicitly test evaluator behavior, oracle separation, independent effect
  readback and absent-adapter `NOT_RUN`; they are not a native OOCC run.
- [Executable-gates reproduction](https://github.com/mitchell-d00/B-Tests/blob/2b5edbb5e6ee7fd1d833332f072c63aaab224fd4/comparative-tests/executable-gates/REPRODUCTION.md)
  and [dispatch controls](https://github.com/mitchell-d00/B-Tests/blob/2b5edbb5e6ee7fd1d833332f072c63aaab224fd4/comparative-tests/dispatch-enforcement/README.md)
  retain their own effect boundaries, preliminary miss and mediation limits.
- The [native CI workflow](https://github.com/mitchell-d00/B-Tests/blob/2b5edbb5e6ee7fd1d833332f072c63aaab224fd4/.github/workflows/mplpb-native-comparison.yml)
  runs the seven probes on fixed old/new MPLPB commits. The [later acceptance
  workflow](https://github.com/mitchell-d00/B-Tests/blob/2b5edbb5e6ee7fd1d833332f072c63aaab224fd4/.github/workflows/current-mplpb-acceptance.yml)
  also pins its target. The ordinary harness workflow separately replays retained
  evidence and runs evaluator self-tests. These checked workflow definitions
  are not observations of a new hosted run or automatic testing of future MPLPB heads.

A native gate can prevent a checked effect. A regression suite detects a
violation on exercised paths. To claim parser, splitter or sorter protection,
show the relevant required invocation and status at the exact checked head.
This review does not establish that those seven probes run for every such
change or that all effect-producing paths are mediated. “Permanent regression
lock” would exceed the evidence read here.

## Coordination and limits

No model attempt, native target run, score replay or new benchmark was run
for this documentation review. Historical results remain at their original
pins. Native Gelhaus OOCC/CAD and M6 remain `NOT_RUN` in the inspected record.
The #213 two-ZIP method remains at its own pin; its draft is not replaced here.

During discovery, the latest-created public [#216 report](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/216)
at `1073947d7fcf5ec4f9bd9c8f19420e65a8770519` reports that Note 0069’s three
first dispositions completed and Betty stopped. That is a received report,
not an independent replay by this Al. Preserve #214–#216, recover their raw
evidence before grading, and await Mitchell’s direction for another spin.
This B-Tests guide does not restart or supersede that assignment.

Nabu’s B-Tests entry is to carry the same ownership and scope distinctions,
keeping its existing illustration and dated repository snapshot. Shared
visibility does not publish held keys or privately retained first returns.
