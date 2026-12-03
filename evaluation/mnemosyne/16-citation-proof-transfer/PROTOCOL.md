# Mnemosyne 0069 · Frozen deterministic transfer

Authored after readback of Test 2 on #215, with the checker and reporter
unchanged from the committed matrix freeze
`782dd74703f1e9b34e2d32f7b01148d3bcce3f69`. Use the pinned Mnemosyne native
lab host from the #212 base. The packet and independent expected statuses
and tool/output counts are in `packet.json`. Six matched pairs each change
one relevant prerequisite. The packet is public synthetic material prepared
and scored by Betty after the checker pin. It supplies same-operator
structural transfer under the declared proof rules.

Run once in the extracted artifact. The deterministic harness checks three
pinned native host snapshots. Two complete by auditing actual inputs and
writing outputs. A third closes with certified missing task evidence and an
empty fallback list. The checker uses exact outputs, source records and
bound receipts. A separate fixture with the same task present uses an
empty nonblocking pipe to model a temporary unavailable read. Assertions
about that transient seam remain scoped to the synthetic transport. Its
present Git source is independently read back. Negative conditions leave
all prepared files as supplied. No negative may produce `proof_checked`.

Require all 12 frozen outcomes, six valid admissions, six denied contrasts,
zero mutation during checking and reporting, and zero execution failures.
The independent scorer checks exact file membership, hashes, trace counts,
request and receipt binding, and the negative dispositions. Native host
harness actions and writes are counted separately. The eight-reference
budget is unchanged. No model or judge run is part of the packet.

Verify `FREEZE-SHA256SUMS`. In a fresh extracted directory, execute once with
`python -B run.py NEW_EVIDENCE_DIR`. Score archived outputs with
`python -B score.py evidence`. From the Git checkout, run
`python -B verify_preservation.py BASE CANDIDATE` to compare preserved native
host and historical test bytes. Provide those two Git revisions explicitly.
