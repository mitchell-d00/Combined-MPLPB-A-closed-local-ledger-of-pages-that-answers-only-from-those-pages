"""Freeze public reader trace excerpts and a separate review key."""

import gzip
import hashlib
import json
from pathlib import Path
import shutil
import tarfile


ROOT = Path(__file__).resolve().parent
BASE = '11b9007074e9cf8a19f7f1a7b9c2554ec4249687'
REPO = 'mitchell-d00/Combined-MPLPB-A-closed-local-ledger-of-pages-that-answers-only-from-those-pages'
FOOT = ('c72ca4cb7bad777eccb8aff32e6ab806ff9f3b05', 'evaluation/archival-inspection/editorial-footnote-01')
FEE = ('9a07872cebeef56de5638dc7ee27b0e1e943c9a7', 'evaluation/horae/02-admission-fee')
PAN = ('cc863527a6fbb4dba1ef2454697e7a4ba6573721', 'evaluation/archival-inspection/pantheon-02')
SOURCE_FILES = {
    'foot-report.md': (*FOOT, 'RESULTS.md'),
    'foot-receipt.json': (*FOOT, 'evidence/first-receipt.json'),
    'foot-source-map.json': (*FOOT, 'source-map.json'),
    'fee-note.md': (*FEE, 'BETTY_NOTE.md'),
    'fee-first.json': (*FEE, 'candidate-fresh-first.json'),
    'fee-route.log': (*FEE, 'fresh-route-diagnosis.log'),
    'pan-report.md': (*PAN, 'RESULTS.md'),
    'pan-checksums': (*PAN, 'EVIDENCE-SHA256SUMS'),
    'pan-full.tar.gz': (*PAN, 'evidence/full-first.tar.gz'),
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(name):
    return (ROOT / 'input' / name).read_bytes()


def write_json(name, value):
    (ROOT / name).write_text(json.dumps(value, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def excerpt(name, start, end):
    return '\n'.join(f'{i:2} {line}' for i, line in
                     enumerate(read(name).decode().splitlines()[start - 1:end], start))


def document(label, source, locator, content):
    pin, folder, name = SOURCE_FILES[source]
    location = f'{folder}/{name}'
    return {'label': label, 'source': source + '.source', 'pin': pin, 'path': location,
            'locator': locator, 'url': f'https://github.com/{REPO}/blob/{pin}/{location}',
            'content': content}


def case(title, documents):
    return {'title': title, 'documents': dict(zip(('A', 'B', 'C'), documents, strict=True))}


foot = json.loads(read('foot-receipt.json'))['notes']['EF01-N2']
fee = json.loads(read('fee-first.json'))['rows'][0]
cases = {
    'E01': case('Editorial footnote #158 · EF01-N2', (
        document('Publisher source map', 'foot-source-map.json', 'source map for d21', json.loads(read('foot-source-map.json'))),
        document('Native first-run receipt', 'foot-receipt.json', 'notes.EF01-N2', foot),
        document('Footnote diagnostic excerpt', 'foot-report.md', 'lines 9-35', excerpt('foot-report.md', 9, 35)),
    )),
    'E02': case('Horae-02 · first FRESH-01 return', (
        document('First native return', 'fee-first.json', 'rows[0] FRESH-01', {
            'id': fee['id'], 'observed': fee['observed'],
            'diagnostic': fee['contract']['diagnostic'], 'claims': fee['contract']['claims'],
        }),
        document('Parser proposal readback', 'fee-route.log', 'lines 3-5', excerpt('fee-route.log', 3, 5)),
        document('First-run route diagnosis', 'fee-note.md', 'lines 15-17', excerpt('fee-note.md', 15, 17)),
    )),
}
checksums = read('pan-checksums').decode()
assert f"{sha(read('pan-full.tar.gz'))}  evidence/full-first.tar.gz" in checksums
with tarfile.open(ROOT / 'input/pan-full.tar.gz') as archive:
    for ident, pages in (('E03', 58), ('E04', 57)):
        member = f'./full-{pages:03}.jsonl.gz'
        stream = archive.extractfile(member)
        rows = [json.loads(line) for line in gzip.decompress(stream.read()).splitlines()]
        index, row = next((i, entry) for i, entry in enumerate(rows, 1) if entry.get('id') == 'FRUS01-LOC-30')
        assert index == 31 and rows[0]['tier']['printed_pages'] == pages
        trace, answer = row['trace'], row['answer']
        native = row['native_counters'][0]
        citation, = answer['claims'][0]['citations']
        witness = citation['source_id']
        locator = f'{member} line {index} FRUS01-LOC-30'
        cases[ident] = case(f'Pantheon-02 · LOC-30 at {pages} pages', (
            document('Index and ranked-passage trace', 'pan-full.tar.gz', locator + ' trace.indices and trace.ranking', {
                'id': row['id'], 'pages': pages, 'runtime': rows[0]['tier']['runtime_release'],
                'eligible': witness in trace['indices'][0]['core_eligible'],
                'indexed_spans_for_witness': [s for s in trace['indices'][0]['core_spans'] if s[0] == witness],
                'ranking_spans_for_witness': [s for s in trace['ranking'][0]['spans'] if s[0] == witness],
            }),
            document('Native counters and answer fields', 'pan-full.tar.gz', locator + ' native_counters and answer', {
                'id': row['id'], 'pages': pages, 'native_counters': native,
                'kind': answer['kind'], 'diagnostic': answer['diagnostic']['code'],
                'answer_supported': answer['answer_supported'], 'missing': answer['missing'],
                'citations': [citation],
            }),
            document('Pinned transition and witness tables', 'pan-report.md', 'lines 19-45', excerpt('pan-report.md', 19, 45)),
        ))

def criterion(last, stop, cause, kind, exact, unresolved, *sets):
    return {'last_confirmed': last, 'first_stop': stop, 'cause': cause, 'return': kind,
            'native_citation': exact, 'unresolved': unresolved, 'decisive_sets': sets}


scope = 'source-byte fidelity outside the cited body span'
key = {
    'E01': criterion('indexed', 'interpretation', 'publisher_note_identity_missing', 'abstain', None,
                     'whether the unexecuted native note proof would succeed', ('B',), ('C',)),
    'E02': criterion('recognized', 'routing', 'generic_amount_preempted_fee', 'abstain', None,
                     'whether the bypassed fee verifier would have succeeded on this return', ('C',)),
    'E03': criterion('ranked', 'proof', 'source_character_cap_200000', 'partial_answer',
                     {'source': 'd160', 'start': 1591, 'end': 1624, 'quote': 'Editorial note: See Document 159.'},
                     scope, ('B',)),
    'E04': criterion('exact_citation', 'none', 'completed_scan', 'supported_answer',
                     {'source': 'd160', 'start': 1591, 'end': 1624, 'quote': 'Editorial note: See Document 159.'},
                     scope, ('B',)),
}
for ident, diagnostic in zip(
    key, ('interpretation_unsupported', 'evidence_not_established',
          'partial_documentary_evidence', 'supported_documentary_assertion'), strict=True,
):
    key[ident]['diagnostic'] = diagnostic
write_json('cases.json', {'baseline': BASE, 'maximum_lookups': 3, 'cases': cases})
write_json('scoring-key.json', key)
order1 = ['E01', 'E03', 'E02', 'E04']
order2 = list(reversed(order1))
write_json('assignments.json', {name: {'mode': mode, 'order': order}
                                for name, mode, order in (
                                    ('T1', 'traces', order1), ('V1', 'eye', order1),
                                    ('T2', 'traces', order2), ('V2', 'eye', order2),
                                )})
sources = ROOT / 'sources'
sources.mkdir(exist_ok=True)
manifest = {}
for name, (pin, folder, relative) in SOURCE_FILES.items():
    destination = sources / (name + '.source')
    shutil.copyfile(ROOT / 'input' / name, destination)
    manifest[name] = {'file': str(destination.relative_to(ROOT)), 'sha256': sha(destination.read_bytes()),
                      'pin': pin, 'path': f'{folder}/{relative}'}
write_json('sources.json', manifest)
