# Software interlock — an architectural observation

Last reviewed: 2026-12-23.

MPLPB is a deterministic software interlock for declared operations under its
control. It can require eligible source evidence for a supported answer and
separately require current authority before dispatching a registered action.
Those are different checks with different meanings.

The mechanical-interlock analogy describes the ordering: check conditions,
then permit the governed transition. It does not establish that software is
permanent, that every host path is mediated, or that hardware protection has
been implemented. The [operational page](../../SOFTWARE_INTERLOCK.md) names
the actual boundaries and deployment assumptions.

## Evidence rather than metaphor

The [observation record](../../../evaluation/software-interlock-01/README.md)
uses the existing native code with authored source records and programmed
local adapters. It pairs a valid local write with cases that should stop
before dispatch, checks citations and controlled revisions, and retains
partial effects with failed/indeterminate records across a fresh process.
The [crosswalk](../../../evaluation/software-interlock-01/claims.json) connects
each statement to test names and states the host assumptions separately.

The original 18-case protocol was declared before execution. Its first setup
blocked at an import error; the first executed run remains 12/18. The repaired
fixture uses 19 cases, including one explicitly posthoc control preserving the
original unsupported wording. It does not turn that input into an allowed
operation. The [report](../../../evaluation/software-interlock-01/REPORT.md)
keeps these stages separate. Earlier
[executable-gate measurements](../../../evaluation/comparative-tests/executable-gates/REPRODUCTION.md)
and [open Cast software checks](../../../evaluation/open-cast-gates/REPORT.md)
retain their original dates, fixtures, failures and scopes. This note does
not rename those measurements as a new comparison or independent review.

## What a passing result would establish

Passing controls would support the narrow observation that the named native
interfaces enforce the declared conditions on these inputs, preserve permitted
outcomes, and retain failed or uncertain execution state. An assertion failure
is a retained discrepancy, not permission to alter native rules to fit the
case. See the [actual result report](../../../evaluation/software-interlock-01/REPORT.md)
for the measured outcome rather than treating this description as a pass.

These are finite developer-authored component observations. They do not
establish external truth, a complete host security boundary, independent
human usefulness, universal request coverage, comparative AI accuracy,
hardware assurance or novelty. Source support, authorization, observed
effects and host protection stay separately labeled.

The name is optional. Someone may adopt the native reader, the work gate or
another [MPLPB / Nabu component](../the-package/README.md) with its own
prerequisites; the metaphor grants no new capability or permission.
