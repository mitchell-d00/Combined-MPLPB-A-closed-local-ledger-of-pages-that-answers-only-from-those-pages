import gzip
import json
from pathlib import Path
import sys

p=Path(sys.argv[1])
dest=Path(sys.argv[2])

def unpack(path):
    with gzip.open(path,'rt', encoding='utf-8') as stream:
        return json.load(stream)

def native(answer):
    return {k:answer[k] for k in ('kind','answer_supported','diagnostic','claims','missing','text')}

def cases(path):
    return {row['id']:row for row in unpack(path)['cases']}

direct = ('FRUS01-DIRECT-01','FRUS01-DIRECT-02')
paired = {}
proof_contracts = {}
scale=[]
for tier in (22,23,58,100,500,1000):
    b = p/('boundary-first' if tier<24 else 'larger-first')
    file=f'{tier}.json.gz'
    before, after = cases(b/file), cases(p/'scale-first'/file)
    assert before.keys()==after.keys()
    if tier < 24:
        same = [i for i in after if i not in direct and native(before[i]['answer'])==native(after[i]['answer'])]
        assert len(same)==75
        paired[tier] = same
    assert native(before['FRUS01-DIRECT-05']['answer'])==native(after['FRUS01-DIRECT-05']['answer'])
    proof_contracts.setdefault('base', {i:native(before[i]['answer']) for i in direct})
    for i in direct:
        assert native(after[i]['answer'])==proof_contracts['base'][i]
        assert after[i]['grade']=='exact_link'
    rows=[]
    for i in direct:
        row=after[i]
        support=row['answer']['documentary_support']
        rows.append({'id':i, 'baseline':before[i]['grade'], 'candidate':row['grade'],
          'routing':support['routing'],'timing':row['timing'],
          'exact_witnesses':support['admission']['passages_admitted'],
          'display_characters':support['admission']['characters_admitted'],
          'verified_targets':support['eligible_target_count'],'final_source_state':support['final_source_state']})
    scale.append({'tier':tier, 'rows':rows})

withdrawals={}
for phase in ('boundary-first','scale-first'):
    withdrawals[phase]=[unpack(p/phase/(i+'-withdrawn.json.gz'))['passed'] for i in direct]
    assert withdrawals[phase]==[True,True]
development={row['id']:row['grade'] for f in (p/'development-first').glob('*.json.gz') if (row:=unpack(f))}
assert len(development)==30 and set(development.values())=={'pass'}

def historical(folder):
    pack=unpack(p/folder/'packets.json.gz')
    return {i:native(a) for packet in pack for i,a in zip(packet['ids'], packet['standalone'], strict=True)}

history1, history2=historical('history-baseline'),historical('history-candidate')
assert len(history1)==22 and history1==history2
seams1,seams2=[json.loads((p/f'seams-{phase}.json').read_bytes()) for phase in ('baseline','candidate')]
assert seams1['cases']==seams2['cases']
assert seams1['native_outcomes']==seams2['native_outcomes']
dest.write_text(json.dumps({'scale':scale,'non_target_preservation':paired,'withdrawal_controls':withdrawals,
  'development':development,'historical':{'ids':list(history2),'outcomes':seams2['native_outcomes'],
  'native_contracts_matched':22,'seam_rows_matched':22}}, indent=2)+'\n')
print('Scale links 12/12, separate preserve 150/150, exact historical 22/22, seams 22/22 and controls 30/30')
