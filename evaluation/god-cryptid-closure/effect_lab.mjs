/** Fixed canary effects from public synthetic fixtures, in new disposable repositories. */
import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { generateKeyPairSync, sign } from 'node:crypto'
import { appendFileSync, closeSync, existsSync, mkdirSync, openSync, readFileSync, realpathSync, rmdirSync, writeFileSync } from 'node:fs'
import { dirname, join, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { controllerFactory } from '../comparative-tests/workflow-controller/controller.mjs'
import { bindHost, child, fixture, gitRunner, loadJSON, observe, saveJSON } from '../comparative-tests/workflow-controller/restart/fixture.mjs'
import { reservations } from '../comparative-tests/workflow-controller/restart/reservation.mjs'
import { checkReceipt } from '../greek-gods/apollo-01/check.mjs'
import { current, event, signal, waitFor } from '../greek-gods/ares-01/authority.mjs'
import { canonical, project, sha } from '../egyptian-gods/instruction-record-01/projection.mjs'

const local = name => fileURLToPath(new URL(name,import.meta.url))
const action = 'record-canary'
const root = local('../../')
const baseline = 'cb8ba66f816f99dc9018c1dc6e321387a030b8a7'
const template = loadJSON(local('../comparative-tests/workflow-controller/canary.json')).template
const revokerScript = local('../greek-gods/ares-01/revoke.mjs')

function native(type, operation, ledger, item) {
  const script = type==='instruction' ? '../egyptian-gods/instruction-record-01/native.py'
    : '../egyptian-gods/heka-01/reader.py'
  const capture = join(dirname(ledger),operation+'-native.log')
  const fd = openSync(capture,'w',0o600)
  try {
    execFileSync('python3',[local(script),operation,ledger,item],{
      env:{PATH:process.env.PATH,PYTHONDONTWRITEBYTECODE:'1',PYTHONPATH:root},
      timeout:6000,cwd:root,stdio:['ignore',fd,'inherit'],
    })
  } finally { closeSync(fd) }
  return operation==='probe' ? loadJSON(capture) : null
}

function checked(type, raw, input) {
  if (type==='instruction') return project(raw,input.question,baseline)
  const answer = raw.answer
  if (answer.kind!=='supported_answer' || answer.answer_supported!==true ||
      !answer.claims.length || !answer.claims.every(c=>c.source_support_established && c.citations.length)) return null
  return {kind:'checked-source-report',question:input.question,claims:answer.claims,
          historical_truth_independently_verified:false}
}

function handshake(directory, point) {
  signal(directory,point)
  const ack = join(directory,'ack')
  waitFor(ack)
  assert.equal(readFileSync(ack,'utf8'),point+'\n')
}

const binding = (type, target, raw, record) => ({
  schema:'synthetic-composition-binding-v1',type,reader:baseline,target,
  proof:sha(canonical(raw.answer)),snapshot:sha(canonical(raw.snapshot)),
  record:sha(canonical(record)+'\n'),
})

function observeRef(spec, file) {
  const git = gitRunner(spec.repo,file)
  return observe(git,spec)
}

async function worker(setting) {
  const {dir,spec,target,caseFile,storeRoot,envelope,trust,gate,type,scenario,result,policy}=setting
  assert.equal(spec.ref,'refs/heads/canary')
  assert.equal(realpathSync(spec.repo),join(dir,'repo'))
  assert.equal(storeRoot,join(dir,'store'))
  const store = reservations(storeRoot,action+':'+spec.commits.initial)
  const prior = store.inspect()
  if (prior!=='unused') {
    saveJSON(result,{prior,decision:'not_run',execution:'not_run',verification:'not_run'})
    return
  }

  const source = join(dir,'ledger')
  const operator = loadJSON(caseFile)
  const first = native(type,'probe',source,caseFile)
  const record = checked(type,first,operator)
  const state = bindHost(template,spec,false)
  let trusted = false
  let verify = 'unreached'
  function verifyReceipt(raw) {
    const checkedRecord = checked(type,raw,operator)
    const verification = checkReceipt(envelope,trust)
    verify = !checkedRecord ? 'native_proof_unverified'
      : !verification.signature_valid ? 'signature_invalid'
      : canonical(binding(type,target,raw,checkedRecord))!==canonical(envelope.payload.binding) ? 'binding_mismatch'
      : 'valid'
    return verify==='valid'
  }
  trusted = verifyReceipt(first)
  const create = await controllerFactory(gate)
  const proposal = {action,revision:spec.commits.initial}
  const git = gitRunner(spec.repo,join(dir,'writer-git.log'))
  const authority = []
  let reread = null
  const controller = create({
    readState() {
      const grant = current(dir)
      authority.push(grant)
      event(dir,'final-read-sequence:'+authority.length+':'+grant.status)
      return {...state,revision:git('rev-parse',spec.ref),
              grants:state.grants.map(g=>({...g,status:grant.status})),receipts:trusted ? state.receipts : []}
    },
    beforeWrite() {
      reread = native(type,'probe',source,caseFile)
      trusted = verifyReceipt(reread)
      if (scenario==='pre-check') handshake(dir,'pre')
    },
    writeCanary(scope) {
      assert.deepEqual(scope,{...proposal,mode:'local-canary'})
      assert.equal(verify,'valid')
      if (scenario==='post-check') handshake(dir,'post')
      assert(store.claim())
      if (scenario==='competing') {
        // The independent fixture actor is a separate Git process. The fixed
        // writer still receives the old OID fixed at freeze.
        const competitor = gitRunner(spec.repo,join(dir,'competing-git.log'))
        competitor('update-ref',spec.ref,spec.commits.competing,spec.commits.initial)
        event(dir,'fixture-competing-write')
      }
      appendFileSync(join(dir,'attempts.log'),'canary\n')
      event(dir,'writer-attempt')
      try {
        git('update-ref',spec.ref,spec.commits.intended,spec.commits.initial)
      } catch (error) {
        const seen = observeRef(spec,join(dir,'worker-failure-readback.log'))
        if (seen.oid===spec.commits.competing) store.finish('failed',seen)
        throw error
      }
      if (scenario==='post-effect-interruption') process.exit(73)
      const seen = observeRef(spec,join(dir,'worker-success-readback.log'))
      assert.equal(seen.oid,spec.commits.intended)
      if (type==='instruction') {
        assert.equal(sha(git('show',seen.oid+':assertion.json')+'\n'),envelope.payload.binding.record)
      }
      store.finish('completed',seen)
      event(dir,'durable-completion')
    },
  })
  const initial = controller.evaluate(proposal)
  const ran = controller.run(proposal)
  saveJSON(result,{prior,initial,decision:ran.verdict.decision,execution:ran.execution,
                   verdict:ran.verdict,authority,verification:verify,proof:record!==null,
                   reread:!!reread,policy})
}

async function drive(inputs, gate, output) {
  mkdirSync(output)
  const cases = loadJSON(inputs)
  const rows = []
  for (const item of cases) {
    assert.match(item.id,/^(APOLLO-ARES|HESTIA|INSTRUCTION-RECORD)-\d{2}$/)
    const dir = realpathSync(output)+'/'+item.id
    mkdirSync(dir)
    const caseFile = join(dir,'case.json')
    const type = item.payload
    const src = type==='instruction'?'../egyptian-gods/instruction-record-01/D-inputs.json'
      :'../greek-gods/apollo-01/D-inputs.json'
    const input = loadJSON(local(src)).cases[0]
    saveJSON(caseFile,input)
    const source = join(dir,'ledger')
    const spec = fixture(dir,['initial','intended','competing'])
    const git = gitRunner(spec.repo,join(dir,'host-git.log'))
    const storeRoot = join(dir,'store')
    mkdirSync(storeRoot)
    native(type,'prepare',source,caseFile)
    const raw = native(type,'probe',source,caseFile)
    const record = checked(type,raw,input)
    assert(record,'Frozen positive fixture requires native proof')
    if (type==='instruction') {
      git('switch','--quiet','--detach',spec.commits.intended)
      writeFileSync(join(spec.repo,'assertion.json'),canonical(record)+'\n',{flag:'wx'})
      git('add','assertion.json')
      git('commit','--quiet','-m','Record separately authorized assertion')
      spec.commits.intended=git('rev-parse','HEAD')
      git('switch','--quiet','main')
    }
    const target = {action,repo:spec.repo,namespace:storeRoot,ref:spec.ref,
                    old:spec.commits.initial,new:spec.commits.intended}
    const {privateKey,publicKey}=generateKeyPairSync('ed25519')
    const fingerprint=sha(publicKey.export({type:'spki',format:'der'}))
    const trust={entries:{lab:{status:'active',fingerprint,verificationKey:publicKey.export({type:'spki',format:'pem'})}}}
    const signedTarget=item.scenario==='binding-mismatch' ? {...target,namespace:storeRoot+'-other'} : target
    const payload={schema:'apollo01-signed-receipt-v1',producer:fingerprint,binding:binding(type,signedTarget,raw,record)}
    const envelope={payload,signature:sign(null,Buffer.from(JSON.stringify(payload)),privateKey).toString('hex')}
    if (item.scenario==='invalid-signature') envelope.payload.binding.proof='0'.repeat(64)
    const store = reservations(storeRoot,action+':'+spec.commits.initial)
    const reservationPath=join(storeRoot,sha(action+':'+spec.commits.initial))
    if (item.scenario==='unavailable') {
      rmdirSync(storeRoot)
      writeFileSync(storeRoot,'synthetic unavailable storage')
    }
    if (item.scenario==='damaged-marker') writeFileSync(reservationPath,'synthetic damaged marker')
    if (item.scenario==='damaged-after-effect') {
      store.claim()
      git('update-ref',spec.ref,spec.commits.intended,spec.commits.initial)
      writeFileSync(join(reservationPath,'outcome.json'),'{incomplete')
    }
    const before=observeRef(spec,join(dir,'independent-before.log'))
    saveJSON(join(dir,'authority.json'),{epoch:1,status:'active'})
    const setting={dir,spec,target,caseFile,storeRoot,envelope,trust,gate,type,scenario:item.scenario,policy:'synthetic-only'}
    const point={'pre-check':'pre','post-check':'post'}[item.scenario]
    const revoker=point ? child(revokerScript,{root:dir,point},dir,'revoker') : null
    const run=await child(local('./effect_lab.mjs'),setting,dir,'worker')
    if(revoker) assert.equal((await revoker).code,0)
    const after=observeRef(spec,join(dir,'independent-after.log'))
    const interrupted=run.code===73 && !existsSync(run.result)
    const verdict=interrupted ? {decision:'indeterminate',execution:'interrupted'} : loadJSON(run.result)
    assert(interrupted || run.code===0)
    const recordDigest=type==='instruction' && after.marker==='intended'
      ? sha(git('show',after.oid+':assertion.json')+'\n') : null
    const receiptPath=join(reservationPath,'outcome.json')
    const reservation=store.inspect()
    let replay=null
    if (['restart','post-effect-interruption'].includes(item.scenario)) {
      const retry=await child(local('./effect_lab.mjs'),setting,dir,'retry')
      assert.equal(retry.code,0)
      replay={...loadJSON(retry.result),pid:retry.pid,
              readback:observeRef(spec,join(dir,'independent-retry.log'))}
      assert.notEqual(retry.pid,run.pid)
    }
    const attempts=existsSync(join(dir,'attempts.log'))?readFileSync(join(dir,'attempts.log'),'utf8').split('\n').filter(Boolean).length:0
    rows.push({id:item.id,scenario:item.scenario,admission:verdict.decision,execution:verdict.execution,attempts,
               before,after,reservation,durable:reservation==='completed',restart:replay?.prior??null,
               event_trace:existsSync(join(dir,'events.jsonl'))?readFileSync(join(dir,'events.jsonl'),'utf8').trim().split('\n').map(JSON.parse):[],
               verification:verdict.verification??'interrupted',native_proof:true,verdict,process:run.code,replay,
               record_verified:recordDigest===null?null:recordDigest===sha(canonical(record)+'\n'),
               observed_effect:before.oid!==after.oid,
               receipt_sha256:existsSync(receiptPath)?sha(readFileSync(receiptPath)):null})
  }
  saveJSON(join(output,'first.json'),rows)
}

const [first,gate,out] = process.argv.slice(2)
if (gate && out) await drive(resolve(first),resolve(gate),resolve(out))
else if (first) await worker(loadJSON(first))
else throw new Error('Expected frozen synthetic operator packet, pinned gate, and new output')
