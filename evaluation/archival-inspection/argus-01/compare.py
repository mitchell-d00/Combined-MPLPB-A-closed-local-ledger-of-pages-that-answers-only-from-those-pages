"""Score Argus first runs against flat parity and the frozen cost thresholds."""
import gzip
import json
from pathlib import Path
from statistics import median
import sys

root=Path(sys.argv[1])
freeze=json.loads(Path(sys.argv[2]).read_text())
output=Path(sys.argv[3])

def load(p):
    with gzip.open(p,'rt',encoding='utf-8') as reader:
        return json.load(reader)

def cases(p):
    return {a['id']:a for a in (load(f) for f in sorted(p.glob('*.json.gz')))}

def native(row):
    a=row['answer']
    out={k:a[k] for k in ('kind','answer_supported','diagnostic','claims','missing','text')}
    d=a.get('documentary_support') or {}
    out['reference_stage']=d.get('response_stage',d.get('subject_stage'))
    return out

def reports(row):
    raw=row['answer']
    return (raw.get('documentary_support') or {}).get('routing',{})

def stage(row):
    a=row['answer']
    d=a.get('documentary_support') or {}
    return d.get('response_stage',d.get('subject_stage',a['diagnostic']['code']))

flat, chunk = [cases(root/(a+'-development-first')) for a in ('flat','chunk')]
shared={ident:native(chunk[ident])==native(row) for ident,row in flat.items()}
scale=[]
for n in freeze['tiers']:
    b,c=[load(root/(a+'-scale-first')/f'scale-{n}.json.gz') for a in ('flat','chunk')]
    assert len(b)==len(c) and [r['id'] for r in b]==[r['id'] for r in c]
    exact=sum(native(i)==native(j) for i,j in zip(b,c,strict=True))
    links=[j for j in c if j.get('expected_exact_link') is not None]
    real=[reports(row) for row in links]
    scale.append({'tier':n,'cases':len(c),'paired_native_equal':exact,
        'exact_links':sum(r['expected_exact_link'] for r in links),
        'all_citations_exact':all(r['all_citations_exact'] for r in [*b,*c]),
        'classified_records':real[0]['classified_records'],'directory_headers':real[0]['chunk_headers'],
        'headers_checked':real[0]['headers_checked'],'candidate_chunks':real[0]['candidate_chunks'],
        'candidate_records':real[0]['candidate_records'],'candidate_chars':real[0]['candidate_characters'],
        'candidate_lines':real[0]['candidate_lines'],
        'chunk_peak_worker_mib':max(r['process_peak_rss_kib'] for r in links)/1024,
        'flat_peak_worker_mib':max(r['process_peak_rss_kib'] for r in b if r.get('expected_exact_link'))/1024})
withdrawal={}
for name in ('FRUS01-DIRECT-01','FRUS01-DIRECT-02'):
    arms=[load(root/(a+'-scale-first')/(name+'-withdrawn.json.gz')) for a in ('flat','chunk')]
    withdrawal[name] = native(arms[0])==native(arms[1]) and stage(arms[1])=='target_verification'
insertion={}
for r in ('response','subject'):
    row=chunk[r+'-insert-after-lookup']
    next_read=row['next_read']
    first=row['routing_observations'][0]['counts']
    second=next_read['routing_observations'][0]['counts']
    insertion[r]={'first_stage':stage(row),'initial_members':first['eligible_records'],
                  'initial_chunks':first['chunk_headers'],'source_mutation':row['source_mutation'],
                  'next_members':second['eligible_records'],'next_chunks':second['chunk_headers'],
                  'next_stage':stage(next_read),
                  'next_eligible_targets':next_read['answer']['documentary_support']['eligible_target_count'],
                  'claims_first':len(row['answer']['claims']),'claims_next':len(next_read['answer']['claims'])}
    assert first['eligible_records']==2 and second['eligible_records']==3
    assert first['chunk_headers']==2 and second['chunk_headers']==3
bench=json.loads((root/'benchmark-first/efficiency.json').read_text())
measured={}
for name,r in bench.items():
    before, after = r['flat_reused'],r['chunk_reused']
    assert len(before)==len(after)==freeze['benchmark']['warm_queries_per_route_and_arm']
    first=median(before)
    second=median(after)
    base_cost=r['flat_build_s']+sum(before)
    chunk_cost=r['chunk_build_s']+sum(after)
    warm=1-second/first
    amortized=1-chunk_cost/base_cost
    measured[name]=dict(
        flat_build_s=r['flat_build_s'],chunk_build_s=r['chunk_build_s'],
        flat_rebuild_s=r['flat_rebuild_s'],chunk_rebuild_s=r['chunk_rebuild_s'],
        flat_warm_median_s=first,chunk_warm_median_s=second,
        flat_build_plus_12_s=base_cost,chunk_build_plus_12_s=chunk_cost,
        warm_savings=warm,amortized_savings=amortized,
        qualifies=warm>=freeze['benchmark']['min_warm_lookup_and_proof_savings']
            and amortized>=freeze['benchmark']['min_cold_plus_12_warm_savings'])
functional=(all(r['grade'] for r in flat.values()) and all(r['grade'] for r in chunk.values()) and all(shared.values())
       and all(r['paired_native_equal']==r['cases'] and r['exact_links']==2 and r['all_citations_exact'] for r in scale)
       and all(withdrawal.values()))
record=dict(scale=scale,development={'flat':{i:r['grade'] for i,r in flat.items()},
                                       'chunk':{i:r['grade'] for i,r in chunk.items()},
                                       'shared_native_parity':shared},
            insertion=insertion,authentic_withdrawals=withdrawal,performance=measured,functional_pass=functional,
            efficiency_pass=all(r['qualifies'] for r in measured.values()))
output.write_text(json.dumps(record,indent=2)+'\n')
print('Functional gate:',functional,'Efficiency gate:',record['efficiency_pass'])
