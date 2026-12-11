# Preserve the original historical harness while supporting Python 3.8

The first hosted publication head `cc72cccef9cc02211ddea75b2dcd61b350e7d7ab`
failed the historical acceptance job before any question ran. A compatibility
edit had changed a file bound by the original seal. That rejection was correct.
The native34 results at their exact pins remain distinct from release acceptance.

The repair restores `tools/unprepared_challenge.py` and
`tools/unprepared_sources.py` byte-for-byte from main
`6f6589562f72b5ac28252cae60603d944a0ee121`. No original question, expected answer,
seal, importer hash, harness hash, source permission or acceptance criterion is
changed. A separately pinned native compatibility layer supplies Python 3.8's
missing `Path.is_relative_to` predicate using the original `relative_to` behavior.
It installs only when absent; an existing standard method is never replaced.
This runtime bridge is explicit, rather than an exception to the old source seal.

The unchanged historical 22-question acceptance script now passes, including
its original CSV transitions and citation audit. The same 12 abstentions,
4 supported answers, 3 conflicts and 3 partial answers remain; this is preservation,
not an accuracy gain. Focused restoration controls pass43 tests on Python3.12
and49 on Python3.8. A new unit guard compares both frozen file hashes against
every original public seal so this boundary is checked before long CI runs.

First hosted logs, restored hashes and separate retests are in `frozen-repair/`.
The earlier packet remains published unchanged. The next repair packet and
native runtime pins are separate receipts. Original studies and all holds remain.
