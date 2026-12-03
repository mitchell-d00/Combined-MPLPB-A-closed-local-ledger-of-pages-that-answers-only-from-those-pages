# Mnemosyne 0075 · C codec-boundary controls

The ten controls are fixed in `packet.json`. P1 and P4 use the authentic
pinned native digest, P2 changes envelope spacing only, and P3 uses the
accepted compact proof contract, candidate and receipt. N1 and N2 alter
native content/contract, N3 offers the wrong codec, N4 and N5 present real
foreign setup events, and N6 substitutes a proof receipt for a native
envelope. The two native foreign fixture audits precede the freeze and are
recorded separately. No candidate verification writes any evidence, runs an
audit, or invokes the current route. Every control runs in a separate local
process on the preflighted explicit device, with a 20-second deadline and
64 MiB scratch budget. Require four valid controls and six typed denials.
Verify the freeze inventory. The first runner uses `python -B run.py NEW.json`
with `TMPDIR` set as frozen. Score without executing with
`python -B score.py evidence/first.json`.
