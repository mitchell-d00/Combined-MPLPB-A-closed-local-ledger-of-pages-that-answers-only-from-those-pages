"""First-arm Strict Ask runner. Receives only sources and operator questions."""
from contextlib import ExitStack
import hashlib
import html
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from mplpb_answers import documentary, documentary_verify as kernel, prose_retrieval
from mplpb_answers.body_text import body_text
from mplpb_answers.pipeline import answer_query
from mplpb_combined.ledger import withdraw, write


def run_case(case, corpus):
    with TemporaryDirectory(prefix='literal-frus-') as root:
        records = []
        for source in case.get('records', corpus):
            record = write(root, doc_id=source['id'], title=source.get('original_path','Synthetic record'),
                           scope='original historical document', origin='machine', when='2026-11-16T00:00Z',
                           body_html='<pre>'+html.escape(source['text'])+'</pre>')
            records.append({'id':record.id, 'path':record.path, 'hash':record.hash_actual,
                            'body_sha256':hashlib.sha256(body_text(record.body_html).encode()).hexdigest()})
        withdrawn = []
        if id := case.get('withdraw'):
            withdraw(root,id,when='2026-11-17T00:00Z')
            withdrawn.append(id)
        trace = {'literal_recognized':bool(kernel.literal_request(case['question'])), 'ranked':[],
                 'proposals':[], 'admitted':[], 'mutations':[], 'proofs':[], 'limits':[]}
        original_retrieve, original_propose, original_check = prose_retrieval.retrieve, documentary.propose, kernel.check

        def retrieve(*args, **kwargs):
            pack = original_retrieve(*args, **kwargs)
            trace['ranked'] = [p['source_id'] for p in pack['passages']]
            return pack

        def propose(*args, **kwargs):
            proposals = original_propose(*args, **kwargs)
            trace['proposals'] = proposals
            return proposals

        def check(index, proposals, **kwargs):
            trace['admitted'] = proposals
            if (id := case.get('withdraw_on_check')) and proposals and not trace['mutations']:
                withdraw(root,id,when='2026-11-17T00:00Z')
                withdrawn.append(id)
                trace['mutations'].append(id)
            observed = original_check(index,proposals,**kwargs)
            trace['proofs'] = observed.get('proofs', [])
            trace['limits'] = observed.get('limits_reached', [])
            return observed

        with ExitStack() as stack:
            for module,name,observer in ((prose_retrieval,'retrieve',retrieve),
                                           (documentary,'propose',propose),(kernel,'check',check)):
                stack.enter_context(patch.object(module,name,observer))
            answer = answer_query(root,case['question'],**case.get('bounds',{})).contract
        return {'id':case['id'],'answer':answer,'trace':trace,'records':records,'withdrawn':withdrawn}


def main():
    corpus, packet, output = map(Path, sys.argv[1:])
    sources = json.loads(corpus.read_bytes())['sources']
    rows = []
    for case in json.loads(packet.read_bytes()):
        try:
            rows.append(run_case(case,sources))
        except Exception as error:
            rows.append({'id':case['id'],'error':repr(error)})
    with output.open('x') as stream:
        json.dump({'input_sha256':hashlib.sha256(packet.read_bytes()).hexdigest(),'rows':rows},stream,ensure_ascii=False)
        stream.write('\n')


if __name__ == '__main__':
    main()
