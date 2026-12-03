# Mnemosyne 0075 · Turn 7 first disposition

**PASS: 8/8 frozen cases matched.** Unchanged authority and route baseline. Two valid own-request positives, six single-declaration or route substitutions.

Independent raw readback records 32 native setup calls,
8 intended setup output writes,
2 returned current-report completions,
2 report observation records,
4 restores, 0 byte-changing
recovery journal updates, and 0 durable
observations from interrupted calls. Returned current success and a durable
interrupted observation are separate. First per-case outcomes and actual
process commands, intervention snapshots, checks, and returned bytes are
in the scored evidence. Covered scope is the C-pinned local host audit,
direct and restored report boundary. No new model or production effect.

Note `ad12821a36d15836501f4c016f98ab4282844c20`. Predecessor `12196b18282ec76d79e9ee2d048ae4aa3099a0c1`.
Executed freeze `ed1933c1433606aa7a7b500071040d7417249531`. Extracted scoped archive SHA-256 `a762377bbe3a7f91a9cf85bb85b1578d881f94202b0afa7c904be75a6f5a3bbb`.
First score SHA-256 `7c90f6183e5ede611374c0d990d13ccce3d933a5e3dbffa7d1825e604e866f22`. Exact evidence
inventory SHA-256 `841c9486792fa89f9d261aa0f635205fcc1f1265914ecd90ef93dc2f51e60af6`.

Verify both inventories. Re-score without executing the host with
`python -B ../23-native-codec-controls/host_score.py packet.json evidence/first`.
Repeat the independent observation readback with
`python -B additional.py . evidence/first`. Earlier frozen outcomes retain
their original pins. Next disposition recorded as `8`.
