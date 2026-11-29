"""Run the frozen editorial-reference packet on the installed reader."""
import argparse
from copy import deepcopy
from html import escape
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from mplpb_combined.ledger import withdraw, write

WHEN = '2026-11-16T00:00Z'


def read(path):
    return json.loads(path.read_bytes())


def import_case(ledger, notes, scenario, prepare):
    rows = deepcopy(notes)
    mutation = scenario['mutation']
    if mutation == 'none':
        return prepare(ledger, rows, [])
    source = next(r for r in rows if r['id'] == 'd113')
    target = next(r for r in rows if r['id'] == 'd114')
    if mutation == 'missing':
        rows.remove(target)
    if mutation == 'duplicate':
        rows.append(dict(target, id='duplicate-d114'))
    if mutation == 'cross_edition':
        target['original_path'] = target['original_path'].replace('frus1961-63v01', 'frus1958-60v05')
    if mutation == 'heading_mismatch':
        target['text'] = target['text'].replace('114. Letter', '914. Letter', 1)
    if mutation == 'authored':
        lines = source['text'].splitlines()
        source['text'] = '\n'.join('I refer to Document 114.' if line.startswith('[Here follows') else line
                                   for line in lines)
    if mutation == 'competing_reference':
        source['text'] += '\nEditorial note: See Document 110.'
    if mutation == 'blockquote':
        rows.remove(source)
    records = prepare(ledger, rows, [])
    if mutation == 'withdrawn':
        withdraw(ledger, target['id'], when=WHEN)
    if mutation == 'blockquote':
        from mplpb_answers.body_text import body_text
        before, note = source['text'].split('[Here follows', 1)
        quote, after = ('[Here follows' + note).split('\n', 1)
        row = write(ledger, title=source['original_path'], scope='original historical document',
                    origin='machine', when=WHEN, doc_id=source['id'],
                    body_html='<pre>' + escape(before) + '</pre><blockquote>' + escape(quote)
                              + '</blockquote><pre>' + escape(after) + '</pre>')
        records[row.id] = {'body':body_text(row.body_html), 'path':row.path, 'revision':row.hash_actual}
    return records


def execute(packet, dep, scratch):
    sys.path.append(str(dep))
    from run_tier import prepare, probe, snapshot
    from score_tier import citations, valid

    corpora = read(packet / 'corpora.json')
    outputs = {}
    for case in read(packet / 'operator.json'):
        with TemporaryDirectory(dir=scratch, prefix='editorial-pointer-') as temp:
            ledger = Path(temp) / 'ledger'
            records = import_case(ledger, corpora[case['packet']], case, prepare)
            original = snapshot(ledger)
            result = probe((ledger, case, set(records)))
            if 'answer' in result:
                result['exact_citations'] = all(valid(c, records) for c in citations(result['answer']))
            assert original == snapshot(ledger)
            outputs[case['id']] = result

    core = read(dep / 'frus-core.json')['sources']
    case_ids = {'FRUS01-DIRECT-01', 'FRUS01-DIRECT-02', 'FRUS01-DIRECT-05'}
    preserve = {}
    with TemporaryDirectory(dir=scratch, prefix='editorial-preservation-') as temp:
        ledger = Path(temp) / 'ledger'
        records = prepare(ledger, core, [])
        for case in read(dep / 'frus-operator.json'):
            if case['id'] not in case_ids:
                continue
            result = probe((ledger, case, set(records)))
            if 'answer' in result:
                result['exact_citations'] = all(valid(c, records) for c in citations(result['answer']))
            preserve[case['id']] = result
    assert set(preserve) == case_ids
    return {'cases': outputs, 'preservation': preserve}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--packet', type=Path, required=True)
    parser.add_argument('--deps', type=Path, required=True)
    parser.add_argument('--scratch', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    results = execute(args.packet, args.deps, args.scratch)
    with args.out.open('x') as out:
        json.dump(results, out, ensure_ascii=False, indent=2)
        out.write('\n')


if __name__ == '__main__':
    main()
