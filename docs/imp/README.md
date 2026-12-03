# Imp’s public turn ticker

Last reviewed: 2026-12-03.

Imp’s job is to keep published turn receipts visible as the work moves. A receipt
records an assignment, acknowledgment, work start, return, review, block or stop.
It names the actor, turn, UTC observation time and immutable source evidence.
It reports what was recorded; it grants no authority and does not prove that a
process is still running.

The live feed is `events.json` on the separate `imp/public-turn-feed` branch of
this repository. [Read the feed](https://raw.githubusercontent.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/refs/heads/imp/public-turn-feed/events.json).
Its branch commits preserve earlier receipts without requiring a main merge or
Nabu rebuild for each update. Nabu refreshes the public feed while its ticker is
open. Browser polling, network and GitHub caching introduce delay; this is near
real time for published receipts, not monitoring of private sessions.

## On each public turn change

An authorized writer prepares only the open, sourced receipt, then runs:

```sh
python -m tools.imp_ticker publish --event /path/to/public-turn.json
```

Read-only Al/Outside roles return the receipt to the human or an authorized
writer for manual relay. Their role name does not grant write access. An agent
does not claim the ticker updated until the command returns the verified remote
commit. A concurrent push conflict stops; reread the feed before any deliberate
new attempt. Duplicate identical IDs are idempotent. An altered first receipt is
rejected; use a new correction ID and retain the old record.

Receipt format:

```json
{
  "id": "example-review-return",
  "turn": "example",
  "actor": "Al",
  "phase": "returned",
  "observed_at": "2026-12-03T18:38:53Z",
  "summary": "Example only; replace with an actual sourced public event.",
  "evidence": ["https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/commit/362476e7a3c33ccc924ce3b7c89366f1984e0fb3"],
  "visibility": "open"
}
```

The example is not a real assignment. Phases are `assigned`, `acknowledged`,
`working`, `returned`, `reviewed`, `blocked`, `stopped`, `closed`, and
`awaiting_decision`. `observed_at` dates the observation, which can be later than
the source event. Sequence numbers order publication. Late imports do not rewrite
history. SHA-256 chaining detects accidental edits, but is not independent
authentication of an event’s meaning or its human authorization.

## Eyes closed before input

Only explicitly open receipts belong here. Held packets, keys, mappings, hidden
judgments and revealing metadata must stay out before the receipt is prepared.
Blind roles do not read this feed unless their frozen protocol permits that exact
neutral view. Schema validation is not a semantic redaction boundary or a claim
of implemented blind access control. See [Imp’s scope](../../handoff/IMP.md).

`handoff/IMP_TICKER.json` is the release’s dated bootstrap copy. The live branch
can advance separately. Check the branch head and last successful refresh rather
than treating the packaged copy as current. On failure the display retains its
last verified receipts and labels the refresh failure. No event means unreported
state, not inactivity or completion.

Check software boundaries with `python -m unittest tests.test_imp_ticker -q` and
check a feed with `python -m tools.imp_ticker check --feed PATH`.
