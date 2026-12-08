"""Browser transport only. All ownership/gating/session decisions use App unchanged."""
import html
import base64
import hashlib
import sys
from pathlib import Path
import json
import re
from urllib.parse import parse_qs, urlsplit, urlencode
from datetime import datetime, timezone
from html.parser import HTMLParser
from tools.exploration_store import source_url
from tools import topic_crawl as TC
from tools.chat_phrasing import conversational_request
from tools.ledger_ui import App
from tools import wiki_live_eval as W

def browser_code_pins():
    # WebAssembly has no git subprocess. Record actual bytes and explicit adapter,
    # with no fabricated checkout revision.
    return {'engine_sha256': W.engine_hash(), 'checker_sha256': W.digest(Path(W.__file__).read_bytes()),
            'renderer_sha256': W.renderer_pin()['sha256'], 'base_revision': None,
            'browser_adapter_sha256': W.digest(Path(__file__).read_bytes()),
            'transport': 'browser-pyfetch-v1',
            'notice': 'Browser transport; byte consistency only, not authenticated authorship or independent validation.'}

# Reviewed releases with unchanged capture/transport semantics. These hashes are
# compatibility declarations, never proof of authorship or source truth.
COMPATIBLE_CAPTURE_ADAPTERS = {
    # Collection backup routes do not change capture/transport semantics.
    '2d57907d7651e149c955d7682e9eca0144da28abcd3038b6fbca139891bc5bcd': '292e643b7dc1428fb25ed9fa46847205872c195e',
    'b101ec88849d8a09e8d554fc97c9b60bd48482062343033227c0304acdf9a8c5': '11b9007074e9cf8a19f7f1a7b9c2554ec4249687',
    '4e37d980e56f1a0681860b7cf2fd5be671e3864d261e8f5d30cbcf1b94be8918': "00b2dcf7acada5526520c517a2ba346d3adbf210",
    "210311922a9bf8e48a891f6cbb5229ff2e233c02bcc53a5ab44263138f5f6d33": "1cfb8ad34cd268683601de9e8798d5b020296e34",
    "ea19f6bc918253da7b78269157a967a6c313cc858ec7a8e3df84c9b1d256a502": "d2375e289674fc02b04e5a2c63a840a5df1bbe5c",
    "ecdaf5843f69d0c192a9d35a6e4415a82c5e785240bff99f9ec86e867e9b6c90": "a77f19974b34e87394e5d10134475f9c877bb64f",
}

_original_code_errors = W.code_errors

def browser_code_errors(pins):
    errors = _original_code_errors(pins)
    adapter = pins.get('browser_adapter_sha256')
    compatible = pins.get('transport') == 'browser-pyfetch-v1' and adapter in COMPATIBLE_CAPTURE_ADAPTERS
    if 'browser_adapter_sha256' in pins and adapter != W.digest(Path(__file__).read_bytes()) and not compatible:
        errors.append('browser adapter bytes differ from capture pin')
    return errors

if sys.platform == 'emscripten':
    W.code_pins = browser_code_pins
    W.code_errors = browser_code_errors

app = App()

def plain_source(body):
    class Text(HTMLParser):
        def __init__(self): super().__init__(); self.parts=[]; self.skip=0
        def handle_starttag(self, tag, attrs):
            if tag in {'script','style','head','noscript'}: self.skip += 1
        def handle_endtag(self, tag):
            if tag in {'script','style','head','noscript'}: self.skip=max(0,self.skip-1)
        def handle_data(self, value):
            if not self.skip and value.strip(): self.parts.append(value.strip())
    parser = Text(); parser.feed(body); return '\n'.join(parser.parts)

async def web_plan(query, data):
    endpoint = data.get('crawl_backend','').strip()
    if not endpoint: raise ValueError('General web crawl needs a configured hosted crawler URL. Open crawler settings. No collection was built.')
    source_url(endpoint)
    token = data.get('crawl_token','')
    if not token: raise ValueError('Enter the crawler access token in crawler settings; it is not saved to chat.')
    from pyodide.http import pyfetch
    response = await pyfetch(endpoint, method='POST', credentials='omit', redirect='error',
                             headers={'Content-Type':'application/json','Authorization':'Bearer '+token},
                             body=json.dumps({'query':query}))
    raw = await response.bytes()
    if len(raw)>4_000_000: raise ValueError('Crawler result exceeds 4 MB')
    plan = json.loads(raw)
    if response.status != 200 or plan.get('error'): raise ValueError(plan.get('error','Crawler HTTP '+str(response.status)))
    if plan.get('schema')!=1 or plan.get('query')!=query or len(plan.get('sources',[]))>5:
        raise ValueError('Crawler returned an invalid plan')
    sources=[]
    for item in plan['sources']:
        source_url(item['url'])
        payload=base64.b64decode(item['raw_base64'], validate=True)
        if len(payload)>512*1024 or hashlib.sha256(payload).hexdigest()!=item['source_sha256']:
            raise ValueError('Crawler source bytes differ from returned pin')
        if item['mime'] not in {'text/html','text/plain'}: raise ValueError('Unsupported crawl payload')
        text=payload.decode('utf-8', errors='replace')
        if item['mime']=='text/html': text=plain_source(text)
        if not text.strip(): continue
        sources.append({**item,'raw':payload,'text':text[:100000]})
    return {**plan,'sources':sources}

def build_web(query, plan):
    if not plan['sources']:
        return None, {'kind':'crawl_failed','message':'No source pages were fetched. No MPLPB was built.',
                      'crawl':{k:v for k,v in plan.items() if k!='sources'},'sources':[],'context':None,'reasoning':['Search snippets are not evidence.']}
    collection=app.collections.create(query[:80]); key=collection['corpus']; imported=[]
    failures=list(plan.get('failures',[]))
    for item in plan['sources']:
        try:
            saved=app.collections.add(key,item['title'][:200],item['url'],item['text'],raw=item['raw'],transport='configured-web-crawler-v1; source fetch reported by server')
            imported.append({**saved,'server_observed_at':item.get('observed_at'), 'server_source_sha256':item['source_sha256'],'source_url':item['url']})
        except Exception as exc: failures.append({'url':item['url'],'reason':str(exc)})
    crawl={k:v for k,v in plan.items() if k!='sources'}
    crawl['failures']=failures
    crawl['imported']=[{k:s[k] for k in ('title','capture','server_observed_at','server_source_sha256','source_url')} for s in imported]
    from tools import chat_logic as C
    app.collections.record_crawl(key,crawl)
    if not imported:
        return key, {'kind':'crawl_failed','message':'Source imports failed. The empty collection and failure record were retained.', 'crawl':crawl,'context':None,'sources':[],'reasoning':['No source answer or evaluation score claimed.']}
    context=C.context_for(app.root(key),imported[0]['title'],'internal')
    return key, {'kind':'built','message':'Built MPLPB “'+collection['name']+'” from '+str(len(imported))+' web pages. '+
                 ('Some fetches failed. ' if failures else '')+'Starting topic: '+context['title']+'. Ask “what is it?” or “summarize it”.',
                 'crawl':crawl,'context':context,'sources':[context],'reasoning':['Search rank and crawl edges are navigation, not proof of relationships.',
                 'Raw bytes checked against server-returned SHA-256 and sealed locally. Site download is a server report, not independently verified authorship.']}

async def remote(url):
    from pyodide.http import pyfetch
    response = await pyfetch(url, method='GET', credentials='omit')
    if response.status != 200:
        raise ValueError('Wikipedia HTTP ' + str(response.status) + '; no import or score claimed')
    raw = await response.bytes()
    if len(raw) > 2_000_000:
        raise ValueError('Wikipedia response exceeds 2 MB')
    return raw, {'url': url, 'retrieved_at': datetime.now(timezone.utc).isoformat(),
                 'http_status': response.status, 'content_type': response.headers.get('content-type', response.headers.get('Content-Type', ''))}

async def dispatch(url, data=None):
    parsed = urlsplit(url)
    if parsed.scheme or parsed.netloc:
        raise ValueError('Only local API routes accepted')
    q = parse_qs(parsed.query)
    route = parsed.path
    if data is None:
        if route == '/api/state': return app.state()
        if route == '/api/team-building': return app.team_building_role(q.get('role', [None])[0])
        if route == '/api/history': return app.history(q.get('corpus', [None])[0])
        if route == '/api/experiment': return app.experiment()
        if route == '/api/inventory': return app.inventory(q['corpus'][0], q.get('profile', ['internal'])[0])
        if route == '/api/page': return app.page(q['corpus'][0], q['path'][0], q.get('profile', ['internal'])[0])
    else:
        if not isinstance(data, dict): raise ValueError('JSON object required')
        if route == '/api/source/fetch':
            target = source_url(data.get('url', ''))
            from pyodide.http import pyfetch
            response = await pyfetch(target, method='GET', credentials='omit', mode='cors', redirect='error')
            if response.status != 200: raise ValueError('Source HTTP ' + str(response.status))
            raw = await response.bytes()
            if len(raw) > 2_000_000: raise ValueError('Source exceeds 2 MB')
            mime = response.headers.get('content-type', response.headers.get('Content-Type', '')).split(';')[0].strip().lower()
            if mime not in {'text/html', 'text/plain'}: raise ValueError('Import supports HTML or plain text')
            body = raw.decode('utf-8', errors='replace')
            if mime == 'text/html':
                body = plain_source(body)
            return app.collections.add(data.get('corpus'), data.get('title'), target, body, raw=raw, transport='browser-cors-fetch-v1')
        operations = {'/api/retrieve': app.retrieve, '/api/query': app.query, '/api/chat/resume': app.resume_chat,
                      '/api/collections/reset-many': app.reset_collections,
                      '/api/collections/export': app.export_collection, '/api/collections/restore': app.restore_collection,
                      '/api/collections/create': app.create_collection, '/api/collections/reset': app.reset_collection, '/api/source/import': app.import_source,
                      '/api/sorter/preview': app.sort_sources,
                      '/api/chat/reset': app.reset_chat, '/api/chat/export': app.export_chat}
        if route in operations: return operations[route](data)
        if route == '/api/chat':
            # Local-only calls bypass every browser acquisition path; App also
            # checks resolved search/import commands before any remote access.
            if data.get('local_only') is True:
                return app.chat(data)
            message = data.get('message', '')
            if not isinstance(message, str): raise ValueError('Message must be text')
            from tools import free_chat as FC
            if FC.active(data): return app.chat(data)
            message, _ = conversational_request(message)
            wiki = data.get('wiki', 'simple')
            if wiki=='web' and message.casefold().startswith('search '):
                query=message[7:].strip()
                if not 1<=len(query)<=160: raise ValueError('Search needs 1–160 characters')
                plan=await web_plan(query,data)
                original=app.build_search
                try:
                    app.build_search=lambda q,w: build_web(q,plan)
                    return app.chat(data)
                finally: app.build_search=original
            if wiki not in W.APIS:
                if message.casefold().startswith(('import ','find ')): raise ValueError('Choose a Wikipedia source for manual title imports/search suggestions')
                wiki='simple'
            if message.casefold().startswith(('search ', 'find ')):
                automatic=message.casefold().startswith('search ')
                query = message[7 if automatic else 5:].strip()
                if not 1 <= len(query) <= 160: raise ValueError('Search needs 1–160 characters')
                url = W.APIS[wiki] + '?' + urlencode(dict(action='query', format='json', list='search',
                    srsearch=query, srlimit=6, origin='*'))
                raw, metadata = await remote(url)
                payload = json.loads(raw)
                if payload.get('error'): raise ValueError('Wiki search failed')
                found = {'query': query, 'wiki': wiki, 'searched_at': metadata['retrieved_at'],
                         'notice': 'Remote suggestions only. Import explicitly to retain evidence.',
                         'results': [{'title': p['title'], 'pageid': p['pageid'],
                                      'snippet': html.unescape(re.sub('<[^>]*>', '', p.get('snippet', ''))),
                                      'timestamp': p.get('timestamp')} for p in payload['query']['search']]}
                if automatic:
                    async def fetch(title): return await remote(W.request_url(W.APIS[wiki],[title])+'&origin=*')
                    plan=await TC.collect(found,fetch)
                    original=app.prepare_search
                    try:
                        app.prepare_search=lambda *_:plan
                        return app.chat(data)
                    finally: app.prepare_search=original
                store = app.topic_store(data.get('corpus'))
                original = store.search
                try:
                    # Collection TopicStore instances are ephemeral; replace the selector narrowly.
                    select = app.topic_store
                    store.search = lambda *_: found
                    app.topic_store = lambda *_: store
                    return app.chat(data)
                finally:
                    store.search = original
                    app.topic_store = select
            if message.casefold().startswith('import '):
                title = message[7:].strip()
                if not 1 <= len(title) <= 200 or any(c in title for c in '|\n\r'):
                    raise ValueError('Import one exact title of 1–200 characters')
                raw, metadata = await remote(W.request_url(W.APIS[wiki], [title]) + '&origin=*')
                W.pages(raw)
                original = W.request
                def supplied(api, titles):
                    if api != W.APIS[wiki] or titles != [title]: raise ValueError('Import request differs')
                    return raw, metadata
                try:
                    W.request = supplied
                    return app.chat(data)
                finally: W.request = original
            result=app.chat(data)
            if result['response'].get('factual_followup'):
                return result
            planned_query=result['response'].get('language_plan',{}).get('acquisition',{}).get('query')
            request=(None,planned_query) if planned_query else None
            # One bounded fallback per user turn. Ordinary social text is never searched.
            exhausted=result['response'].get('source_exhausted',False)
            needs_source = not result['response'].get('sources')
            if result['response'].get('authority') != 'lexical_reference' and data.get('auto_wiki') is True and request and (exhausted or needs_source) and data.get('wiki','simple') in W.APIS:
                query=(result['response'].get('response_structure',{}).get('subject') if exhausted else request[1]).strip()
                if not 1 <= len(query) <= 160:return result
                sid=result['session']
                attempt_key=data.get('wiki','simple')+'|'+query.casefold()
                if attempt_key in app.sessions[sid]['mind'].get('wiki_expansions',[]):
                    result['automatic_lookup']={'status':'already_checked','query':query,'wiki':data.get('wiki','simple')}
                    return result
                failed_at=app.sessions[sid]['mind'].get('wiki_lookup_failures',{}).get(attempt_key)
                if failed_at and datetime.now(timezone.utc).timestamp()-failed_at < 60:
                    result['automatic_lookup']={'status':'deferred','query':query,'wiki':data.get('wiki','simple'),'reason':'Recent lookup failed; automatic retry is paused for one minute.'}
                    return result
                try:
                    built=await dispatch('/api/chat',{**data,'session':sid,'message':'search '+query,'auto_wiki':False})
                    key=built.get('corpus')
                    if built['response']['kind']!='built':return result
                    prior=app.sessions[sid]
                    env=prior.get('environment',{})
                    if env.get('mode')=='focus' and key not in env.get('corpora',[]):
                        env['corpora'].append(key)
                    prior['mind'].setdefault('wiki_expansions',[]).append(attempt_key)
                    # Retry using the original session, mode, notes, and newly captured pages.
                    retry_message=('Tell me more about '+query) if exhausted else data.get('message', message)
                    retried=app.chat({**data,'session':sid,'message':retry_message,'auto_wiki':False})
                    retried['automatic_lookup']={'status':'captured','query':query,'wiki':data.get('wiki','simple'),'corpus':key}
                    return retried
                except Exception as exc:
                    # Back off repeated automatic failures; explicit search remains available.
                    failures=app.sessions[sid]['mind'].setdefault('wiki_lookup_failures',{})
                    failures[attempt_key]=datetime.now(timezone.utc).timestamp()
                    if len(failures)>32:del failures[next(iter(failures))]
                    result['automatic_lookup']={'status':'failed','query':query,'wiki':data.get('wiki','simple'),'reason':str(exc)}
            return result
    raise ValueError('Unknown API route')

async def call_json(url, payload):
    try:
        result = await dispatch(url, json.loads(payload) if payload else None)
    except Exception as exc:
        result = {'_browser_transport_error': str(exc)}
    return json.dumps(result, ensure_ascii=False)
