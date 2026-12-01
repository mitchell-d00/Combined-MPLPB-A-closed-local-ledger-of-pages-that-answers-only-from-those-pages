# Tartarus direct handoff

Last reviewed: 2026-12-01.

Mitchell directed Tartarus transport before any reviewer opened the
frozen packet. The four cases, rubric, gate, review wording and
assignments retain their original commitments. Each subject has a
separate TurnGate store and a host-bound local role endpoint. The
broker verifies the packet SHA-256 at claim. The client independently
checks it against the assigned digest. The subject submits its first
return through that endpoint and can reconcile the durable receipt
from a fresh client process. Reviewer trace openings stay in runner
custody.

After all four subject seals, the runner builds one judge ZIP with
the frozen deck, key, rubric, neutral first returns and score
template. The judge endpoint checks the archive and seals the score
against the committed neutral return set. The mode mapping stays
sealed until Mitchell explicitly says to reveal. Runner and judge
receipt checks use the same published Tartarus-01 gate. No actor is
accepted from a request field.

The direct-access check uses a dummy packet in a separate session
first. This is a same-Cloud lab transport. The host account can
manage the endpoints and protected files. External network access,
independent private identities, and recovery after loss of the entire
Cloud environment are outside the checked scope.

Use the assigned endpoint, expected archive hash and original output
path. For an interrupted client, query the existing receipt before
resubmitting.

```sh
python "$TARTARUS_CLIENT" "$TARTARUS_ENDPOINT" resume
```
