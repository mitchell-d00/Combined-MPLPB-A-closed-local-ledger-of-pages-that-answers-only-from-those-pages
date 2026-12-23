// Embedded worker transport; the native engine and durable-save gates are unchanged.
const runtimeBundle=JSON.parse(document.getElementById('mplpb-runtime-bundle').textContent);
let runtimeWorker,runtimeCounter=0,runtimeReady,runtimeLocked=false,runtimeFailure,runtimeUnlock;
const runtimePending=new Map();
function runtimeRequest(operation,extra={}){return new Promise((resolve,reject)=>{if(runtimeFailure){reject(runtimeFailure);return;}const id=++runtimeCounter;runtimePending.set(id,{resolve,reject});try{runtimeWorker.postMessage({id,operation,...extra});}catch(error){runtimePending.delete(id);reject(error);}});}
async function browserApi(url,options){await runtimeReady;return runtimeRequest('call',{url,payload:options?.body||''});}
function browserStartupError(error){
 const name=String(error?.name||''),message=String(error?.message||error);
 if(name==='QuotaExceededError'||name==='NS_ERROR_DOM_QUOTA_REACHED')return Error('Browser storage is full. Startup stopped to protect saved work. Free space without clearing this site’s saved data, then retry.');
 if(name==='SecurityError'||name==='NotAllowedError')return Error('This browser denied storage for this site. Open a regular tab with site storage allowed, then retry. Saved ledger data has not been cleared.');
 return Error(message);
}
function stopBrowserStartup(error){
 runtimeFailure=error;
 // Terminate the writer before releasing its exclusive lock.
 if(runtimeWorker)runtimeWorker.terminate();
 for(const item of runtimePending.values())item.reject(error);
 runtimePending.clear();
 if(runtimeUnlock){runtimeUnlock();runtimeUnlock=null;}runtimeLocked=false;
}
function showBrowserStartupFailure(error){
 const panel=$('connection'),message=$('connection-error');panel.hidden=false;
 if(panel.dataset)panel.dataset.runtimeState='failed';
 message.textContent=error.message;
 if(message.setAttribute)message.setAttribute('role','alert');
 const retry=document.getElementById('connection-retry');
 if(retry){retry.hidden=false;retry.onclick=()=>location.reload();}
 const note=document.getElementById('connection-recovery');
 if(note)note.hidden=false;
}
async function initializeBrowserRuntime(){
 $('connection').hidden=false;$('connection-error').textContent='Checking browser storage…';
 // A unique disposable key avoids collisions between simultaneous startup probes.
 const probe='mplpb-storage-probe-'+Date.now()+'-'+Math.random();let written=false;
 try{
  localStorage.setItem(probe,'1');written=true;
  if(localStorage.getItem(probe)!=='1')throw Error('Browser storage did not retain its startup check. Allow storage for this site, then retry.');
 }catch(error){throw browserStartupError(error);}
 finally{if(written){try{localStorage.removeItem(probe);}catch{}}}
 if(!globalThis.Worker||!globalThis.WebAssembly)throw Error('This browser needs WebAssembly and Web Workers. Use a current browser.');
 if(!navigator.locks)throw Error('This browser lacks Web Locks; a single safe writer cannot be established. Use a current browser.');
 $('connection-error').textContent='Opening this saved ledger exclusively…';
 await new Promise((resolve,reject)=>{navigator.locks.request('mplpb-browser-save-v1',{ifAvailable:true},lock=>{
  if(!lock){reject(Error('MPLPB is already open in another tab. OneOwner shares this saved ledger. Close the other app tab, then retry here. No saved data has been cleared.'));return;}
  runtimeLocked=true;resolve();return new Promise(unlock=>{runtimeUnlock=unlock;});
 }).catch(reject);});
 const workerURL=URL.createObjectURL(new Blob([runtimeBundle.worker],{type:'text/javascript'}));
 try{runtimeWorker=new Worker(workerURL,{type:'module'});}finally{URL.revokeObjectURL(workerURL);}
 runtimeWorker.onmessage=e=>{const item=runtimePending.get(e.data.id);if(!item)return;runtimePending.delete(e.data.id);if(e.data.error)item.reject(Object.assign(Error(e.data.error),{name:e.data.name||'Error'}));else item.resolve(e.data.result);};
 runtimeWorker.onerror=e=>{const error=Error(e.message||'Browser runtime failed');stopBrowserStartup(error);showBrowserStartupFailure(error);};
 $('connection-error').textContent='Starting Python and restoring the saved ledger. First load can take a little longer…';
 let timer;
 try{
  await Promise.race([runtimeRequest('initialize',{bundle:runtimeBundle}),new Promise((_,reject)=>{timer=setTimeout(()=>reject(Error('Ledger startup did not finish within two minutes. Close other MPLPB or OneOwner tabs and retry. Your saved ledger has not been cleared.')),120000);})]);
 }catch(error){throw browserStartupError(error);}
 finally{clearTimeout(timer);}
 $('connection').hidden=true;
}
function startBrowserRuntime(){runtimeReady=initializeBrowserRuntime();runtimeReady.then(()=>boot()).catch(error=>{stopBrowserStartup(error);showBrowserStartupFailure(error);});}
