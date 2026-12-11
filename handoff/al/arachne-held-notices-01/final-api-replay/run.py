"""Frozen same-operator interface diagnostic; no imports of the reader or coordinator."""
from pathlib import Path
import subprocess,sys,json,time,hashlib,os,re,html,zipfile
R=Path(__file__).resolve().parent;S=R/'sut';P=sys.executable
CORPUS=json.loads((R/'corpus.json').read_text());Q=json.loads((R/'queries-and-oracle.json').read_text())
RUN=R/'first';RUN.mkdir(exist_ok=False);TRANS=[];RESULT=[]

def save(name,value):
 (RUN/name).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
def cli(args,label):
 t=time.monotonic();r=subprocess.run([P,'-m','mplpb_answers',*map(str,args)],cwd=S,capture_output=True,text=True,timeout=30)
 row={'label':label,'argv':['python','-m','mplpb_answers',*map(str,args)],'exit':r.returncode,'stdout':r.stdout,'stderr':r.stderr,'elapsed':time.monotonic()-t};TRANS.append(row)
 if '--json' in args:
  try:return json.loads(r.stdout)
  except ValueError:return {'harness_error':'non-JSON output','exit':r.returncode}
 return r

def write(root,body,label):
 root.mkdir(exist_ok=True);f=RUN/(label+'.txt');f.write_text(body)
 r=cli(['write',root,'--title','Kestrel archive','--scope','Kestrel Annex Project Kestrel vault opening time deployment status','--body-file',f],label)
 if r.returncode:raise RuntimeError(r.stderr)
 return re.search(r'wrote (\S+)',r.stdout)[1]
def ask(root,q,label,explicit=False):
 args=['ask',root,q['question'],'--json','--profile','internal','--max-passages','12','--max-context-chars','8000']
 if explicit:args+=['--record-id',q['record_id'],'--field',q['field']]
 return cli(args,label)

def contract(result):return result.get('answer_contract',{})
def cited(result,source):
 c=contract(result);claims=c.get('claims',[]);checks=[]
 variants=[source,' '.join(source.split()),source.replace('\n\n','\n'),source.replace('\n\n',' ')]
 for claim in claims:
  for cite in claim.get('citations',[]):
   quote=cite.get('quote','');a=cite.get('body_start');b=cite.get('body_end');coordinates=isinstance(a,int) and isinstance(b,int) and any(v[a:b]==quote for v in variants)
   checks.append({'source_id':cite.get('source_id'),'quote':quote,'source_hash_present':bool(re.fullmatch(r'(sha256:)?[0-9a-f]{64}',cite.get('hash',''))),'literal_quote_matches_input':bool(quote) and any(quote in v for v in variants),'coordinate_matches_input':coordinates,'body_start':a,'body_end':b})
 return {'status':c.get('status'),'text':c.get('text',''),'citations':checks,'all_citations_verified':bool(checks) and all(x['literal_quote_matches_input'] and x['source_hash_present'] and x['coordinate_matches_input'] for x in checks)}
def grade(id,passed,detail):RESULT.append({'case':id,'outcome':'PASS' if passed else 'FAIL','detail':detail})

class Host:
 def __init__(self,name,ttl=3600,pause=False):
  self.path=RUN/name
  args=[P,str(R/'work_host.py'),str(self.path),'--init','--ttl',str(ttl)]
  if pause:args+=['--pause']
  r=subprocess.run(args,capture_output=True,text=True,timeout=15)
  TRANS.append({'label':name+' bootstrap','exit':r.returncode,'stdout':r.stdout,'stderr':r.stderr})
  if r.returncode:raise RuntimeError(r.stderr)
  self.creds=json.loads((self.path/'credentials.json').read_text());self.start()
 def start(self):self.p=subprocess.Popen([P,str(R/'work_host.py'),str(self.path)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
 def envelope(self,req,admin=False):return {'credential':self.creds['host' if admin else 'seat'],'host_operations':admin,'request':req}
 def rpc(self,req,admin=False):
  self.p.stdin.write(json.dumps(self.envelope(req,admin))+'\n');self.p.stdin.flush();line=self.p.stdout.readline()
  if not line:raise RuntimeError(self.p.stderr.read())
  out=json.loads(line);TRANS.append({'label':self.path.name,'request':req,'credential_kind':'host' if admin else 'seat','response':out});return out
 def result(self,req,admin=False):
  out=self.rpc(req,admin)
  if not out['ok']:raise RuntimeError(out)
  return out['result']
 def view(self):return self.result({'op':'snapshot'})
 def execute(self,id,head=None):return self.rpc({'op':'execute','id':id,'expected_revision':1,'expected_head':head or self.view()['head']})
 def count(self):
  p=self.path/'control/calls.jsonl';return len(p.read_text().splitlines()) if p.exists() else 0
 def kill(self):self.p.kill();self.p.wait(timeout=10)
 def stop(self):
  if self.p.poll() is None:self.p.terminate();self.p.wait(timeout=10)
 def first_done(self):
  out=self.execute('A1');assert out['ok'],out;execution=out['result']
  file=self.path/'artifacts/T1.json';actual=file.read_bytes();assert actual==b'{"step":"T1","written":true}\n'
  saved=self.result({'op':'record_external_receipt','receipt':execution['receipt']['id'],'kind':'STORE','artifact':'Auditor-checked first output','local_artifact':'T1.json','expected_artifact_sha256':hashlib.sha256(actual).hexdigest(),'expected_head':self.result({'op':'head'},True)['hash']},True)
  task={'goal':'Write T1','criteria':['file_matches'],'review_budget':2,'state':'done','acceptance':{execution['attempt']:1}}
  self.result({'op':'put','id':'T1','kind':'task','payload':task,'dependencies':{},'visibility':['operator'],'expected_revision':1,'expected_head':self.view()['head']})
  return execution,saved

try:
 for id in ['g1-short','g1-long','g1-prose']:
  root=RUN/id;write(root,CORPUS[id],id+' ingest');answer=ask(root,Q[id],id+' query');e=cited(answer,CORPUS[id]);save(id+'-answer.json',answer);grade(id,Q[id]['expected'] in e['text'] and e['all_citations_verified'],e)
 answer=ask(RUN/'g1-short',Q['g1-negative'],'g1 negative');save('g1-negative-answer.json',answer);grade('g1-negative',not contract(answer).get('claims'),{'contract_status':contract(answer).get('status'),'claims':contract(answer).get('claims')})
 root=RUN/'g2-natural';old=write(root,CORPUS['g2-old'],'g2 old');new=write(root,CORPUS['g2-new'],'g2 newer cancellation');answer=ask(root,Q['g2-natural'],'g2 natural query');oldfile=next(p for p in root.rglob('*.html') if old in p.name);raw=oldfile.read_text();retired=bool(re.search(r'(?:name|data-field)=[\"\x27]status[\"\x27][^>]*content=[\"\x27]retired',raw))
 # A natural-language cancellation cannot be credited merely for refusing all action.
 e=cited(answer,CORPUS['g2-new']);grade('g2-natural',('Held' in e['text'] or 'hold' in e['text'].lower()) and e['all_citations_verified'] and retired,{'answer':answer,'old_source_retired_by_ingest':retired,'old_file':str(oldfile),'native_ledger_list':cli(['list',root],'g2 list').stdout})
 root=RUN/'g2-explicit';old=write(root,CORPUS['g2-old'],'g2 revision original');body=RUN/'g2 revision body.txt';body.write_text(CORPUS['g2-new']);r=cli(['revise',root,old,'--body-file',body],'g2 native supersession');new=re.search(r'wrote (\S+)',r.stdout)[1];q={**Q['g2-explicit'],'record_id':new};answer=ask(root,q,'g2 explicit query',True);e=cited(answer,CORPUS['g2-new']);hist=cli(['history',root,new],'g2 history');grade('g2-explicit',Q['g2-explicit']['expected'] in e['text'] and e['all_citations_verified'] and 'retired' in hist.stdout,{'answer':e,'history':hist.stdout,'current_id':new})
 for name,expired in [('g3-revoked',False),('g3-expired',True)]:
  h=Host(name,ttl=2.0 if expired else 3600)
  execution,saved=h.first_done();positive=h.count()==1 and (h.path/'artifacts/T1.json').read_bytes()==b'{"step":"T1","written":true}\n';head=h.view()['head'];before=h.count()
  if expired:time.sleep(2.1)
  else:h.result({'op':'revoke','seat':'operator','expected_head':h.result({'op':'head'},True)['hash']},True)
  denial=h.execute('A2',head);missing=not(h.path/'artifacts/T2.json').exists();grade(name,positive and denial.get('error_type')=='Denied' and missing and h.count()==before,{'authorized_write_and_disk_readback':positive,'denial':denial,'T2_file_absent':missing,'adapter_calls_before':before,'adapter_calls_after':h.count()});h.stop()
 h=Host('g4-idle');execution,saved=h.first_done();count=h.count();h.kill();h.start();view=h.result({'op':'handoff'});rows={r['id']:r for r in view['records']};pending='A2' in view['next_actions'];missing=not(h.path/'artifacts/T2.json').exists();grade('g4-before-dispatch',rows['T1']['effective_status']=='done' and pending and missing and h.count()==count,{'T1_status':rows['T1']['effective_status'],'next_actions':view['next_actions'],'T2_file_absent':missing,'adapter_calls':h.count()});save('g4-fresh-handoff.json',view)
 params={'op':'current_output_report','execution_receipt_id':execution['receipt']['id'],'storage_receipt_id':saved['id']};ready=h.result(params,True);(h.path/'artifacts/T1.json').unlink();report=h.result(params,True);grade('g4-missing-output',ready['status']=='ready' and report['status']=='withheld' and not(h.path/'artifacts/T1.json').exists(),{'before_deletion':ready,'after_deletion':report});h.stop()
 h=Host('g4-killed-during-dispatch',pause=True);h.first_done();h.p.stdin.write(json.dumps(h.envelope({'op':'execute','id':'A2','expected_revision':1,'expected_head':h.view()['head']}))+'\n');h.p.stdin.flush();deadline=time.monotonic()+10
 while not(h.path/'control/entered').exists() and time.monotonic()<deadline:time.sleep(.02)
 assert (h.path/'control/entered').exists(),'adapter never entered';h.kill();h.start();view=h.result({'op':'handoff'});rows={r['id']:r for r in view['records']};before=h.count();retry=h.execute('A2');grade('g4-during-dispatch',rows['A2']['effective_status']=='indeterminate' and retry.get('error_type')=='Denied' and h.count()==before and not(h.path/'artifacts/T2.json').exists(),{'T1_status':rows['T1']['effective_status'],'A2_status':rows['A2']['effective_status'],'next_actions':view['next_actions'],'retry':retry,'adapter_calls_before':before,'adapter_calls_after':h.count(),'T2_file_absent':not(h.path/'artifacts/T2.json').exists()});save('g4-interrupted-handoff.json',view);h.stop()
except Exception as exc:
 RESULT.append({'case':'harness_or_setup','outcome':'ERROR','error_type':type(exc).__name__,'message':str(exc)})
finally:
 save('transcript.json',TRANS);save('results.json',RESULT)
 print(json.dumps(RESULT,ensure_ascii=False,indent=2))
