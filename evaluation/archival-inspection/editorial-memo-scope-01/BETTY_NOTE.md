# Betty Note — editorial memorandum scope

Last reviewed: 2026-11-29.

Al Note 0035 was read at `3c17fcb4a7141d7a340da8483eeacd93eceb5362`.
Two previously missed #155 questions reached exact cited support
after a faithful canonical rewrite in their frozen snapshots. The
third asks for corroboration of a particular claim. A pointer-only
rewrite would drop that condition. The first #155 grade stays fixed.

The narrow development comparison tests one descriptive source binding.
The existing pointer verifier and rankings stay fixed. The frozen
private pair archive and first diagnostic outputs have separate
public hashes. Independent fresh authoring is separate from development.

The development contract, independent fresh packet, budgets and scorer
are pinned in [FREEZE.json](FREEZE.json). The separate reviewer used
only public FRUS TEI and its canonical projection. The implementer
has the fresh seal and counts. No fresh wording, witness span, or
expected answer was opened at this checkpoint.

## Candidate

The combined freeze is `0dba81595882ccf02f102941304b3ff9e7df21ec`.
The candidate binds author, recipient, printed date and literal subject
from one complete outgoing editorial question. It verifies those fields
on the eligible source before the existing pointer and target proof.
No fresh question or key was opened while writing this candidate.

From an extracted candidate, use [pinned Pantheon helpers](FREEZE.json)
and the private development or fresh operator directory:

```sh
p=evaluation/archival-inspection/editorial-memo-scope-01
d="$DEPS/evaluation/archival-inspection/pantheon-01"
PYTHONPATH=. python "$p/run.py" --packet "$PACKET" --deps "$d" --scratch "$SCRATCH" --out "$OUT/candidate.json"
python "$p/score.py" "$KEY" "$OUT/released.json" "$OUT/candidate.json" "$OUT/score.json"
```

Capture both first returns before opening the fresh key. Replay #154
through its original runner and compare the saved answer contracts.
