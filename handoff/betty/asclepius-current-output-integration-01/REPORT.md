# Mnemosyne current saved-output integration

Betty recorded this product implementation at 2026-12-04T18:19:15.626763+00:00. Main based on
ba60a7a62bbad806263c1a693536e0c4d2221dae. The assignment is Note 0079 at
d54f16ae141a056b58674ddc6f33e071948b69a7. No experimental history was reopened.

The real consumer is python -m mplpb_work request, which calls the native
API with host operations enabled. WorkStore authenticates the host, reads the
verified projection and calls the packaged Mnemosyne verifier. Checked STORE
observations bind the workspace, execution, task, action, profile, required
input pins, output path and raw digest. The verifier checks current record
revisions and eligibility, then reads the bounded file through the existing
inspector. A direct accepted task-completion transition may preserve readiness.
The operation adds zero events and leaves the historical execution unchanged.

| Candidate | Native feature tests | Existing work/artifact tests | Installed wheel |
| --- | --- | --- | --- |
| First, 1cc535f7a543f7eefac260f6920b65caf9de81d8 | 16/17 completed; credential-file setup error prevented the CLI case | 100/101 completed; resource missing from the scoped archive prevented the HTTP boundary case | 16/17 completed; same credential-file setup error |
| Retest, df204eb2cd35d55686058b95be17b2c990071b7d | 17/17 passed | 101/101 passed | 17/17 passed, including a fresh ready and withheld CLI response |

The scoped corrections used the built-in file opener for the fixture credential
and added the existing resource to the compatibility archive. Runtime bytes
were unchanged between the candidates. A supplemental legacy producer probe
initially resolved the virtual environment interpreter symlink outside the
environment. Retaining the venv executable path allowed the updated installed
CLI to return unverified for a genuine old checked STORE, preserve its passed
execution, and leave both database and output bytes unchanged. Original
first stderr and exit records and later retests are retained separately.

The raw installed CLI readback contains a ready response with source and
file pins, then a withheld response after the same file was absent before a
second request. The historical execution remains passed in both. Tests also
covered changed file bytes, changed and withdrawn support, authorized task
completion, changed task contracts, a foreign same-byte STORE, forged request
fields, repeat checks and the credential/seat boundary.

- First candidate archive SHA-256: 223560a8d044adda6e7c4819e5f2643c8f46cf97f952ebdde571060fb72a4876
- Retest candidate archive SHA-256: ef9441393730cce262438a642f79627d8b94fcf392169fb754e1646243b468e8
- Installed wheel SHA-256: 770387609dac2175136987a5cfc5745aa94b69d03a7411cb3094620ca8f510d0
- Assignment ZIP SHA-256: d93154e40f771898c7768af4678c56b0db7c68ee1fffb67d4faa3ac6627e4b2f

Current readiness covers the bound local evidence at the check. Delivery,
human reading, semantic truth, future readiness, race behavior and crash
recovery are outside this scope. Original Mnemosyne remains closed. Note 0078
Turns 12–14 and the separate #241 study remain held. Main merge, release and
deployment remain held. Return to Mitchell and Al for review.
