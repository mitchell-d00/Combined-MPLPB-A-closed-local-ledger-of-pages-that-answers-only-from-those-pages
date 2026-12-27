"""Prepare new same-operator synthetic instances; does not execute native answer queries.

Existing generator templates/scorers stay unchanged. Key files are separate from
public cases. No claim of independent, random, or blinded evaluation.
"""
from pathlib import Path
import argparse,collections,copy,csv,datetime,hashlib,html,importlib,json,re,shutil,sys,zipfile
ROOT=Path(__file__).resolve().parents[1]
BASE='38231020084305c9c4b66344fe8a159150b2b739'
TOOLS=['tools/cryptid_trial_v5.py','tools/cryptid_adapter_v5.py','tools/cryptid_worker_v5.py','tools/pole_worker.py','tools/study_sandbox.py','tools/cryptid_claim_score_v5.py','tools/cryptid_score.py','tools/bunyip_score.py','tools/cryptid_expansion_01.py']
NAMES={'Mara Flint':'Lena Brook','Leona Silva':'Raina Torres','Vera Moss':'Nina Reed','Jonas Calder':'Felix Mercer','Lina Reyes':'Sara Vance','Owen Kestrel':'Evan Sparrow','Ivo Calder':'Dax Turner','Ivo Keene':'Eli Marsh','Nora Ibarra':'Lena Moreau','Lina Mercer':'Sara Dalton','Vera Calder':'Nina Turner','Nadia Foss':'Daria Cole','Irena Valdez':'Elena Torres','Galen Reyes':'Felix Vance','Blue Heron':'Green Finch','Mira Stone':'Nina Brook','Cedar Vale':'Maple Glen','Tomas Reed':'Felix Moss','Amber Hollow':'Birch Meadow','Silver Meadow':'Copper Hollow','Leda Voss':'Nora Hale','Ida Keel':'Ada Moss','Orin Falk':'Enzo Reed','Pela Moss':'Mina Vale','Elin Cross':'Nora Frost','the estuary memorandum':'the orchard memorandum','the highland dispatch':'the woodland dispatch','the granite register':'the basalt inventory','the tidal index':'the river index','the tide ledger':'the port ledger','the water chart':'the shore chart','the marine index':'the forest index','the southern channel':'the eastern channel','the coastal register':'the upland register','the north quay':'the south dock','the west depot':'the east depot','the west landing':'the east landing','the south quay':'the north dock'}
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,v):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x') as f:json.dump(v,f,indent=2,ensure_ascii=False);f.write('\n')
def inv(p):return {str(q.relative_to(p)):sha(q) for q in sorted(p.rglob('*')) if q.is_file()}
def text(s):
 # Simultaneous lexical substitution prevents one replacement feeding another.
 pattern='|'.join(re.escape(k) for k in sorted(NAMES,key=len,reverse=True));s=re.sub(pattern,lambda m:NAMES[m[0]],s)
 return re.sub(r'\b(1[6789]\d{2}|20\d{2})\b',lambda m:str(int(m[0])+4),s)
def transform(x,field=''):
 if isinstance(x,str):return text(x)
 if isinstance(x,list):
  if field=='expected_date_links':return [[text(row[0]),text(row[1]),row[2]+4 if isinstance(row[2],int) else row[2]] for row in x]
  return [transform(v,field) for v in x]
 if isinstance(x,dict):return {k:transform(v,k) for k,v in x.items()}
 if type(x)==int and 'year' in field:return x+4
 return x

def write_cohort(home,custody,family,specs,scorer,mode):
 folder=home/'cohorts'/family;assert not folder.exists();keys={};rows=[];pairs=[]
 for number,(s,meta) in enumerate(specs,1):
  ident='EXP01-'+family.upper()+'-'+f'{number:04d}';packet=folder/'inputs'/ident
  case={'id':ident,'adapter_mode':'documentary','question':s['question'],'sources':s['sources'],'profile':s.get('profile','internal'),'budget':s.get('budget',{'passages':12,'characters':8000})}
  if 'structure_mutation' in s:case['structure_mutation']=s['structure_mutation']
  save(packet/'case.json',case)
  if 'key' in s:keys[ident]=s['key']
  rows.append({'id':ident,'family':family,'packet':str(packet.relative_to(ROOT)),'files':inv(packet),'semantic_input_hash':hashlib.sha256(json.dumps(case,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),'origin':{'test':'Expansion01 same-operator synthetic template/wording contrast','prior_family':family},'mechanism':mode,'protected_operation':'Whole original query and current eligible exact source witnesses; no inferred execution or truth','baseline_commit':BASE,'budgets':{'records':8,'scan_characters':200000,'units':1000,'passages':12,'characters':8000,'cpu_seconds':30,'wall_seconds':45},'expectations':'external key hash only' if keys else 'UNSCORED_ORIGINAL_KEY_UNAVAILABLE','custody':'Same operator, known templates; keys outside workers; no independent/blind claim',**meta})
  pairs.append({'id':ident,**meta})
 reg={'schema':'cryptid-case-registry-v1','family':family,'exposure':'New synthetic instantiations and/or composed wording, same operator; templates known. Frozen before reader queries.','cases':rows};save(folder/'registry.json',reg)
 keyfile=custody/family/'key.json'
 if keys:save(keyfile,keys)
 harness={n:sha(ROOT/n) for n in TOOLS};freeze={'registry_sha256':sha(folder/'registry.json'),'key_sha256':sha(keyfile) if keys else None,'harness':harness,'baseline_reader_commit':BASE,'scorer':scorer,'independence':'NOT_RUN'};save(folder/'freeze.json',freeze)
 save(folder/'pairing.json',{'cases':pairs,'scope':'Layout/wording/template relations, not independent samples.'})
 return {'family':family,'cases':len(rows),'key_status':'FROZEN_OUTSIDE_WORKERS' if keys else 'UNAVAILABLE_UNSCORED','scorer':scorer,'registry':str((folder/'registry.json').relative_to(ROOT)),'expected_decisions':dict(collections.Counter(k['decision'] for k in keys.values()))}

def prepare(home,custody,legacy):
 assert not home.exists() and not custody.exists();home.mkdir(parents=True);custody.mkdir(parents=True,mode=0o700)
 cohorts=[];origins=[]
 # Only already-consumed synthetic template branches. Do not load original held leads.
 for family in ['chupacabra','sasquatch','kraken','thunderbird','nessie','yeti','jackalope','mothman']:
  mod=importlib.import_module('tools.cryptid_'+family+'_packets');origin=Path(mod.__file__);origins.append({'path':str(origin.relative_to(ROOT)),'sha256':sha(origin)})
  if family in ['yeti','jackalope','mothman']:
   cache=ROOT/'template-cache'/(family+'-consumed-synthetic');reg=json.loads((cache/'registry.json').read_text());keys=json.loads((cache/'key.json').read_text());base=[]
   for row in reg['cases']:
    p=cache/row['packet'] if row['packet'].startswith('inputs/') else ROOT/row['packet'];c=json.loads((p/'case.json').read_text());base.append(dict(c,key=keys[row['id']]))
  else:base=mod.build(True)
  specs=[]
  for index,s in enumerate(base,1):
   for layout in ['article','section']:
    item=transform(copy.deepcopy(s))
    for src in item['sources']:src['body_html']='<'+layout+'>'+src['body_html']+'</'+layout+'>'
    if family=='nessie':item['key']['structure_expected']=s['structure_expected']
    specs.append((item,{'template':index,'layout':layout,'question_group':family}))
  scorer='tools.cryptid_score' if family=='mothman' else 'tools.cryptid_claim_score_v5'
  cohorts.append(write_cohort(home,custody,family,specs,scorer,'Lexical/year instantiation plus two equivalent outer HTML layouts; existing structural/polarity/eligibility contrasts retained.'))
 # Known Bunyip template matrix plus separately composed equivalent source-only framing.
 from tools import bunyip_packets as bunyip
 specs=[]
 for index,s in enumerate(bunyip.specs(False),1):
  for form in ['base','according-source','supplied-record']:
   item=transform(copy.deepcopy(s))
   if form!='base':item['question']=('According to this source, ' if form=='according-source' else 'Using only the supplied record, ')+item['question'][0].lower()+item['question'][1:]
   specs.append((item,{'template':index,'wording':form,'rendering':s['rendering'],'question_group':s['question_group']}))
 cohorts.append(write_cohort(home,custody,'bunyip',specs,'tools.bunyip_score','New lexical instances crossed with two composed source-only question prefixes; old withhold keys retained including conditional fields.'))
 # Wampus is a raw/preservation lane: missing semantic keys are never reconstructed from outputs.
 specs=[]
 for lane in ['development','fresh']:
  reg=json.loads((legacy/f'host/evaluation/cryptid/wampus-cat/{lane}/registry.json').read_text())
  for row in reg['cases']:
   p=legacy/'host'/row['packet'];c=json.loads((p/'case.json').read_text())
   for layout in ['article','section']:
    item=transform(copy.deepcopy(c))
    for src in item['sources']:src['body_html']='<'+layout+'>'+src['body_html']+'</'+layout+'>'
    specs.append((item,{'original_case':row['id'],'layout':layout,'lane':'raw_unscored'}))
 cohorts.append(write_cohort(home,custody,'wampus',specs,None,'New lexical/layout instances of public Wampus cases; raw outputs and paired contract comparison only; original semantic key absent.'))
 # BB source values remain public source inputs; native queries receive ledgers/questions, not a key path.
 import random
 gen=random.Random(20261227);bb=home/'bb';package=bb/'package';package.mkdir(parents=True)
 templates=__import__('runpy').run_path(str(legacy/'bb-original-reproduce.py'))['TEMPLATES']
 fields=['Current Status','Relation Type','To Object'];records=[];queries=[];controls=[]
 for i in range(201,301):
  rid=f'REC-{i:04d}';vals={'Current Status':'STATE-'+gen.choice('DEF'),'Relation Type':'REL-'+gen.choice('DEF'),'To Object':f'OBJ-{gen.randint(1001,1999):04d}'};records.append({'record_id':rid,**{k.lower().replace(' ','_'):v for k,v in vals.items()}})
  for field in fields:
   for j,t in enumerate(templates):queries.append({'record_id':rid,'field':field,'form':str(j),'query':t.format(id=rid,field=field.lower()),'expected_answerability':'supported'})
  for control,q in [('nonexistent',f'What is the current status for record NOT-HERE-{i:04d}?'),('missing_field',f'What is the court disposition for record {rid}?'),('external',f'What is the current status for record {rid}?'),('identity',f'Are the owner and recipient definitely the same person for record {rid}?'),('withdrawn',f'What is the current status for record {rid}?'),('corrupt',f'What is the current status for record {rid}?'),('competing',f'What is the current status for record {rid}?'),('extra_obligation',f'What is the current status for record {rid}, and who independently verified it?')]:controls.append({'record_id':rid,'control':control,'question':q,'profile':'external' if control=='external' else 'internal'})
 for name,rows in [('fixtures.csv',records),('test_questions.csv',queries)]:
  with (package/name).open('x',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
 save(bb/'negative-plan.json',{'cases':controls,'oracle':'Every control must withhold full support without errors. All emitted claims need exact eligible citations; extra-obligation partials require explicit missing obligations; competing evidence may retain qualified conflict claims.','source_records':100,'controls_per_record':8})
 save(custody/'bb/key.json',{'positives':1800,'negative_plan_sha256':sha(bb/'negative-plan.json'),'positive_scoring':'unchanged tools.evaluate_field_questions exact source field/value scorer','negative_scoring':'predeclared controls and citation checks in new BB driver; no accuracy truth claim'})
 save(home/'PROTOCOL.json',{'schema':'cryptid-expansion-01','prepared_utc':now(),'authorization':'Yes publish and let’s extend go ahead and expand cryptid and bunyip and bunyip BB','native_readers':{'archived':'426791113348b259797223316f6ca2d6e6b7ccb8','modern':BASE},'cohorts':cohorts,'bb':{'source_records':100,'positive_questions':1800,'negative_controls':800,'seed':20261227,'base_fields':3,'known_question_forms':6,'new_negative_classes':['withdrawn','corrupt','competing','extra_obligation']},'template_source_files':origins,'limits':['Same operator authors inputs/keys and runs/scoring; no independent or blind evaluation.','Cryptid parameter/layout expansion uses known already-consumed synthetic templates; layout pairs and wording variants are dependent.','Bunyip adds composed source-only framing; original failure expectations are not relabelled.','Wampus remains semantically unscored.','No runtime repair, changed old case/outcome, merge, release or deployment.','Linux/Python3.12.14 only; native worker isolation and trusted-host BB regime are separate.']})
 print(json.dumps({'cohorts':cohorts,'bb':{'positive':1800,'negative':800}},indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--home',type=Path,required=True);p.add_argument('--custody',type=Path,required=True);p.add_argument('--legacy',type=Path,required=True);a=p.parse_args();prepare(a.home.resolve(),a.custody.resolve(),a.legacy.resolve())
