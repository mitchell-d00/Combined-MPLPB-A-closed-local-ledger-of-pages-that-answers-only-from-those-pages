# Nabu map: public recovery and explicit-status diagnostic

Last reviewed: 2026-12-09.

This is a worked use case of the human-directed system: public discovery,
recovery of decisions/first failures/current scope, native reader diagnosis,
a separately frozen sandbox repair, preservation checks and a separately
qualified integration. These stages retain their own inputs and outcomes.
The revised paper and unchanged operator ZIPs are being prepared as a
separate history publication; the sandbox packet is complete here.

[Download the sandbox source, patch and evidence](t3-status-sandbox-evidence.zip).

SHA-256: `2d3700d8eaebfdb958da34265ee847e4202addacb40b42ed7d34b08d2b8627e9`.
The ZIP has 225 members; `SHA256SUMS` verifies all 224 payloads and the included
shared handoff contract. The baseline source is the public main pin
`c1e54cbe2593a2bb5b3cb495379a5e7a26cd623c`.

Extract it, then use Python 3.10 or later:

```sh
python replay.py --output /tmp/new-t3-replay
```

The output directory must not exist. No network or model call is needed.
The replay keeps baseline/candidate results separate. Fresh fixture timestamps
and hashes can vary; compare declared support, exact citation witnesses and
negative-control outcomes rather than whole generated-output hashes.

The baseline missed the new wording. The candidate passed 20/20 authored
contrasts, 103/103 focused native checks after a retained missing-fixture
setup error, the unchanged 900-positive/200-negative public packet, and
900 exact field/value checks. A clean replay from the packaged source passed.
This is known development evidence, not an unseen semantic or human study.

The product form requires an explicit record and one eligible literal Current
Status declaration. It preserves original-question policy, source eligibility,
competing-label checks and final state checks. Temporal suffixes and stage
questions remain unsupported. Integrated required CI, merge and deployment
are separate GitHub receipts. Existing held studies remain held.
