# White Rabbit — Tartarus relay rehearsal

Last reviewed: 2026-12-04.

White Rabbit is Book Club’s local dummy rehearsal of the existing Tartarus
turn gate and a small role-specific ZIP adapter. It does not establish a live
blind book evaluation or independent chat-to-chat custody.

![A pale rabbit with a pocket watch and book on a terracotta tablet](assets/white-rabbit.webp)

The illustration is a visual memory aid; it is separate from the test evidence.

## Retained result

At source revision `cbcfd2753af8db4f8b4494da401259b12336438c`, the adapter
reused `evaluation/comparative-tests/tartarus-01/turn_gate.py` and
`evaluation/comparative-tests/tartarus-01/role_process.py` without changing
their access policy. The first frozen candidate passed 15 checks and stopped
at check 16: its test expected `access_denied` for a forged actor field,
while the existing schema returned `invalid_request`. No key was exposed
and the state stayed unchanged. Twenty-four checks remained `NOT_RUN`.

The second candidate changed that one expected response to match the already
frozen Tartarus contract. It was archived before execution and matched all
40 declared dummy checks. The first failure was retained, not relabeled.

| Record | SHA-256 |
| --- | --- |
| First candidate archive | `3e2d3b38347781d90497b3b63d475defff07b0eb78a05d86a7a1026d93cb0d01` |
| Corrected candidate archive | `6ac6da151bf888ded9b078784c70efcf180221d82b3cc20d4818cf0b98ff4132` |
| Local evidence ZIP | `8eb77c788ffa238499ed37e141f2bfb6716128342f4849c8fee89cedf725ae2e` |

## What the controls observed

The trusted relay checked archive inventory, hashes, run/recipient bindings
and first-return bindings. Restricted synthetic workers could not read the
key as a subject, inspect the runner’s mapping as a judge or open the actual
SQLite store. Early score/reveal, altered returns, incomplete coverage and
replacement returns were rejected. The trusted launcher, rather than a
caller-supplied request field, bound the role identity.

A broker interruption after return commit recovered its exact sealed receipt.
An interruption before score commit rolled back and then sealed once. The
completed synthetic subject was not repeated. An explicitly simulated dummy
reveal returned the committed values. These were local fixture/process checks,
not a native reading benchmark or calls to independent judges.

## Limits and continuation

The host administrator controlled the launcher and store. A role name is not
a credential. Independent session custody, live Book Club answering/judging
and independent semantic review remain `NOT_RUN`. The historical Tartarus-03
private-credential block keeps its own dated status.

The next Betty spin is [fresh Book Club handoff preparation](BOOK_CLUB.md).
It must test any real answering adapter’s isolation with dummy inputs first;
the restricted synthetic worker is not automatically a D10 execution runtime.
A new blind uses fresh questions, a subject-only ZIP, verified first returns,
a later judge-only ZIP and a sealed score before an authorized reveal.
[TeamBuilding’s two-ZIP relay](TEAMBUILDING.md#blind-tartarus-across-separate-sessions)
keeps the human relay and visibility policy explicit.

The counts above were checked against local frozen evidence. Listing their
hashes does not publish the full local evidence or establish new custody.
