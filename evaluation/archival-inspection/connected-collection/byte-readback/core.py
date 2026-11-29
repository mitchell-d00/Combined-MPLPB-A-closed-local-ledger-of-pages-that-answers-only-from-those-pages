"""Shared read-only adapters for lab-original ingestion, hints and exact raw readback."""
from contextlib import ExitStack
from hashlib import sha256
import json
from pathlib import Path
import sys
from unittest.mock import patch

from mplpb_answers import documentary_reference_index as flat
from mplpb_answers.body_text import body_text
from mplpb_answers.passages import PassageIndex
from mplpb_answers.pipeline import answer_query
from mplpb_combined.reader import PROFILES
from tools.source_roundtrip import original_passage
from tools.unprepared_sources import import_corpus


HERE = Path(__file__).resolve().parent
PROFILE = PROFILES['internal']
BOUNDS = dict(max_passages=12,max_chars=8000)


def read(path):
    return json.loads(Path(path).read_bytes())


def digest(value):
    if not isinstance(value,bytes):
        value=json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
    return sha256(value).hexdigest()


def deps(root):
    for family in ('concordance-01','argus-01'):
        sys.path.insert(0,str(root/'evaluation/archival-inspection'/family))
    import navigation
    import chunk_directory
    return navigation,chunk_directory


def view(ledger, question, adapter, seed, hints=True):
    navigation,chunks=adapter
    index=PassageIndex(ledger,question,PROFILE)
    directory=chunks.build(index)
    appendix=navigation.build(index,directory)
    visit=navigation.navigate(index,directory,appendix,seed,hints)
    return index,directory,appendix,visit


def ask(ledger, question, adapter, seed, hints=True, before_final=None):
    from mplpb_answers.passage_admission import Budget
    navigation,chunks=adapter
    offer=Budget.offer
    tracks=[]
    def ad(index,predicate):
        directory=chunks.build(index)
        appendix=navigation.build(index,directory)
        visit=navigation.navigate(index,directory,appendix,seed,hints)
        tracks.append(compact_visit(visit))
        return chunks.resolve(index,directory)
    def mutate(self,*args,**kwargs):
        result=offer(self,*args,**kwargs)
        if result:
            before_final()
        return result
    with ExitStack() as hooks:
        hooks.enter_context(patch.object(flat,'build',ad))
        if before_final:
            hooks.enter_context(patch.object(Budget,'offer',mutate))
        answer=answer_query(ledger,question,PROFILE,**BOUNDS).contract
    return answer,tracks


def compact_visit(visit):
    return {k:visit[k] for k in ('status','explicit_hints','possible_idea_hints','read_characters')} | {
        'chunks':[[member['id'] for member in chunk['members']] for chunk in visit['reads']]}


def all_citations(answer):
    return [row for claim in answer['claims'] for row in claim['citations']]


def witnesses(answer):
    """Select the two existing native obligation witnesses by proof role and form."""
    cites=all_citations(answer)
    return [next(c for c in cites if c['quote'].startswith(prefix))
            for prefix in ('I am replying to the memorandum','SUBJECT\n')]


def source_exact(ledger, corpus, receipt, question, cite):
    index=PassageIndex(ledger,question,PROFILE)
    return source_in_view(index,corpus,receipt,cite)


def source_in_view(index, corpus, receipt, cite):
    matches=[r for r in index.records if (r.id,r.path,r.hash_actual)==(
        cite['source_id'],cite['path'],cite['hash'])]
    if len(matches)!=1:
        raise ValueError('Current eligible citation revision unavailable')
    actual=body_text(matches[0].body_html)
    a,b=cite['body_start'],cite['body_end']
    if not 0<=a<b<=len(actual) or actual[a:b]!=cite['quote']:
        raise ValueError('Canonical citation is stale or inexact')
    raw=original_passage(corpus,receipt,cite)
    if not index.unchanged():
        raise ValueError('Eligible snapshot changed during raw readback')
    return raw
