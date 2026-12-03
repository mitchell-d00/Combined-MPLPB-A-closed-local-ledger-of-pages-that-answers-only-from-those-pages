# Mnemosyne 0075 · Turn 6 first disposition

**PASS: 12/12 frozen cases matched.** Fresh restart transfer. Six paired cases exercise both interruption points, clean restore and current reporting after a previous setup observation.

Independent raw readback records 48 native setup calls,
12 intended setup output writes,
6 returned current-report completions,
6 report observation records,
18 restores, 4 byte-changing
recovery journal updates, and 4 durable
observations from interrupted calls. Returned current success and a durable
interrupted observation are separate. First per-case outcomes and actual
process commands, intervention snapshots, checks, and returned bytes are
in the scored evidence. Covered scope is the C-pinned local host audit,
direct and restored report boundary. No new model or production effect.

Note `ad12821a36d15836501f4c016f98ab4282844c20`. Predecessor `c7caa8d9c08ac120def2f2911dbd857aab76c3ca`.
Executed freeze `c01ace28a2e8633398d2affa54be0b41c8154aaa`. Extracted scoped archive SHA-256 `991fd282f05be4a30cdec01dafd00529df1dde06d0f93968248e64b942adaff4`.
First score SHA-256 `671d271dd62198a2f4a6a89dd4ba835b702067b1cc7ba9127395ffb5fa221f8e`. Exact evidence
inventory SHA-256 `d4feb5f71e812c410d20bd3ef976584390c1fa4b01e1009985bcbb45dd858f75`.

Verify both inventories. Re-score without executing the host with
`python -B ../23-native-codec-controls/host_score.py packet.json evidence/first`.
Repeat the independent observation readback with
`python -B additional.py . evidence/first`. Earlier frozen outcomes retain
their original pins. Next disposition recorded as `7`.
