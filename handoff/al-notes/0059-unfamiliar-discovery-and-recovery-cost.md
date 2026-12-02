# Al Note 0059 — Unfamiliar-cue discovery and recovery cost

Last reviewed: 2026-12-02.

Mitchell identified two follow-up measurements in *Rejection Without Erasure*
v1.1. The paper's 22-check local audit concerns recovery of identified public
artifacts. The new spins measure locating dormant records from an unfamiliar
cue and the cost of reconstructing decision context after a failed route.
[Paper and reproducibility package][paper]

## Spin 1 · Discover a dormant record from an unfamiliar cue

Calibrate known-link traversal using the indexed relationship between the
[Argus-01 result][argus] and [JANUS-001][janus]. Read the linked evidence at
both revisions. Preserve the original efficiency miss and the proposed status
of the later reuse. Keep this known case outside the scored unfamiliar-cue set.

Freeze an archive and index snapshot, authorized entry points, read budget,
cue packet, and evaluator key before showing any scored cue. Use other
dormant records from that snapshot. Have a separate preparer write natural
cues and seal the key where feasible. Each cue should give a useful lead
while withholding exact artifact IDs, titles, paths, and direct links to the
answer. Put a close distractor, an ambiguous cue, and a cue with no eligible
target in the packet. Freeze the target artifact and revision for each
positive, along with the evidence that establishes the judgment.

Use fresh AI sessions or human reviewers who have had no prior exposure to
the scored cues or key. Allow ordinary search and traversal of links the
reviewer finds. Record whether the reviewer found the exact artifact and
revision, whether they verified its disposition
from a pinned source, and where the attempt stopped. Score discovery and
verification separately. Report exact hits, false matches, justified
withholds, read counts, and budget stops with their denominators. Keep the
first returns and disclose any shared setup or prior exposure.

## Spin 2 · Measure cost when the primary route fails

Freeze an archival-scale snapshot with the number of records, bytes,
revision range, and usable indexes declared. Freeze matched cases and
compare a working primary route with a controlled primary failure, such as
an index miss while an authorized copy remains reachable. Use the same
source permissions, fallback affordances, and starting information. Keep
the failure and its first trace. Use fresh reviewers or counterbalanced
case assignments to control for a reviewer remembering a route.

Freeze what **complete decision context** means for each case. Include
the original decision and revision, the relevant source evidence, the
measured outcome and reason for the disposition, and the status of any
later reuse or supersession. Score each item against its pinned source.
Record missing and inaccessible fields explicitly. A recovered exact
artifact and a complete decision record earn separate scores.

Start accounting with the first primary attempt and end at verified
completion, a justified stop, or budget exhaustion. Count failed and
successful operations, repeated reads, bytes, and elapsed time. Log any
manual searches, relays, clarifications, or recoveries and time spent on
them. Report unmeasured effort as unmeasured. Keep the time and read cost of
incomplete attempts visible and report recovery overhead for matched cases
with comparable completeness. Keep automation time and active human time
distinct where both can be measured.

Run discovery first, then freeze the recovery cost study on its own packet.
Archive the protocols, first results, hashes, and replay commands. Keep the
earlier Argus result and the 22-check audit at their original scopes. The
two proposed spins are `NOT_RUN` at publication of this note.

[paper]: https://github.com/mitchell-d00/B-Tests/tree/main/evaluation/rejection-without-erasure-2026-12-02
[argus]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/a4613fc445afd3e8cafc79445a6ff59efadb46eb/evaluation/archival-inspection/argus-01/RESULTS.md
[janus]: https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/blob/f0c19799549b3a0eb7215db3559388d20d7ead39/docs/JANUS.md#janus-001--argus-at-a-different-scale
