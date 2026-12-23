// Transport/storage ordering checks. No graphical browser or IndexedDB implementation.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),{webcrypto}=require('node:crypto');
const workerCode=fs.readFileSync('browser/worker.js','utf8'),clientCode=fs.readFileSync('browser/client.js','utf8');
async function workerTests(){
 const messages=[],events=[];let rejectSave=false,rejectPython=false,rejectNetwork=false;
 const fake={globals:{set:(key,value)=>events.push(key)},FS:{syncfs:(load,cb)=>{events.push('save');cb(rejectSave?Error('quota'):null);}},runPythonAsync:async()=>{events.push('python');if(rejectNetwork)return JSON.stringify({_browser_transport_error:'Local-only API: remote search is disabled'});if(rejectPython)throw Error('source revision conflict');return '{"ok":true}';}};
 const c=vm.createContext({console,Promise,self:{},postMessage:data=>{events.push('response');messages.push(data);},fake,atob,value:null,Uint8Array,TextDecoder,crypto:webcrypto});
 vm.runInContext(workerCode,c);vm.runInContext('py=fake',c);
 c.self.onmessage({data:{id:1,url:'/api/chat'}});c.self.onmessage({data:{id:2,url:'/api/chat'}});await vm.runInContext('queue',c);
 assert.equal(messages.length,2);assert.deepEqual(events.filter(x=>['python','save','response'].includes(x)),['python','save','response','python','save','response']);
 rejectPython=true;c.self.onmessage({data:{id:3,url:'/api/chat'}});await vm.runInContext('queue',c);assert.match(messages.at(-1).error,/source revision conflict/);assert.deepEqual(events.slice(-2),['save','response']);
 rejectPython=false;rejectNetwork=true;c.self.onmessage({data:{id:7,url:'/api/chat'}});await vm.runInContext('queue',c);assert.equal(messages.at(-1).error,'Local-only API: remote search is disabled');rejectNetwork=false;
 rejectPython=false;rejectSave=true;c.self.onmessage({data:{id:4,url:'/api/chat'}});await vm.runInContext('queue',c);assert.match(messages.at(-1).error,/save failed/);
 const count=events.filter(x=>x==='python').length;c.self.onmessage({data:{id:5,url:'/api/chat'}});await vm.runInContext('queue',c);assert.equal(events.filter(x=>x==='python').length,count);assert.match(messages.at(-1).error,/Runtime stopped/);
 const b=vm.createContext({console,Promise,self:{},postMessage:x=>messages.push(x),atob,Uint8Array,TextDecoder,crypto:webcrypto});vm.runInContext(workerCode,b);
 b.self.onmessage({data:{id:6,operation:'initialize',bundle:{runtime_manifest:{'bad':'00'},runtime:{bad:btoa('bad')}}}});await vm.runInContext('queue',b);assert.match(messages.at(-1).error,/Runtime bytes differ/);
}
async function clientTests(){
 const elements={connection:{hidden:true},'connection-error':{textContent:''}},requests=[],storage={};let booted=false;
 class Worker {terminate(){}constructor(url,options){assert.equal(options.type,'module');}postMessage(data){requests.push(data);queueMicrotask(()=>this.onmessage({data:{id:data.id,result:{ok:true}}}));}}
 const c=vm.createContext({console,Promise,Map,Error,JSON,Blob,URL,Worker,WebAssembly,setTimeout,clearTimeout,navigator:{locks:{request:async(name,opts,fn)=>fn({})}},localStorage:{setItem:(k,v)=>{storage[k]=v;storage['mplpb-storage-probe']='1';delete storage['mplpb-storage-probe'];},getItem:k=>storage[k],removeItem:k=>delete storage[k]},document:{getElementById:id=>id==='mplpb-runtime-bundle'?{textContent:JSON.stringify({worker:'test'})}:null},$:key=>elements[key],boot:()=>booted=true});
 vm.runInContext(clientCode,c);vm.runInContext('startBrowserRuntime()',c);await vm.runInContext('runtimeReady',c);await Promise.resolve();assert.equal(booted,true);assert.equal(elements.connection.hidden,true);
 const result=await vm.runInContext('browserApi("/api/chat",{body:"{\\"message\\":\\"hi\\"}"})',c);assert.equal(result.ok,true);assert.equal(requests.at(-1).url,'/api/chat');assert.equal(requests.at(-1).payload,'{"message":"hi"}');
 vm.runInContext('runtimeWorker.onerror({message:"Worker crashed"})',c);
 await assert.rejects(vm.runInContext('browserApi("/api/state")',c),/Worker crashed/);
}

async function startupFailureTests(){
 async function run({storageError,initializeError,blockedLock=false,hang=false,success=false}={}){
  const elements={connection:{hidden:true,dataset:{}},'connection-error':{textContent:'',setAttribute(){}},'connection-retry':{hidden:true},'connection-recovery':{hidden:true},'browser-interface-storage':{hidden:true,textContent:''}},values=new Map();let terminated=0,released=0,created=0,reloads=0,expire,booted=0;
  class FakeWorker{constructor(){created++;}terminate(){terminated++;}postMessage(data){if(hang)return;queueMicrotask(()=>{this.onmessage({data:{id:data.id,progress:'ledger-write-check'}});this.onmessage({data:{id:data.id,...(initializeError?{error:initializeError.message,name:initializeError.name,stage:initializeError.stage||'ledger-write-check'}:{result:{ok:true}})}});});}}
  const c=vm.createContext({console,Promise,Map,Error,JSON,Blob,URL,Worker:FakeWorker,WebAssembly,location:{reload:()=>reloads++},setTimeout:fn=>(expire=fn,1),clearTimeout(){},navigator:{locks:{request:async(n,o,callback)=>{const held=callback(blockedLock?null:{});if(held)await held;released++;}}},localStorage:{setItem:(k,v)=>{if(storageError)throw storageError;values.set(k,v);},getItem:k=>values.get(k),removeItem:k=>values.delete(k)},document:{getElementById:id=>id==='mplpb-runtime-bundle'?{textContent:JSON.stringify({worker:'test'})}:elements[id]},$:id=>elements[id],boot(){booted++;if(!success)throw Error('Failed startup must not boot');}});
  vm.runInContext(clientCode,c);vm.runInContext('startBrowserRuntime()',c);
  if(hang){for(let n=0;n<8;n++)await Promise.resolve();expire();}
  if(success){await vm.runInContext('runtimeReady',c);for(let n=0;n<8;n++)await Promise.resolve();assert.equal(booted,1);assert.equal(elements.connection.hidden,true);assert.equal(created,1);assert.equal(elements['browser-interface-storage'].hidden,false);assert.match(elements['browser-interface-storage'].textContent,/conversation links may not be saved/);assert.equal(vm.runInContext('MPLPBBrowserStorage.status().ledger_verified',c),true);return;}
  await assert.rejects(vm.runInContext('runtimeReady',c));for(let n=0;n<8;n++)await Promise.resolve();assert.equal(booted,0);
  assert.equal(elements.connection.hidden,false);assert.equal(elements['connection-retry'].hidden,false);assert.equal(elements.connection.dataset.runtimeState,'failed');elements['connection-retry'].onclick();assert.equal(reloads,1);assert.equal(values.size,0);
  return {text:elements['connection-error'].textContent,terminated,released,created};
 }
 for(const name of ['SecurityError','QuotaExceededError'])await run({storageError:Object.assign(Error('fixture interface storage'),{name}),success:true});
 const busy=await run({blockedLock:true});assert.match(busy.text,/already open/);assert.equal(busy.created,0);
 const failed=await run({initializeError:{message:'write quota',name:'QuotaExceededError'}});assert.match(failed.text,/quota error during ledger-write-check/);assert.match(failed.text,/does not establish that the device is full/);assert(failed.terminated>=1);assert.equal(failed.released,1);
 const runtimeQuota=await run({initializeError:{message:'runtime resource limit',name:'QuotaExceededError',stage:'runtime-load'}});assert.match(runtimeQuota.text,/during runtime-load/);assert.doesNotMatch(runtimeQuota.text,/storage is full/);
 const denied=await run({initializeError:{message:'denied',name:'SecurityError'}});assert.match(denied.text,/denied ledger storage/);
 const timeout=await run({hang:true});assert.match(timeout.text,/two minutes/);assert(timeout.terminated>=1);assert.equal(timeout.released,1);
}
(async()=>{await workerTests();await clientTests();await startupFailureTests();console.log('PASS browser transport: serialized engine calls, save-before-success, conflict retention, quota stop, embedded hash rejection and client RPC, isolated interface-storage warnings, fatal ledger storage failures, phase diagnostics, deadline and lock-release recovery. No browser layout/IndexedDB test.');})().catch(error=>{console.error(error);process.exitCode=1;});
