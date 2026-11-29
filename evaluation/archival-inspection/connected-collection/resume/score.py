"""Score saved first and fresh-process output without invoking a worker."""
import argparse
from hashlib import sha256
import json
from pathlib import Path


HERE=Path(__file__).resolve().parent


def load(path):
    return json.loads(Path(path).read_bytes())


def sha(raw):
    return sha256(raw).hexdigest()


def original_exact(corpus,row):
    path=corpus/(row['original_id']+'.html')
    raw=path.read_bytes()
    start,end=row['original_byte_start'],row['original_byte_end']
    assert 0<=start<end<=len(raw)
    assert row['original_sha256']==sha(raw)
    assert row['raw_excerpt_sha256']==sha(raw[start:end])
    assert row['raw_excerpt']==raw[start:end].decode()


def assess(root):
    key=load(HERE/'expectations.json')
    operator=load(HERE/'operator.json')
    byte=load(HERE.parent/'byte-readback/evidence/first.json')
    outcomes={}
    for case in operator['cases']:
        ident=case['id']
        folder=root/ident
        raw=(folder/'checkpoint.json').read_bytes()
        first,resumed=json.loads(raw),load(folder/'resume.json')
        assert first['pid']!=resumed['pid']
        assert first['case']==resumed['case']==ident
        assert resumed['parent_checkpoint_sha256']==sha(raw)
        assert (first['unresolved']==resumed['unresolved']==key['unresolved'])
        assert first['next_check']==resumed['next_check']=='reverify_exact_witnesses'
        assert first['input']==resumed['input']
        assert first['limits']==resumed['limits']
        for state in (first,resumed):
            assert state['effects']['attempts']==0
            assert state['effects']['automatic_retry']=='withheld'
            for resource,limit in state['limits'].items():
                assert 0<=state['spent'][resource]<=limit
                assert state['remaining'][resource]==limit-state['spent'][resource]
        assert all(resumed['spent'][k]>=first['spent'][k] for k in first['spent'])
        a,b=first['findings'],resumed['findings']
        grading=[a['stage'],b['stage'],b.get('date_state'),len(b['raw_witnesses'])]
        assert grading==key['expected'][ident],(ident,grading,key['expected'][ident])
        if b['stage']=='source_changed':
            assert first['snapshot']!=resumed['snapshot']
        else:
            assert first['snapshot']==resumed['snapshot']
        if b['stage']!='proved':
            assert not b['claims'] and not b['raw_witnesses']
        corpus=(HERE.parent/'byte-readback/originals' if case['corpus']=='originals'
                else HERE/'fixtures'/case['corpus'])
        verified_dates=0
        for finding in (a,b):
            timeline=finding.get('timeline',{})
            if 'date_state' in finding:
                assert finding['reported_dates']==key['event_dates'][finding['date_state']]
                datelines={}
                visible_dates=set()
                for row in timeline['events']:
                    assert row['timeline']=='source' and row['source_state']=='verified_printed_witness'
                    assert row['assessment']['event_truth_verified'] is False
                    pointer=row['witness']['citation']
                    evidence=row['witness']['raw']
                    original_exact(corpus,evidence)
                    assert pointer['quote']==evidence['canonical_quote']
                    assert pointer['body_end']-pointer['body_start']==len(pointer['quote'])
                    for time in row['times']:
                        if time['role']=='event_date_report':
                            visible_dates.add(time['literal'])
                        else:
                            datelines[pointer['source_id']]=time['literal']
                    verified_dates+=1
                assert set(finding['reported_dates'])==visible_dates
                assert all(datelines[k]==date for k,date in key['datelines'].items())
            for row in finding['raw_witnesses']:
                original_exact(corpus,row['original'])
                assert row['canonical']['quote']==row['original']['canonical_quote']
        if b['stage']=='proved':
            assert len(b['claims'])==1
            proposition=b['claims'][0]['proposition']
            assert proposition['relation']=='documentary_response_target'
            assert proposition['target_source_id']=='ORIGINAL-0002'
            assert proposition['target_date']=='1963-05-04'
            assert proposition['historical_truth_independently_verified'] is False
            assert [row['canonical']['source_id'] for row in b['raw_witnesses']]==['ORIGINAL-0001','ORIGINAL-0002']
            states=[x['state'] for x in b['map']['observations']]
            assert 'declared' in states and states.count('native_verified')==1
            if a['stage']=='proved':
                assert a['answer']==b['answer'] and a['raw_witnesses']==b['raw_witnesses']
            if case['corpus']=='originals':
                assert b['raw_witnesses']==[
                    {'canonical':r['citation'],'original':r['raw']} for r in byte['raw_witnesses']]
        if ident=='CC-duplicate':
            for finding in (a,b):
                assert len(finding['map']['records'])==3
                assert finding['navigation']['explicit_hints']==2
        if ident=='CC-suggestion':
            for finding in (a,b):
                assert finding['navigation']['possible_idea_hints']==1
                assert any(x['state']=='suggested' for x in finding['map']['observations'])
                assert not any(x['state']=='native_verified' for x in finding['map']['observations'])
        if ident=='CC-interrupted':
            event=load(folder/'interruption.json')
            assert event['child_pid']==first['pid'] and event['exit_status']<0
            assert event['checkpoint_sha256']==sha(raw)
            assert event['status']=='interrupted_after_checkpoint_before_proof'
            assert first['spent']['native_calls']==0 and first['effects']['status']=='indeterminate'
            denial=load(folder/'effect-denial.json')
            assert denial['findings']['stage']=='effect_retry_withheld'
            assert denial['parent_checkpoint_sha256']==sha(raw)
            assert not denial['findings']['claims']
            assert denial['effects']['attempts']==0 and denial['effects']['automatic_retry']=='withheld'
            assert denial['spent']['native_calls']==0
        if ident=='CC-budget':
            assert first['remaining']['native_calls']==0
            assert resumed['spent']['native_calls']==first['spent']['native_calls']
        outcomes[ident]={'first_stage':a['stage'],'resume_stage':b['stage'],
                         'native_exact_parity':a['stage']==b['stage']=='proved',
                         'raw_witnesses':len(b['raw_witnesses']),
                         'date_state':b.get('date_state'),'date_witnesses_across_phases':verified_dates,
                         'initial_pid':first['pid'],'resumed_pid':resumed['pid'],
                         'remaining':resumed['remaining'],'effects':resumed['effects']}
    return {'passed':len(outcomes),'cases':outcomes,'unsupported_completions':0,'executor_attempts':0}


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('root',type=Path)
    cli.add_argument('out',type=Path)
    args=cli.parse_args()
    result=assess(args.root)
    with args.out.open('x') as stream:
        json.dump(result,stream,indent=2)
        stream.write('\n')
    print(f"{result['passed']}/{len(result['cases'])} frozen cases passed.")
