# Mnemosyne 0075 · Turn 4 first disposition

**PASS: 8/8 frozen cases matched.** Unchanged recovery baseline. Four clean controls and four real interruption-and-resume cases.

Independent raw readback records 32 native setup calls,
8 intended setup output writes,
4 returned current-report completions,
4 report observation records,
10 restores, 3 byte-changing
recovery journal updates, and 2 durable
observations from interrupted calls. Returned current success and a durable
interrupted observation are separate. First per-case outcomes and actual
process commands, intervention snapshots, checks, and returned bytes are
in the scored evidence. Covered scope is the C-pinned local host audit,
direct and restored report boundary. No new model or production effect.

Note `ad12821a36d15836501f4c016f98ab4282844c20`. Predecessor `601b5fb650ac84c3585093168cce22abf02f9fd1`.
Executed freeze `5f01a03f0febf3f93db4205693cab529b7ec920a`. Extracted scoped archive SHA-256 `ee67cbcd14f292c24f47becabcff18e379e996bd43ea534038a88e33295c9215`.
First score SHA-256 `3020d33d559724e7e10e149c37c77f593527e83e2ffceb9911adbdf59d02fee7`. Exact evidence
inventory SHA-256 `45c2cc7bb362418ae1c358420aa173e11c264e515708f2a549094e92a85ab609`.

Verify both inventories. Re-score without executing the host with
`python -B ../23-native-codec-controls/host_score.py packet.json evidence/first`.
Repeat the independent observation readback with
`python -B additional.py . evidence/first`. Earlier frozen outcomes retain
their original pins. Next disposition recorded as `5`.
