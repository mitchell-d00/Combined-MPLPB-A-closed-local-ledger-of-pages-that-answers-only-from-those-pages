// Public JavaScript contract exercised against the real Python browser bridge.
// Standard Node/Python only; isolated save folder and no live source requests.
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const {spawn,spawnSync}=require('node:child_process'),{createInterface}=require('node:readline');
const html=fs.readFileSync('index.html','utf8');
const code=html.match(/\/\/ BEGIN MPLPB PUBLIC API[^\n]*\n([\s\S]*?)\/\/ END MPLPB PUBLIC API/)[1];
const python=spawn(process.env.PYTHON||'python3',['-u','-c',`
import asyncio, json, sys, tempfile
from pathlib import Path
from unittest.mock import patch
from urllib.parse import parse_qs, urlsplit
import hashlib
from browser import bridge as B
from tools.ledger_ui import App
network_calls=[]
async def fixture_remote(url):
 network_calls.append(url)
 q=parse_qs(urlsplit(url).query)
 if 'srsearch' in q:
  payload={'query':{'search':[{'title':'Cat','pageid':1,'snippet':'navigation only'}]}}
 else:
  assert q['titles']==['Cat']
  text='Cat is an animal in this synthetic API test.'
  payload={'query':{'pages':{'1':{'title':'Cat','pageid':1,'revisions':[{'revid':100,'timestamp':'2026-10-08T12:00:00Z','slots':{'main':{'*':text,'sha1':hashlib.sha1(text.encode()).hexdigest(),'contentmodel':'wikitext'}}}]}}}}
 return json.dumps(payload).encode(), {'url':url,'retrieved_at':'2026-10-08T12:01:00Z','http_status':200}
with tempfile.TemporaryDirectory() as folder:
 B.app=App(topic_base=Path(folder)/'topics')
 with patch.object(B, 'remote', fixture_remote), patch.object(B, 'web_plan', side_effect=AssertionError('Unexpected crawler')), patch('urllib.request.urlopen', side_effect=AssertionError('Unexpected network')):
  for line in sys.stdin:
   request=json.loads(line)
   if request['url']=='test:network-count':
    print(json.dumps(len(network_calls)),flush=True)
    continue
   print(asyncio.run(B.call_json(request['url'],request['payload'])),flush=True)
`],{stdio:['pipe','pipe','inherit']});
const pending=[];
createInterface({input:python.stdout}).on('line',line=>{
 const item=pending.shift();if(!item)return;
 try{const data=JSON.parse(line);if(data._browser_transport_error)throw Error(data._browser_transport_error);item.resolve(data);}catch(e){item.reject(e);}
});
python.on('exit',code=>{for(const item of pending.splice(0))item.reject(Error('Bridge exited: '+code));});
function transport(url,options){return new Promise((resolve,reject)=>{
 pending.push({resolve,reject});python.stdin.write(JSON.stringify({url,payload:options?.body||''})+'\n');
});}
let release;
const started=new Promise(resolve=>release=resolve),calls=[];
const context=vm.createContext({URLSearchParams,api:async(url,options)=>{await started;calls.push(url);return transport(url,options);}});
vm.runInContext(code,context);
const api=context.MPLPB;
function success(result){assert.equal(result.ok,true,JSON.stringify(result));return result.data;}
function checkTeamBuildingDiscovery(){
 const fixture=`
  import assert from 'node:assert/strict';
  import {readFileSync} from 'node:fs';
  const manifest=JSON.parse(readFileSync('.well-known/mplpb.json','utf8'));
  const path=new URL(manifest.repository).pathname;
  const explicit=process.env.FIXTURE_PR;
  const empty=process.env.FIXTURE_EMPTY;
  const head='a'.repeat(40);
  globalThis.fetch=async reference=>{
   const url=new URL(reference);
   if(url.hostname==='raw.githubusercontent.com'||url.hostname.endsWith('.github.io'))
    return {ok:true,json:async()=>manifest};
   assert.equal(url.hostname,'api.github.com');
   if(url.pathname==='/repos'+path+'/pulls'){
    assert(!explicit);
    assert.equal(url.searchParams.get('state'),'all');
    assert.equal(url.searchParams.get('sort'),'created');
    assert.equal(url.searchParams.get('direction'),'desc');
    assert.equal(url.searchParams.get('per_page'),'1');
    return {ok:true,json:async()=>empty?[]:[{number:101}]};
   }
   const number=explicit||'101';
   assert.equal(url.pathname,'/repos'+path+'/pulls/'+number);
   return {ok:true,json:async()=>({html_url:manifest.repository+'/pull/'+number,
    head:{sha:head,repo:{full_name:'test-owner/test-repo'}},merged:true,
    body:process.env.FIXTURE_BODY ?? (explicit?'**Current PR head** \`'+head+'\`':'Report needs reconciliation.')})};
  };
 `;
 const preloader='data:text/javascript;base64,'+Buffer.from(fixture).toString('base64');
 const manifest=JSON.parse(fs.readFileSync('.well-known/mplpb.json','utf8'));
 const {repository,site}=manifest;
 function run(url,role,env={}){
  const child=spawnSync(process.execPath,['--import',preloader,'tools/mplpb_agent_bridge.mjs',url,'--'+role],{
   encoding:'utf8',env:{...process.env,...env}
  });
  assert.equal(child.status,0,child.stderr);
  return JSON.parse(child.stdout);
 }
 for(const [url,role] of [[repository,'al'],[site,'betty']]){
  const live=run(url,role).live_pull_request;
  assert.equal(live.pull_request,repository+'/pull/101');
  assert.equal(live.report_matches_current_head,false);
  assert(live.handoff_at_current_head.includes('/test-owner/test-repo/blob/'+live.current_head));
 }
 const pinned=run(repository+'/pull/97','betty',{FIXTURE_PR:'97'}).live_pull_request;
 assert.equal(pinned.pull_request,repository+'/pull/97');
 assert.equal(pinned.report_matches_current_head,true);
 assert.equal(run(repository,'al',{FIXTURE_EMPTY:'1'}).live_pull_request,null);
 const tick=String.fromCharCode(96), fence=tick.repeat(3), h='a'.repeat(40), s='c'.repeat(40);
 const pin=value=>'**Current PR head** '+tick+value+tick;
 const controls=[
  ['~~~markdown\n'+pin(h)+'\n~~~\n'+pin(s),s],
  [fence+tick+'markdown\n'+fence+'\n'+pin(h)+'\n'+fence+tick+'\n'+pin(s),s],
  ['~~~\n'+fence+'\n'+pin(h)+'\n~~~\n'+pin(s),s],
  [fence+'markdown\n'+pin(h),null],
  ['   ~~~markdown\r\n'+pin(s)+'\r\n   ~~~\r\n'+pin(h),h],
  [fence+'\n'+pin(s)+'\n'+fence+tick+tick+'\n'+pin(h),h],
  [fence+'\n'+fence+' trailing-info\n'+pin(h),null],
 ];
 for(const role of ['al','betty']) for(const [body,expected] of controls){
  const live=run(repository,role,{FIXTURE_BODY:body}).live_pull_request;
  assert.equal(live.report_head,expected);
  assert.equal(live.report_matches_current_head,expected===h);
 }
}
function checkFrozenReportPins(){
 const folder=fs.mkdtempSync(require('node:path').join(require('node:os').tmpdir(),'mplpb-pin-contract-'));
 try {
  const child=spawnSync(process.env.PYTHON||'python3',[
   'tools/replay_report_pins.py','--runtime','.',
   '--fixtures','evaluation/report-pins/2026-11-25/fixtures.json',
   '--output',require('node:path').join(folder,'replay.json')
  ],{encoding:'utf8',timeout:390000});
  assert.equal(child.status,0,child.stderr+child.stdout);
 } finally {fs.rmSync(folder,{recursive:true,force:true});}
}
async function tests(){
 checkFrozenReportPins();
 checkTeamBuildingDiscovery();
 assert.equal(api.version,'1.0.0');assert(Object.isFrozen(api));
 const help=api.help();help.methods.query='changed';assert.notEqual(api.help().methods.query,'changed');
 let settled=false;const waiting=api.ready().then(r=>{settled=true;return r;});
 await new Promise(resolve=>setImmediate(resolve));assert.equal(settled,false);release();
 assert(success(await waiting).corpora.some(c=>c.key==='logic'));
 assert(success(await api.listCorpora()).some(c=>c.key==='studio'));
 const discovered=success(await api.handshake());
 assert.equal(discovered.protocol,'mplpb-agent-handshake');
 assert.equal(discovered.remoteHttpQuery,false);
 assert.equal(discovered.system_review.schema,'mplpb-system-review-v1');
 assert.deepEqual(Array.from(discovered.system_review.required_paths,p=>p.id),['nabu','shamash','enki','nisaba']);
 const reviewHelp=api.help();reviewHelp.system_review.required_paths.pop();assert.equal(api.help().system_review.required_paths.length,4);
 assert(discovered.corpora.some(c=>c.key==='logic'));
 assert(api.functions().includes('relay'));
 const betty = success(await api.betty());
 const al = success(await api.al());
 assert.equal(betty.role.starter,'Run Betty');
 assert.equal(al.role.starter,'Run Al');
 assert.equal(al.role.step,'public_evidence_review');
 assert.match(al.pipeline.public_manifest_url,/raw\.githubusercontent\.com/);
 assert.match(al.pipeline.web_only_review,/JavaScript and terminal commands are optional/);
 assert.match(betty.relay.betty_calls_al,/report for Al.*every push/);
 assert.match(al.role.first_steps[0],/Read the repository deeply first/);
 assert.equal(betty.role.first_steps[0],al.role.first_steps[0]);
 assert.equal(betty.role.first_steps[1],al.role.first_steps[1]);
 assert.match(al.role.first_steps[1],/Read this public agent API manifest/);
 assert.match(al.role.first_steps[2],/Al review step active/);
 for(const role of [al.role,betty.role]){
  assert.match(role.first_steps[3],/explicit task or PR from the user/);
  assert.match(role.first_steps[3],/verify its applied report against the current head/);
  assert.match(role.first_steps[3],/Use Charon to recover an unresolved track/);
 }
 assert(!api.functions().includes('charon'));
 assert.equal(betty.role.confirmation,'Betty implementation step active.');
 assert.equal(al.role.confirmation,'Al review step active.');
 assert.match(al.role.relationship,/judges Betty’s reported results/);
 assert.match(betty.role.relationship,/receives Al’s advice through the directing user/);
 assert.match(betty.role.relationship,/acts within that user’s authorized scope/);
 assert.deepEqual(betty.start_order,['betty','al']);
 assert.match(al.relay.maintainer_relays,/copies Al’s response from the separate Al chat/);
 assert.match(betty.relay.betty_updates_pr,/authorized tests.*same live PR/);
 assert.deepEqual(betty.source_archives,al.source_archives);
 assert.match(betty.repository_handoff, /HANDOFF\.md#betty-report-for-al$/);
 assert.match(al.resume.verify,/head\.sha/);
 assert.match(al.resume.pole_evaluation_report.acceptance,/Zero false-supported bridges/);
 assert(al.resume.pole_evaluation_report.fields.includes('tested source commit and archive SHA-256'));
 const discovery=new URL(al.resume.latest_pull_request_api);
 assert.equal(discovery.hostname,'api.github.com');
 assert.equal(discovery.searchParams.get('state'),'all');
 assert.equal(discovery.searchParams.get('sort'),'created');
 assert.deepEqual(betty.resume,al.resume);
 assert.equal(betty.source_archives.exact_release_assets,'unavailable');
 for (const archive of betty.source_archives.entries) {
  assert.match(archive.sha256,/^[a-f0-9]{64}$/);
  assert.match(archive.tested_source_commit,/^[a-f0-9]{40}$/);
  assert(archive.source_snapshot_url.endsWith('/'+archive.tested_source_commit+'.zip'));
 }

 const q='What is Dungeons and Dragons?';
 const direct=await transport('/api/query',{body:JSON.stringify({corpus:'logic',question:q,profile:'internal'})});
 const answer=success(await api.query(q,{corpus:'logic'}));assert.deepEqual(answer,direct);
 assert.equal(answer.reader.kind,'return');assert(answer.reader.citation);
 const argus=success(await api.query(q,{corpus:'logic',effort:'argus'}));
 assert.deepEqual(argus.reader,answer.reader);
 assert.equal(argus.advanced.effort.setting,'argus');
 assert.equal(argus.advanced.inspection,null);
 const deeper=success(await api.query('How should an operator inspect records safely?',{corpus:'logic',effort:'argus'}));
 assert.equal(deeper.advanced.inspection.path,'investigate');
 assert.equal(deeper.advanced.answer_supported,false);
 assert.equal((await api.query(q,{corpus:'logic',effort:'invented'})).code,'INVALID_ARGUMENT');
 assert.equal((await api.query(q,{corpus:'logic',mode:'candidates',effort:'argus'})).code,'INVALID_ARGUMENT');
 const strict=success(await api.relay(q,{corpus:'logic'}));
 assert.equal(strict.reply,answer.reader.text);
 assert.equal(strict.kind,answer.reader.kind);
 assert.deepEqual(strict.decision,answer.reader);
 assert.equal(strict.suggestions.length,0);
 const noAnswer=success(await api.relay('unfindable zzzzzzz',{corpus:'logic'}));
 assert.equal(noAnswer.kind,'not_in_corpus');
 assert.equal(noAnswer.suggestions.length,0);
 assert.equal((await api.relay('hello',{corpus:'logic',mode:'other'})).code,'INVALID_ARGUMENT');
 assert.equal((await api.relay('hello',{corpus:'logic',mode:'chat',includeSuggestions:'yes'})).code,'INVALID_ARGUMENT');
 assert.equal((await api.relay('hello',{corpus:'logic',mode:'query',allowNetwork:true})).code,'INVALID_ARGUMENT');
 const chatRelay=success(await api.relay('hello',{corpus:'logic',mode:'chat'}));
 assert.equal(chatRelay.reply,chatRelay.response.message);
 assert.equal(chatRelay.suggestions.length,0);
 assert.equal(Object.hasOwn(chatRelay.response,'suggestions'),false);
 const optInRelay=success(await api.relay('What could I ask?',{corpus:'logic',mode:'chat',session:chatRelay.session,includeSuggestions:true}));
 assert.equal(optInRelay.reply,optInRelay.response.message);
 assert.deepEqual(optInRelay.suggestions,optInRelay.response.suggestions||[]);

 assert.equal(success(await api.query('Phrynomedusa vanzolinii Hyundai Engineering and Construction',{corpus:'canned'})).reader.kind,'ambiguous');
 assert.equal(success(await api.query('unfindable zzzzzzz',{corpus:'logic'})).reader.kind,'not_in_corpus');
 assert.notEqual(success(await api.query('Phrynomedusa vanzolinii',{corpus:'canned',profile:'external'})).reader.kind,'return');
 const assistedUnavailable=success(await api.query('How should an operator restart a worker?',{corpus:'logic',mode:'assisted'}));
 assert.equal(assistedUnavailable.reader.answer_supported,false);
 assert.notEqual(assistedUnavailable.reader.kind,'return');
 assert(assistedUnavailable.reader.answer_contract);
 const candidates=success(await api.query('Phrynomedusa vanzolinii',{corpus:'canned',mode:'candidates'}));assert.equal(candidates.reader.kind,'candidate_only');
 const pages=success(await api.listPages({corpus:'logic'}));const page=pages.pages.find(p=>p.eligible);
 assert(success(await api.readPage(page.path,{corpus:'logic'})).text);
 assert.equal((await api.readPage('../../LICENSE',{corpus:'logic'})).ok,false);
 const blocked=success(await api.listPages({corpus:'canned',profile:'external'})).pages.find(p=>!p.eligible);
 assert.equal((await api.readPage(blocked.path,{corpus:'canned',profile:'external'})).ok,false);
 success(await api.getHistory({corpus:'logic'}));
 const before=calls.length;
 for(const result of await Promise.all([
  api.query(q),api.query('',{corpus:'logic'}),api.query(q,{corpus:'logic',mode:'invent'}),
  api.chat('hi',{corpus:'logic',auto_wiki:true}),api.chat('hi',{corpus:'logic',session:null}),
  api.chat('hi',{corpus:'logic',allowNetwork:'true'}),api.chat('hi',{corpus:'logic',autoWiki:true}),
  api.chat('hi',{corpus:'logic',wiki:'web'}),
  api.createCollection(''),api.importSource({}),api.listPages([])
 ])){assert.equal(result.ok,false);assert.equal(result.code,'INVALID_ARGUMENT');}
 assert.equal(calls.length,before);
 assert.equal((await api.query(q,{corpus:'missing'})).code,'ENGINE_ERROR');
 // Queue snapshots options before any asynchronous work.
 const opts={corpus:'logic'};const snapshot=api.query(q,opts);opts.corpus='missing';success(await snapshot);
 const chat=success(await api.chat('remember I study dinosaurs',{corpus:'logic'}));
 const session=chat.session;assert(session);
 for(const message of ['search Cat','find Cat','import Cat','please search for Cat','look up Cat','cool, search Cat']){
  const result=await api.chat(message,{corpus:'logic',session});
  assert.equal(result.ok,false,message+': '+JSON.stringify(result));assert.equal(result.code,'NETWORK_DISABLED',message);
 }
 const resumed=success(await api.resumeChat(session));assert.equal(resumed.chain_intact,true);assert.equal(resumed.turns.length,1);
 assert.equal(await transport('test:network-count'),0);
 const found=success(await api.chat('find Cat',{corpus:'logic',allowNetwork:true,wiki:'english'}));
 assert.equal(found.response.kind,'search');assert.equal(await transport('test:network-count'),1);
 const captured=success(await api.chat('import Cat',{corpus:'logic',allowNetwork:true}));
 assert.equal(captured.response.kind,'import');assert.equal(await transport('test:network-count'),2);
 const localFollowup=success(await api.chat('what is it?',{corpus:captured.corpus,session:captured.session}));
 assert.equal(localFollowup.response.kind,'return');assert.equal(await transport('test:network-count'),2);
 // Network permission is per call, never inherited from the prior online turn.
 assert.equal((await api.chat('find Cat',{corpus:captured.corpus,session:captured.session})).code,'NETWORK_DISABLED');
 assert.equal(await transport('test:network-count'),2);
 assert(resumed.notes.includes('I study dinosaurs'));
 const followup=success(await api.chat('what do you remember about me?',{corpus:'logic',session}));assert.equal(followup.session,session);
 assert.equal(success(await api.exportChat(session)).turns.length,2);
 const independent=success(await api.chat('hello',{corpus:'logic'}));assert.notEqual(independent.session,session);
 const collection=success(await api.createCollection('API local fixture'));
 success(await api.importSource({corpus:collection.corpus,title:'Local fixture',url:'https://example.org/local',text:'Local fixture stores supplied text, not fetched content.'}));
 const importedPages=success(await api.listPages({corpus:collection.corpus})).pages;
 assert.equal(importedPages.length,1);
 assert.match(success(await api.readPage(importedPages[0].path,{corpus:collection.corpus})).text,/supplied text/);
 // A supplied title and bytes do not become a strict supported answer.
 assert.notEqual(success(await api.query('Local fixture',{corpus:collection.corpus})).reader.kind,'return');
 // The public client carries typed comprehension and its source citations.
 const reading=success(await api.createCollection('Reading inventory'));
 success(await api.importSource({corpus:reading.corpus,title:'Field inventory',url:'https://example.org/reading',
  text:'Shore Walker was seen near Reed Lake on 2026-02-03 twice.\nShore Walker may live in Pine Marsh.'}));
 for(const [question,relation,location] of [
  ['Where has Shore Walker been seen?','observation','Reed Lake'],
  ['Where does Shore Walker live?','habitation','Pine Marsh']]){
  const read=success(await api.query(question,{corpus:reading.corpus,profile:'internal'})).reader;
  assert.equal(read.answer_supported,true);
  assert.equal(read.answer_contract.reading_comprehension.relation,relation);
  assert.equal(read.answer_contract.reading_comprehension.assertions[0].location,location);
  const assertion=read.answer_contract.reading_comprehension.assertions[0];
  if(relation==='observation'){
   assert.equal(assertion.declared_count,2);
   assert.equal(assertion.spatial_relation,'near');
  }else assert.equal(assertion.modality,'possible');
  assert.equal(read.answer_contract.reading_comprehension.independent_event_count,null);
  assert.match(read.citation,/@sha256:/);
 }
 // Roles, dates and counts travel through the same public native bridge.
 const roles=success(await api.createCollection('Reading roles'));
 success(await api.importSource({corpus:roles.corpus,title:'Attributed source',url:'https://example.org/roles',
  text:'Tessa Quill reported that Mira Cove saw Shore Walker near Reed Lake on 2026-02-03 twice.'}));
 for(const [question,projection,value] of [
  ['Who saw Shore Walker?','observers','Mira Cove'],
  ['Who reported seeing Shore Walker?','reporters','Tessa Quill'],
  ['When was Shore Walker seen?','dates','2026-02-03'],
  ['How many times has Shore Walker been seen?','count_total',2]]){
  const read=success(await api.query(question,{corpus:roles.corpus,profile:'internal'})).reader;
  assert.equal(read.answer_supported,true);
  const detail=read.answer_contract.reading_comprehension;
  assert.equal(detail.projection,projection);
  assert.equal(detail.projection_values.length,1);
  assert.equal(detail.projection_values[0],value);
  assert.match(read.citation,/@sha256:/);
 }
 success(await api.resetChat(session));assert.equal((await api.resumeChat(session)).ok,false);
 assert.equal(success(await api.listPages({corpus:collection.corpus})).pages.length,1);
 success(await api.query(q,{corpus:'logic'})); // queue survives errors
 const failed=vm.createContext({URLSearchParams,api:async()=>{throw Error('Browser save failed');}});vm.runInContext(code,failed);
 assert.equal((await failed.MPLPB.ready()).ok,false);
 assert.match((await failed.MPLPB.query(q,{corpus:'logic'})).error,/save failed/);
 const online=vm.createContext({URLSearchParams,browserApi:()=>{},api:async(url,options)=>JSON.parse(options.body)});vm.runInContext(code,online);
 const forwarded=success(await online.MPLPB.chat('Tell me about Cat',{corpus:'logic',allowNetwork:true,autoWiki:true,wiki:'english'}));
 assert.equal(forwarded.local_only,false);assert.equal(forwarded.auto_wiki,true);assert.equal(forwarded.wiki,'english');
 assert.equal(success(await online.MPLPB.chat('hello',{corpus:'logic'})).local_only,true);
 assert.equal((await api.chat('hello',{corpus:'logic',allowNetwork:true,autoWiki:true})).code,'INVALID_ARGUMENT');
 console.log('PASS JavaScript API: real engine parity, ambiguity/refusal, delivery profiles, offline default, opt-in Wikipedia fixtures, sessions, imports, validation, readiness and error recovery.');
}
tests().catch(error=>{console.error(error);process.exitCode=1;}).finally(()=>python.stdin.end());
