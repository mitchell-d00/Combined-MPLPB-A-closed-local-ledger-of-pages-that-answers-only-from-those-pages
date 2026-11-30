"""Run native Strict Ask against sealed questions and pinned import inputs."""
import argparse
from copy import deepcopy
from hashlib import sha256
from html import escape
import importlib.util
import json
import re
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from mplpb_answers.body_text import body_text
from mplpb_answers.pipeline import answer_query
from mplpb_combined.ledger import withdraw, write


HERE = Path(__file__).resolve().parent
MAPPING = HERE.parent / 'editorial-footnote-mapping-01'
PROJECTOR = HERE.parent / 'frus-correspondence-01/project.py'


def read(path):
    return json.loads(path.read_bytes())


def digest(raw):
    return sha256(raw).hexdigest()


def serialized(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':')).encode()


def load_mapper():
    spec = importlib.util.spec_from_file_location('publisher_footnote_lab_mapper', MAPPING / 'mapper.py')
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def optional_context(scenario, mapping, source_pin, volume, original):
    from mplpb_answers.editorial_annotations import PinnedAnnotationImport

    if scenario == 'missing_map':
        return {}
    trusted = serialized(mapping)
    receipt = trusted
    if scenario == 'swapped_map':
        changed = deepcopy(mapping)
        second, third = (note for note in changed['notes'] if note['n'] in ('2', '3'))
        second['n'], third['n'] = third['n'], second['n']
        second['xml_id'], third['xml_id'] = third['xml_id'], second['xml_id']
        receipt = serialized(changed)
    if scenario == 'swapped_xml':
        sys.path.insert(0, str(MAPPING))
        from frozen_cases import alternatives
        swap = alternatives(volume, original, source_pin.fragment_start)['SWAP-XML']
        mapper = load_mapper()
        assert mapper.projection(swap, source_pin, PROJECTOR).encode() == (MAPPING / 'd21-imported.txt').read_bytes()
        original = swap[source_pin.fragment_start:source_pin.fragment_end]
    return {'editorial_import': PinnedAnnotationImport(receipt, digest(trusted), original)}


def run(args):
    freeze = read(HERE / 'FREEZE.json')
    if args.transfer:
        packet = args.packet
        source_map = read(packet / 'source-map.json')
        operator = read(packet / 'questions.json')
        numbers = {re.search(r'\bDocument ([0-9]+)\b', row['question'], re.I)[1]
                   for row in operator}
        number, = numbers
        source_id = 'd' + number
    else:
        packet = args.packet
        source_map = read(HERE.parent / 'editorial-footnote-01/source-map.json')
        trial = read(HERE / 'development.json')
        source_id = trial['source']
        operator = [{'id':ident,'question':trial['form'].format(note=note),'scenario':case}
                    for ident,note,case in trial['cases']]
        assert digest((packet/'corpus.json').read_bytes()) == freeze['dev_corpus_sha256']
    volume = args.volume.read_bytes()
    assert digest(volume) == source_map['volume_sha256']
    assert digest(PROJECTOR.read_bytes()) == freeze['projector_sha256']
    source, = (row for row in source_map['sources'] if row['id'] == source_id)
    original = volume[source['volume_byte_start']:source['volume_byte_end']]
    assert digest(original) == source['sha256']
    corpus = read(packet / 'corpus.json')['sources']
    source_row, = (row for row in corpus if row['id']==source_id)
    assert digest(source_row['text'].encode()) == source['projection_sha256']
    sys.path.insert(0,str(args.deps))
    from run_tier import BOUNDS, PROFILE, prepare
    from score_tier import citations, valid
    mapper = load_mapper() if args.candidate else None
    if args.candidate:
        pin = mapper.SourcePin(source['url'].split('/')[-2], '216cdb7649a8e29504377d4f2858351dc46331a8',
                               source_id, source['url'], source_map['volume_url'], source_map['volume_sha256'],
                               source['volume_byte_start'], source['volume_byte_end'], source['sha256'],
                               source['projection_sha256'], freeze['projector_sha256'])
    results = {}
    for case in operator:
        scenario = case['scenario']
        with TemporaryDirectory(prefix='native-annotation-') as temp:
            ledger = Path(temp)/'ledger'
            chosen = deepcopy(corpus)
            if scenario == 'missing_target':
                chosen = [r for r in chosen if r['id'] != 'd20']
            if scenario == 'duplicate_target':
                target, = (r for r in chosen if r['id']=='d20')
                chosen.append(dict(target,id='duplicate-d20'))
            if scenario == 'stale_map':
                chosen = [r for r in chosen if r['id'] != source_id]
            records = prepare(ledger, chosen, [])
            if scenario == 'stale_map':
                edited = write(ledger, title=source_row['original_path'],
                               scope='original historical document', when_to_use='Different import metadata',
                               origin='machine', when='2026-11-16T00:00Z',doc_id=source_id,
                               body_html='<pre>'+escape(source_row['text'])+'</pre>')
                assert body_text(edited.body_html).encode()==source_row['text'].encode()
                records[source_id] = {'path':edited.path,'revision':edited.hash_actual,
                                      'body':body_text(edited.body_html)}
            if scenario in ('withdraw_source','withdraw_target'):
                withdraw(ledger, source_id if scenario == 'withdraw_source' else 'd20',
                         when='2026-11-30T00:00Z')
            try:
                kwargs={}
                if args.candidate:
                    if args.transfer:
                        receipt=mapper.make_receipt(volume,pin,PROJECTOR,source_row['text'],ledger,
                                                    case['question'],PROFILE)
                    else:
                        checked_file=MAPPING/'evidence/first.json'
                        assert digest(checked_file.read_bytes()) == freeze['mapping_first_sha256']
                        receipt=read(checked_file)['receipt']
                        if scenario == 'stale_map':
                            assert records[source_id]['revision'] != receipt['ledger']['revision']
                    kwargs=optional_context(scenario,receipt,pin,volume,original)
                answer=answer_query(ledger,case['question'],PROFILE,**BOUNDS,**kwargs).contract
                results[case['id']]={'answer':answer,'exact_citations':all(valid(c,records) for c in citations(answer))}
            except Exception as exc:
                results[case['id']]={'error':repr(exc)}
    return results


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('volume','packet','deps','output'):
        parser.add_argument(name,type=Path)
    parser.add_argument('--candidate',action='store_true')
    parser.add_argument('--transfer',action='store_true')
    args=parser.parse_args()
    result=run(args)
    with args.output.open('x',encoding='utf8') as out:
        json.dump(result,out,indent=2,ensure_ascii=False)
        out.write('\n')


if __name__=='__main__':
    main()
