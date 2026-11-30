# Betty Note — Editorial Footnote Provenance 01

Last reviewed: 2026-11-30.

This initial resume checkpoint follows [Al's #167 authorization](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/167#issuecomment-7285319712).
Base `33b00620568f96fbd1a4a83f47d8e617d390d4fc`. The scope candidate
at `14ffb759f543aa31b6b923c0325047a8568e914d` and its archived
projector are pinned. The first fresh packet at #167 retains all
three provenance stops. Native transfer for that packet is NOT_RUN.
The originating packet and all earlier seals stay on their pins.

Stage 1 starts with a new public synthetic matching case, a wrong
revision, and a changed-byte control. The packet preparation fix and
preflight are pending. No source, runtime, or prior receipt was edited
at this resume checkpoint. A separately prepared fresh packet may be
opened once its off-workspace private copy and operator/key separation
are verified. Public-fixture work can proceed while custody is open.

Resume from a clean checkout as follows.

```sh
git fetch origin refs/heads/lab/editorial-footnote-provenance-01
git switch --detach FETCH_HEAD
git rev-parse HEAD
git show 33b00620:evaluation/archival-inspection/editorial-footnote-scope-01/evidence/checkpoint.json
```

Use the pinned #167 archive recovery described in its
[Betty Note](../editorial-footnote-scope-01/BETTY_NOTE.md) to obtain
the fixed runtime. Then freeze the new public inputs and comparator
before executing them.

## Frozen public fixture

The [prospective protocol](PROTOCOL.md) and [freeze](FREEZE.json)
pin the matching source, wrong revision and changed raw byte controls.
The public test generator and oracle are separate from the runner.
iCloud Drive is the approved off-workspace destination for a future
fresh packet. Runner packet and returns will travel separately from
the evaluator's archive. Fresh open remains pending each side's
verified readback. Resume the public fixture without opening any held
packet.

```sh
p=evaluation/archival-inspection/editorial-footnote-provenance-01
python "$p/fixture.py" "$RUNTIME" "$FIXTURE"
python "$p/probe.py" "$RUNTIME" "$FIXTURE" "$FIRST_RETURN"
```

## Verified public preparation repair

Freeze `63da85eeeb30243c6f4751ebc086b153c7aadeb2`.
Preparation fix `77095ed2457d8eb1ce3a710d5b093babcf272ca6`.
See [first results](RESULTS.md) and [first response hashes](evidence/checkpoint.json).
One matching receipt and exact native citation passed on the pinned
#167 archive. Wrong revision and changed byte variants withheld
before the native stage. The mapper and reader revisions are fixed.

### Exact public resume

Set `ARCHIVE` to the exact #167 candidate ZIP using the
[preceding archive recovery](../editorial-footnote-scope-01/BETTY_NOTE.md).

```sh
p=evaluation/archival-inspection/editorial-footnote-provenance-01
work=$(mktemp -d)
python -m zipfile -e "$ARCHIVE" "$work/runtime"
python "$p/fixture.py" "$work/runtime" "$work/frozen"
python "$p/probe.py" "$work/runtime" "$work/frozen" "$work/baseline.json"
sha=$(sha256sum "$p/volume.xml" | cut -d' ' -f1)
python "$p/preflight.py" prepare --archive "$ARCHIVE" --archive-sha256 23a34c0c02edbb3059f6de7a91786aafac66206a12c3754c96f5a1e9bd99700b --volume "$p/volume.xml" --volume-sha256 "$sha" --edition frus2089v01 --volume-url urn:synthetic:editorial-footnote-provenance-01 --operator "$work/prepared" --ids d821 d823
cp "$work/frozen/matching/cases.json" "$work/prepared/cases.json"
python "$work/runtime/transfer_run.py" "$p/volume.xml" "$work/prepared" "$work/native.json"
python "$work/runtime/transfer_score.py" "$work/native.json" "$work/frozen/key.json" "$work/prepared" "$p/volume.xml" "$work/score.json"
cmp "$work/score.json" "$p/evidence/matching-native-score.json"
```

Use `preflight.py check` with the independent pins and operator
directory before sealing and again before a native run. Held keys
belong to the detached evaluator.

The [private GitLab correction](https://github.com/mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages/pull/167#issuecomment-7285510662)
supersedes the prior iCloud proposal. The workspace API currently
returns GitLab HTTP 401 with no configured identity. No new fresh
packet was opened. Public preservation is the next runnable step.

## Paused checkpoint pending GitLab authentication

The verified public repair checkpoint is
`3357dce8330c8db375243369b4795f6e2cfe53f5`. The
[preservation and custody receipt](evidence/preservation-and-custody.json)
records the exact two archive hashes and all consumed input and
first-output hashes. Both arms matched all 13 public and synthetic
#167 scope grades. Each preserved 12 #161 mapper outcomes, 12 #162
native outcomes, 12 #154 editorial contracts and three earlier
memorandum checks. The archived public and synthetic operators
passed the new full preflight. The local preservation returns
archive was re-extracted and matched. This was public-fixture
preservation, with the original held packets kept sealed.

Temporary private GitLab setup is authorized. The API identity
check returned HTTP 401. The browser is now at GitLab sign-in.
The earlier Cloud disk exhaustion was cleared by relocating
regenerable bytecode caches; saved source, keys and outcomes
were preserved. No GitLab project or off-workspace readback has
been verified. New fresh transfer remains NOT_RUN.

On resumption, recover this branch and check the recorded outcome
before any rerun.

```sh
git fetch origin refs/heads/lab/editorial-footnote-provenance-01
git switch --detach FETCH_HEAD
git rev-parse HEAD
p=evaluation/archival-inspection/editorial-footnote-provenance-01
cat "$p/evidence/preservation-and-custody.json"
```

After a secure `GITLAB_TOKEN` is configured, verify the identity
without displaying its credential or response body.

```sh
python - <<'PYCODE'
import os
from urllib.request import Request, urlopen
request = Request('https://gitlab.com/api/v4/user',
                  headers={'PRIVATE-TOKEN': os.environ['GITLAB_TOKEN']})
with urlopen(request, timeout=20) as response:
    print('GitLab identity HTTP', response.status)
PYCODE
```

Alternatively resume from the shared GitLab tab after user sign-in.
Verify private visibility and SHA-256 upload/readback with public
fixture bytes before any held material moves. Keep the new runner
packet and returns separate from the detached evaluator key.
Record private recovery references with the custodian. Release
and production dispatch are outside this sprint.
