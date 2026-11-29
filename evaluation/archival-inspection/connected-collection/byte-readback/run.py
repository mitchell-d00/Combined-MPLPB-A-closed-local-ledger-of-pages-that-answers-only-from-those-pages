"""Frozen original-byte companion, scored separately from fragment provenance."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from core import (HERE, ask, deps, digest, import_corpus, read, source_exact,
                  view, witnesses, compact_visit)
from mplpb_answers.body_text import body_text
from mplpb_combined.ledger import write
from tools.unprepared_sources import projected, save, verify


def canonical_answer(answer):
    return {k:answer[k] for k in ('kind','answer_supported','text','claims','missing','diagnostic')}


def admit_raw(raw, expected):
    return all(raw[k]==expected[k] for k in (
        'canonical_quote','original_id','original_sha256','original_byte_start',
        'original_byte_end','raw_excerpt_sha256'))


def study(root, dependencies):
    key=read(HERE/'expectations.json')
    config=read(HERE/'operator.json')
    question=config['question']
    seed=config['seed']
    adapter=deps(dependencies)
    corpus=HERE/'originals'
    ledger=root/'ledger'
    receipt=import_corpus(corpus,ledger)
    answers=[ask(ledger,question,adapter,seed,hints) for hints in (False,True)]
    base=answers[0][0]
    assert base['kind']=='supported_answer' and len(base['claims'])==1
    assert canonical_answer(base)==canonical_answer(answers[1][0])
    index,_,_,discovery=view(ledger,question,adapter,seed)
    compact=compact_visit(discovery)
    assert compact['explicit_hints']==1 and len(compact['chunks'])==2
    citations=witnesses(base)
    receipts=[]
    for cite,expect in zip(citations,key['positive'],strict=True):
        assert cite['source_id']==expect['source_id']
        assert [cite['body_start'],cite['body_end']]==[expect['body_start'],expect['body_end']]
        raw=source_exact(ledger,corpus,receipt,question,cite)
        assert admit_raw(raw,expect)
        original=(corpus/(expect['original_id']+'.html')).read_bytes()
        lo,hi=raw['original_byte_start'],raw['original_byte_end']
        assert original[lo:hi].decode()==raw['raw_excerpt']
        receipts.append({'citation':cite,'raw':raw})

    repeated=key['positive'][0]
    alternate=repeated['wrong_occurrence']
    decoy=(corpus/'memo-1.html').read_bytes()[alternate[0]:alternate[1]]
    assert decoy.decode()==receipts[0]['raw']['raw_excerpt']
    wrong={**receipts[0]['raw'],'original_byte_start':alternate[0],'original_byte_end':alternate[1]}
    assert not admit_raw(wrong,repeated)
    # Verify the rejection against a real second canonical occurrence too.
    source=next(r for r in index.records if r.id==seed)
    text=body_text(source.body_html)
    quote=citations[0]['quote']
    other=text.index(quote,citations[0]['body_end'])
    second={**citations[0],'body_start':other,'body_end':other+len(quote)}
    other_projection=source_exact(ledger,corpus,receipt,question,second)
    assert alternative_range(other_projection)==alternate

    revised=HERE/'revised'
    new_manifest=verify(revised)
    raw_new=(revised/'memo-2.html').read_bytes()
    _,fragment,_=projected(new_manifest['sources'][1],raw_new)
    def mutate():
        write(ledger,title='Revision with identical projection',scope='fictional rare topic controls',
              doc_id='REVISED-TARGET',supersedes=['ORIGINAL-0002'],origin='machine',body_html=fragment,
              when='2026-11-17T00:00Z')
    interrupted,trace=ask(ledger,question,adapter,seed,before_final=mutate)
    assert interrupted['diagnostic']['code']=='source_changed' and not interrupted['claims']
    for original,imported in ((corpus,receipt),(revised,receipt)):
        try:
            source_exact(ledger,original,imported,question,citations[1])
        except ValueError:
            pass
        else:
            raise AssertionError('Stale source revision authorized raw bytes')
    ledger2=root/'revised-ledger'
    receipt2=import_corpus(revised,ledger2)
    new_answer,_=ask(ledger2,question,adapter,seed)
    assert new_answer['kind']=='supported_answer'
    newer=witnesses(new_answer)[1]
    assert newer['quote']==citations[1]['quote'] and newer['hash']!=citations[1]['hash']
    assert ([newer['body_start'],newer['body_end']]==
            [citations[1]['body_start'],citations[1]['body_end']])
    mapped=source_exact(ledger2,revised,receipt2,question,newer)
    assert admit_raw(mapped,key['revised_target'])

    frus=HERE.parents[1]/'frus-correspondence-01'
    manifest=read(frus/'source-map.json')
    source_pin=next(s for s in manifest['sources'] if s['id']==config['fragment_only']['id'])
    data=(frus/source_pin['file']).read_bytes()
    canon=next(s for s in read(frus/'corpus.json')['sources'] if s['id']==source_pin['id'])
    q=config['fragment_only']['canonical_quote']
    assert digest(data)==source_pin['sha256'] and q in canon['text']
    assert digest(canon['text'].encode())==source_pin['projection_sha256']
    # The existing HTML/decoded-text roundtripper has no TEI transformation
    # receipt for this canonical quotation. Keep the authoritative fragment pin.
    fragment_only=dict(status='fragment_provenance_only',scope='publisher TEI XML',fragment=source_pin,
        canonical_quote=q,canonical_start=canon['text'].index(q),original_span=None,span_credit=0)
    return dict(passed=True,positive_span_credit=len(receipts),canonical_credit=len(receipts),fragment_provenance=3,
        initial_import=receipt,revised_import=receipt2,proof=base,raw_witnesses=receipts,discovery=compact,
        hints_off_on=[v[1] for v in answers],wrong_occurrence=dict(rejected=True,computed=other_projection),
        changed_visible_same=dict(in_flight=interrupted,trace=trace,new_citation=newer,new_raw=mapped),
        fragment_only=fragment_only)


def alternative_range(value):
    return [value['original_byte_start'],value['original_byte_end']]


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--deps',type=Path,required=True)
    parser.add_argument('--scratch',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    a=parser.parse_args()
    with TemporaryDirectory(dir=a.scratch) as temp:
        result=study(Path(temp),a.deps)
    save(a.out,result)
    print('PASS: both exact canonical and raw witnesses, wrong occurrence, same-projection revision, and fragment-only boundary.')
