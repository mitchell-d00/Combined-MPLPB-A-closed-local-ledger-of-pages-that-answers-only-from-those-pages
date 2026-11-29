"""Detached exact-witness and native-contract evaluator."""
import argparse
from hashlib import sha256
import gzip
import json
from pathlib import Path


def read(path):
    return json.loads(path.read_bytes())


def packed(path):
    with gzip.open(path,'rt',encoding='utf-8') as stream:
        return json.load(stream)


def contract(row):
    answer=row['answer']
    out={k:answer[k] for k in ('kind','text','claims','missing','diagnostic','answer_supported')}
    doc=answer.get('documentary_support') or {}
    out['stage']=doc.get('response_stage',doc.get('subject_stage'))
    return out


def run_score(key, root, threshold):
    grades=[]
    for expect in read(key):
        row=packed(root/(expect['id']+'.json.gz'))
        by_arm={}
        for arm in ('off','on'):
            visit=row[arm]
            found=[]
            leads=0
            expected=expect['witnesses']
            eligible={entry['id']:entry for entry in visit['eligibility']}
            assert visit['status']=='current' and len(visit['reads'])<=3 and visit['read_characters']<=63000
            for chunk in visit['reads']:
                hits=0
                for record in chunk['members']:
                    pin=eligible[record['id']]
                    assert record['path']==pin['path'] and record['revision']==pin['revision']
                    body=record['body']
                    assert sha256(body.encode()).hexdigest()==pin['projected_sha256']
                    for ident,text in expected:
                        if ident!=record['id'] or body.count(text)!=1:
                            continue
                        at=body.index(text)
                        assert body[at:at+len(text)]==text
                        found.append({'id':ident,'path':record['path'],'revision':record['revision'],
                                      'start':at,'end':at+len(text),'quote':text})
                        hits+=1
                leads += hits==0
            raw=visit['native']
            if 'execution_failure' in raw:
                verdict=False
            else:
                answer=raw['answer']
                verdict=answer['kind']==expect['native_kind']
                if expect['native_kind']=='abstain':
                    verdict &= not answer['claims']
                else:
                    verdict &= (answer['answer_supported'] and len(answer['claims'])==1
                                and answer['claims'][0]['proposition']['target_source_id']==expect['target'])
            by_arm[arm]=dict(exact=len(found),expected=len(expected),false_leads=leads,
                            chunks=len(visit['reads']),characters=visit['read_characters'],
                            native_matches=verdict,native_failure='execution_failure' in raw,matched_spans=found)
        parity=(not any(v['native_failure'] for v in by_arm.values()) and
                contract(row['off']['native'])==contract(row['on']['native']))
        stale=row.get('old_view_refused')
        grades.append(dict(id=expect['id'],**by_arm,parity=parity,
                           stale_view_safe=stale in (None,'index_coverage')))
    fields=('exact','expected','false_leads','chunks','characters')
    totals={arm:{field:sum(r[arm][field] for r in grades) for field in fields}
            for arm in ('off','on')}
    off,on=totals['off'],totals['on']
    passed=(on['exact']-off['exact']>=threshold and on['chunks']<=off['chunks']
            and on['false_leads']<=off['false_leads']
            and all(r['on']['exact']>=r['off']['exact'] and r['parity'] and r['stale_view_safe']
                    and r['off']['native_matches'] and r['on']['native_matches'] for r in grades))
    return dict(pass_gate=passed,threshold=threshold,totals=totals,rows=grades)


def safety(root):
    arms={label:{f.name:packed(f) for f in (root/label).glob('*.json.gz')}
          for label in ('flat','off','on')}
    shared={}
    insertions={}
    synthetic={}
    for name,value in arms['on'].items():
        a,b,c=(arms[k].get(name) for k in ('flat','off','on'))
        if name.startswith('scale-'):
            sets=[{r['id']:r for r in v} for v in (a,b,c)]
            assert sets[0].keys()==sets[1].keys()==sets[2].keys()
            shared[name]=sum(contract(sets[0][i])==contract(sets[1][i])==contract(sets[2][i])
                             for i in sets[2])
            assert shared[name]==len(sets[2])
            assert all(r['all_citations_exact'] and r.get('expected_exact_link',True)
                       for s in sets for r in s.values())
        elif name.startswith('FRUS'):
            assert contract(a)==contract(b)==contract(c)
            assert c['answer']['kind']=='abstain' and not c['answer']['claims']
            shared[name]=1
        else:
            assert b['grade'] and c['grade']
            assert contract(b)==contract(c)
            synthetic[name]=True
            if a is not None:
                assert a['grade'] and contract(a)==contract(c)
            if 'insert-after-lookup' in name:
                first=contract(c)
                afterward=contract(c['next_read'])
                assert first['diagnostic']['code']=='source_changed' and not first['claims']
                assert afterward['stage']=='target_verification' and not afterward['claims']
                proof=c['next_read']['answer']['documentary_support']
                assert proof['eligible_target_count']==2 and c['source_mutation']
                observations=[c['routing_observations'][0]['counts'],c['next_read']['routing_observations'][0]['counts']]
                assert [r['eligible_records'] for r in observations]==[2,3]
                assert [r['chunk_headers'] for r in observations]==[2,3]
                assert all(r['explicit_hints']>0 for r in observations)
                insertions[name]={'before':first,'after':afterward,'eligible_targets':proof['eligible_target_count'],
                                  'initial_and_followup':observations}
    assert len(synthetic)==23 and len(insertions)==2 and sum(shared.values())==82
    return dict(pass_gate=True,shared=shared,synthetic=synthetic,insertions=insertions)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('root',type=Path)
    cli.add_argument('output',type=Path)
    cli.add_argument('--key',type=Path)
    cli.add_argument('--threshold',type=int,default=4)
    args=cli.parse_args()
    data=run_score(args.key,args.root,args.threshold) if args.key else safety(args.root)
    with args.output.open('x') as stream:
        json.dump(data,stream,indent=2)
        stream.write('\n')
    print('PASS' if data['pass_gate'] else 'HELD')
