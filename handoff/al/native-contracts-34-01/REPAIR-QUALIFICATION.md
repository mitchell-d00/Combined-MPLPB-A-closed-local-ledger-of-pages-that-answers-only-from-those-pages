# Standalone native34: frozen-protocol repair receipt

The 34 frozen native contracts pass again on source
`bae686de2ac66d22a119ea0837cb459b97f346c9`, using Python 3.8.20, 3.10.22 and
3.12.14. Each run executes 127 overlapping native invocations with no skips and
unchanged source afterward. The smaller runtime replay passes141 checks.
Installed wheels pass on all three interpreters. These are native-code results,
not 34 independent studies or completion of the original research protocols.

`CROSSWALK.md` and `native34-crosswalk.json` link every T01–T34 native contract
to its original family, executable controls, immutable native receipt and remaining
requirements. Per-family receipts are pinned in B-Tests commit
`0017ef3b42d411574bb9073cc868fa013fdc3ec9`. The original catalogue and frozen
matrix remain unchanged. Human, judge, device and other original requirements
stay open/unrun by this suite. T33's wider multi-view graph mechanism remains
unimplemented, as the crosswalk states explicitly.

## Why a separate repair packet

Publication head `cc72cccef9cc02211ddea75b2dcd61b350e7d7ab` passed its native
contracts but correctly failed a separate historical gate: a compatibility edit
changed a file bound by an original seal. No historical question ran at that
failed gate. The earlier packet remains unchanged at SHA-256
`f3a5e0ebcfbb833df42e50e4808888333d06d2a72fff2c65c763b2406f1ec940`.
Its source-specific native passes remain separate from release qualification.

Both frozen files are restored byte-for-byte from main
`6f6589562f72b5ac28252cae60603d944a0ee121`. No old seal, expected result, input,
permission, source byte or gate criterion is changed. Python3.8's missing Path
predicate is supplied by a separately pinned native runtime bridge, only when
that standard method is absent. Existing implementations are never replaced.
The bridge preserves `relative_to` containment and its type errors; the original
hash checks still read the actual unchanged harness/importer bytes.

The original 22-question regression now passes its exact CSV transitions and
citation audit, with unchanged12abstentions,4supported,3conflicts and3partial
answers. This is preservation, not an accuracy gain or independent semantic
assessment. Focused controls pass43 tests on3.12 and49 on3.8. A new unit guard
checks both source-file hashes against every original public seal.

The first seal rejection, restored hashes, unchanged acceptance script and its
retest are retained here. `PREVIOUS_PACKET.json` links the earlier complete
packet, including first29/34, portability failures, separate fixes and retests.
The old packet is not overwritten or relabelled.

## Explore, run and inspect

No study participation is required. Use Python3.8+ on Linux, check this packet
against the complete outer hash published in the repository, and extract it.

```sh
python verify_evidence.py /path/to/repair-evidence.zip --sha256 PUBLISHED_SHA256
python replay_bundle.py --output /tmp/new-native34-replay
```

Verification checks CRC, inventory and every member hash; it does not claim
behavior. The separate replay executes127native invocations plus14guard checks.
The included runtime/test subset is not a full repository distribution. For
per-family source/command/resource receipts, clone the exact runtime pin and run
`python tools/native_contracts_34.py --source . --output /tmp/new-native34-run`,
or use the byte-identical B-Tests driver. Output must be new and outside source.

Required final-head CI and merge receipts remain separate public records in
Combined PR287 and B-Tests PR17. Mitchell authorized both merges after qualifying
checks; no held study, original protocol or private subject packet is released.
