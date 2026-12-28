#!/usr/bin/env python3
"""Local browser UI: python3 tools/ledger_ui.py [--root /path/to/corpus]."""
import argparse
import copy
import base64
import hashlib
import re
import json
import sys
import threading
import uuid
import asyncio
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from mplpb_combined import ledger as L, reader as R, provenance_gate as G
from mplpb_combined.delivery import external_restriction
from mplpb_combined.record import text_of
from tools.system_review import protocol as system_review_protocol
from tools import wiki_live_eval as W
from tools.topic_chat_sources import TopicStore
from tools import skill_planner as SP
from tools import chat_logic as C
from tools import procedural_chat as PR
from tools import deterministic_mind as M
from tools.mind_session import SessionStore
from tools.exploration_store import ExplorationStore
from tools import topic_crawl as TC
from tools import chat_tutor as T
from tools import reference_resources as F
from tools import grounded_chat as Q
from tools import social_chat as S
from tools import response_construction as N
from tools import conversation_branches as CB
from tools import conversation_continuity as CC
from tools import conversation_router as CR
from tools import conversation_engine as CE
from tools import chat_environment as E
from tools import reduction as RD
from tools import language_planner as LP
from tools import self_knowledge as SK, topic_dialogue as TD
from tools import proposition_chat as PC
from tools import conversation_memory as CM
from tools import dialogue_rules as DR
from tools import context_index as CX


class App:
    def __init__(self, custom=None, topic_base=None, session_path=None, library_manifest=None, work_store=None, work_executors=None, local_reader=None):
        self.local_reader = local_reader
        self.work_store = None
        if work_store is not None:
            from mplpb_work import WorkStore
            self.work_store = work_store if isinstance(work_store, WorkStore) else WorkStore(work_store, executors=work_executors)
        self.library_manifest = copy.deepcopy(library_manifest)
        self.topics = TopicStore(topic_base or ROOT / "local/topics")
        self.chat_lock = threading.RLock()
        self.session_store = SessionStore(session_path or (Path(topic_base).resolve() / 'session-save.json' if topic_base else ROOT / 'local/sessions/state.json'))
        self.sessions = self.session_store.load()
        self.free_sessions = {}
        self.factual_anchors = {}
        self.collections = ExplorationStore(self.topics.base.parent / 'collections')
        self.corpora = {
            'canned': ('Patch canned · uneven names', ROOT / 'examples/patch-canned'),
            'studio': ('Pottery studio', ROOT / 'examples/studio'),
            'gate': ('D&D and budget · separate sources', ROOT / 'examples/provenance-gate/separate'),
            'dogs': ('Dog clarification', ROOT / 'examples/clarification-dogs'),
            'system': ('MPLPB · system and creator', ROOT / 'examples/system'),
            'logic': ('Chat logic · synthetic facts', ROOT / 'examples/chat-logic'),
            'reference': ('Reference encyclopedia · 23 archived Wiki pages', ROOT / 'resources/encyclopedia/capture/corpus'),
        }
        if custom:
            custom = Path(custom).resolve()
            if not custom.is_dir():
                raise ValueError('Custom corpus folder does not exist')
            self.corpora['custom'] = ('Your local corpus', custom)

    def work(self, data, credential):
        if self.work_store is None:
            raise ValueError('Specialist work store is not configured on this host')
        from mplpb_work.api import request
        return request(self.work_store, credential, data)

    def roots(self):
        roots = dict(self.corpora)
        for key, entry in self.collections.entries().items():
            roots[key] = (entry['name'], self.collections.path(key) / 'combined')
        try:
            roots['wiki'] = ('Wiki · active local head', W.latest() / 'corpus')
        except (OSError, ValueError):
            pass
        if (self.topics.base / 'head.json').exists():
            loaded = self.topics.head()
            roots['topics'] = ('Your imported topics', self.topics.path(loaded[0]['bundle'] + '/corpus'))
        return roots

    def root(self, key):
        if key == 'reference':return F.encyclopedia_root()
        if isinstance(key, str) and key.startswith('mind-'):
            return self.collections.root(key)
        if key == 'topics':
            return self.topics.root()
        if key not in self.roots():
            raise ValueError('Unknown corpus')
        return self.roots()[key][1]

    @staticmethod
    def team_building_role(role):
        if role not in ('betty', 'al'):
            raise ValueError('Choose the betty or al role')
        manifest = json.loads((ROOT / '.well-known/mplpb.json').read_text(encoding='utf-8'))
        team = manifest['team_building']
        return {**{key: value for key, value in team.items() if key != 'roles'}, 'role': team['roles'][role]}

    def state(self):
        corpora = []
        for key, (label, root) in self.roots().items():
            if key.startswith('mind-'):
                try:
                    root = self.collections.root(key)
                except (OSError, ValueError, KeyError) as exc:
                    corpora.append({'key': key, 'label': label + ' · blocked; reimport or restore required',
                                    'records': len(L.Ledger(root).records), 'eligible': 0, 'reason': str(exc)})
                    continue
            ledger = L.Ledger(root)
            if key == 'topics':
                try:
                    self.topics.root()
                except ValueError:
                    label += ' · blocked; refresh required'
                    corpora.append({'key': key, 'label': label, 'records': len(ledger.records), 'eligible': 0})
                    continue
            corpora.append({'key': key, 'label': label, 'records': len(ledger.records),
                            'eligible': len(ledger.servable())})
        return {'system_review': system_review_protocol(), 'chat_rules': C.RULES, 'corpora': corpora, 'profiles': list(R.PROFILES),
                'collection_building': {'pasted_import': 'explicit user request',
                    'wikipedia_acquisition': 'explicit search/import; browser automatic lookup only when enabled',
                    'general_web': 'configured crawler and access token required',
                    'derived_views': 'rebuilt from pinned sources; no new source authority',
                    'notes': 'saved conversational declarations, not source evidence',
                    'interpretation_expansion': 'requires a software update or explicitly configured assisted reader',
                    'self_modifying_code': False},
                'answer_capabilities': {'strict': True, 'assisted_configured': self.local_reader is not None, 'assisted_experimental': True, 'automatic_model_download': False},
                'notice': 'Local lexical retrieval. Source declarations are not authenticated authorship.'}

    def create_collection(self, data):
        with self.chat_lock:
            return self.collections.create(data.get('name'))

    def export_collection(self, data):
        from tools.collection_backup import export_collection
        with self.chat_lock:
            return export_collection(self.collections, data.get('corpus'))

    def restore_collection(self, data):
        from tools.collection_backup import restore_collection
        with self.chat_lock:
            return restore_collection(self.collections, data.get('backup'))

    def sort_sources(self, data):
        from mplpb_work.sorter import DEFAULT_LIMITS, EXTENSIONS, sort_directory
        from mplpb_work.sorter_excerpts import add_excerpt_review

        files = data.get('files')
        if not isinstance(files, list) or not 1 <= len(files) <= DEFAULT_LIMITS['files']:
            raise ValueError('Choose 1 to 64 text or Markdown files.')
        mode = data.get('mode', 'not-compared')
        if mode not in ('not-compared', 'compare'):
            raise ValueError('Choose whether to compare possible links.')
        include_excerpts = data.get('include_long_excerpts', False)
        if type(include_excerpts) is not bool:
            raise ValueError('Long paragraph review requires a boolean option.')
        total = 0
        names = set()
        encoded_file_limit = 4 * ((DEFAULT_LIMITS['file_bytes'] + 2) // 3)
        with TemporaryDirectory(prefix='mplpb-sort-') as directory:
            folder = Path(directory)
            for file in files:
                name, content = file['name'], file['base64']
                if (not isinstance(name, str) or not 1 <= len(name) <= 160
                        or name.startswith('.') or re.search(r'[/\\\x00-\x1f\x7f]', name)
                        or Path(name).suffix.lower() not in EXTENSIONS):
                    raise ValueError('Choose visible UTF-8 text or Markdown files with simple filenames.')
                if name.casefold() in names:
                    raise ValueError('Rename files that have the same name before sorting.')
                names.add(name.casefold())
                if not isinstance(content, str) or len(content) > encoded_file_limit:
                    raise ValueError('Each file can contain up to 1 MiB.')
                raw = base64.b64decode(content, validate=True)
                total += len(raw)
                if len(raw) > DEFAULT_LIMITS['file_bytes'] or total > DEFAULT_LIMITS['total_bytes']:
                    raise ValueError('Choose up to 1 MiB per file and 8 MiB total.')
                try:
                    raw.decode('utf-8')
                except UnicodeDecodeError as exc:
                    raise ValueError(f'Save {name} as UTF-8 text and try again.') from exc
                (folder / name).write_bytes(raw)
            graph = sort_directory(folder, mode=mode)
            return add_excerpt_review(folder, graph) if include_excerpts else graph

    def import_source(self, data):
        with self.chat_lock:
            if data.get('local_document') is True:
                return self.collections.add(data.get('corpus'), data.get('title'), data.get('url'),
                                            data.get('text'), transport='user-local-text-v1')
            return self.collections.add(data.get('corpus'), data.get('title'), data.get('url'), data.get('text'))

    def reset_collection(self, data):
        return self.reset_collections({'corpora':[data.get('corpus')]})

    def reset_collections(self, data):
        with self.chat_lock:
            keys=data.get('corpora')
            entries=self.collections.entries()
            if not isinstance(keys,list) or not 1 <= len(keys) <= 32 or any(not isinstance(k,str) or k not in entries for k in keys) or len(set(keys)) != len(keys):
                raise ValueError('Select 1–32 distinct saved collections; bundled corpora cannot be cleared')
            previous = self.sessions
            updated = {sid: s for sid, s in self.sessions.items() if s['corpus'] not in keys}
            self.session_store.save(updated); self.sessions = updated
            try: result = self.collections.reset_many(keys,previous)
            except Exception:
                self.session_store.save(previous); self.sessions = previous
                raise
            for sid in previous.keys() - updated.keys():
                self.factual_anchors.pop(sid, None)
            return result

    def topic_store(self, corpus):
        return self.collections.topics(corpus) if isinstance(corpus, str) and corpus.startswith('mind-') else self.topics

    def prepare_search(self, query, wiki):
        if wiki == 'web': raise ValueError('Hosted web crawling uses the standalone browser build; choose a Wikipedia mode in desktop mode.')
        found = self.topics.search(query, wiki)
        async def fetch(title): return W.request(W.APIS[wiki], [title])
        return asyncio.run(TC.collect(found, fetch))

    def build_search(self, query, wiki):
        plan = self.prepare_search(query, wiki)
        if not plan['sources']:
            return None, {'kind':'crawl_failed', 'message':'No pinned seed page was captured. No MPLPB was built.',
                          'search':plan['search'], 'crawl':{k:v for k,v in plan.items() if k not in {'sources','search'}},
                          'context':None, 'sources':[], 'reasoning':['Search snippets were not promoted to source evidence.']}
        collection = self.collections.create(query[:80])
        key = collection['corpus']; store = self.collections.topics(key)
        imported, failures = [], list(plan['failures'])
        original = W.request
        try:
            for source in plan['sources']:
                def supplied(api, titles, source=source):
                    if api != W.APIS[wiki] or titles != [source['requested']]: raise ValueError('Crawl import request differs')
                    return source['raw'], source['metadata']
                W.request = supplied
                try: imported.append(store.import_title(source['requested'], wiki))
                except Exception as exc: failures.append({'title':source['title'], 'reason':str(exc)})
        finally: W.request = original
        self.collections.root(key)
        crawl = {'query':query, 'wiki':wiki, 'searched_at':plan['search'].get('searched_at'),
                 'seed':plan['sources'][0]['title'], 'limits':plan['limits'], 'edges':plan['edges'],
                 'imported':[{'title':s['title'], 'pin':s['source_pin'], 'capture':s['capture']} for s in imported], 'failures':failures}
        self.collections.record_crawl(key,crawl)
        if not imported:
            return key, {'kind':'crawl_failed','message':'Pinned imports failed. The empty collection and failure record were retained.', 'crawl':crawl,'context':None,'sources':[],'reasoning':['No source answer or evaluation score claimed.']}
        context = C.context_for(self.root(key), imported[0]['title'], 'internal') if imported else None
        return key, {'kind':'built', 'message':'Built MPLPB “'+collection['name']+'” with '+str(len(imported))+' pinned pages. '+
                    ('Some linked pages failed; see the crawl record. ' if failures else '')+'Ask “what is it?” or “summarize it”, or select another exact page title.',
                    'crawl':crawl, 'context':context, 'sources':[context] if context else [],
                    'reasoning':['Bounded literal-link crawl; navigation links do not prove relationships.', 'Revision main slots pinned; no evaluation score or semantic relevance claim.']}

    def inventory(self, corpus, profile):
        root = self.root(corpus)
        if profile not in R.PROFILES:
            raise ValueError('Unknown profile')
        policy = R.PROFILES[profile]
        ledger = L.Ledger(root)
        current = {r.path for r in ledger.servable()}
        pages = []
        for rec in ledger.records:
            depth = ledger.depth(rec)
            reason = ledger.quarantine_reason(rec)
            eligible = rec.path in current
            if not reason and not eligible:
                reason = 'retired' if ledger.effective_status(rec) == 'retired' else 'not current or valid lineage'
            if eligible and external_restriction(rec, policy):
                eligible, reason = False, 'withheld by external profile'
            if eligible and policy.max_depth is not None and depth > policy.max_depth:
                eligible, reason = False, 'withheld by depth limit'
            pages.append({'id': rec.id, 'path': rec.path, 'title': rec.title,
                          'scope': rec.scope, 'status': ledger.effective_status(rec),
                          'origin': rec.origin, 'depth': depth, 'intact': rec.intact,
                          'eligible': eligible, 'reason': reason})
        return {'pages': pages, 'profile': profile,
                'eligible': sum(p['eligible'] for p in pages),
                'notice': 'Inventory lists local records; eligibility does not certify their claims.'}

    def query(self, data):
        with self.chat_lock:
            return self._query(data)

    def _query(self, data):
        if any(key in data for key in ('reader_model', 'reviewer_model', 'reader_endpoint', 'reader_digest', 'reviewer_digest', 'local_reader')):
            raise ValueError('Reader connections and models must be configured by the host')
        question = data.get('question')
        if not isinstance(question, str) or not question.strip() or len(question) > 4000:
            raise ValueError('Enter a question of 1–4000 characters')
        name = data.get('profile', 'internal')
        if name not in R.PROFILES:
            raise ValueError('Unknown profile')
        if data.get('corpus') not in self.roots():raise ValueError('Unknown corpus')
        from mplpb_answers.advanced import investigation_budget, _coordinate
        effort = data.get('effort', 'standard')
        investigation_budget(effort)
        if effort != 'standard' and data.get('mode', 'supported') != 'supported':
            raise ValueError('Argus investigation requires Strict query mode')
        help_result=M.help_reply(question,None)
        if help_result:
            return {'help':help_result,'reader':{'kind':'help','question':question,'text':help_result['message'],'profile':name,'matched_on':'interface instruction intent'},'gate':{'sources':[]},'live_verified_by_this_query':False}
        root = self.root(data.get('corpus'))
        profile = R.PROFILES[name]
        if data.get('mode') == 'candidates':
            from mplpb_answers.support import candidate_answer
            answer, reader = candidate_answer(root, question, profile)
            reader['kind'] = 'candidate_only' if answer.kind == R.RETURN else answer.kind
        elif data.get('mode', 'supported') in {'supported', 'assisted'}:
            from mplpb_answers.pipeline import answer_query
            result = answer_query(root, question, profile, mode='assisted' if data.get('mode') == 'assisted' else 'strict', reader=self.local_reader)
            answer = result.strict
            reader = result.legacy()
        else:
            raise ValueError('Unknown query mode')
        # A checked multi-source answer need not have one legacy owner record.
        # Keep its contract-derived citations rather than replace them with an
        # empty legacy citation. This applies to supported composition generally.
        contract_citation = (reader.get('answer_supported') and answer.record is None
                             and reader.get('answer_contract', {}).get('claims'))
        if (contract_citation or reader.get('answer_contract',{}).get('question_normalization',{}).get('version') == 'declared-conversation-rewrite-v1'):
            reader['citation'] = reader.get('citation','') if reader.get('answer_supported') else ''
        else:
            reader['citation'] = answer.citation() if reader.get('answer_supported', data.get('mode') == 'candidates') else ''
        if answer.record:
            reader['title'] = answer.record.title
        gate = G.gather(root, question, profile).to_dict() if data.get('mode') == 'candidates' else result.gate
        response = {'reader': reader, 'gate': gate, 'live_verified_by_this_query': False}
        if effort == 'argus':
            inspection = _coordinate(root, question, profile, result, effort=effort)
            if inspection['status'] == 'source_changed':
                raise ValueError('Sources changed during investigation; retry the query')
            response['advanced'] = inspection
        return response

    def retrieve(self, data):
        from mplpb_combined.retrieval import retrieve
        if not isinstance(data, dict) or set(data) - {'question', 'corpus', 'profile'}:
            raise ValueError('Invalid page retrieval arguments')
        if not isinstance(data.get('corpus'), str) or data['corpus'] not in self.roots():
            raise ValueError('Unknown corpus')
        name = data.get('profile', 'internal')
        if not isinstance(name, str) or name not in R.PROFILES:
            raise ValueError('Unknown profile')
        return retrieve(self.root(data['corpus']), data.get('question'), R.PROFILES[name])

    def page(self, corpus, path, profile):
        root = self.root(corpus)
        if profile not in R.PROFILES:
            raise ValueError('Unknown profile')
        ledger = L.Ledger(root)
        records = [r for r in ledger.servable() if r.path == path]
        if len(records) != 1:
            raise ValueError('Page is absent, altered or not current')
        rec = records[0]
        p = R.PROFILES[profile]
        if external_restriction(rec, p) or (p.max_depth is not None and ledger.depth(rec) > p.max_depth):
            raise ValueError('Page is withheld by this profile')
        from mplpb_answers.procedures import automatic_tags
        tags=automatic_tags(text_of(rec.body_html),{'id':rec.id,'path':rec.path,'hash':rec.hash})
        return {'procedure_tags':tags, 'id': rec.id, 'title': rec.title, 'path': rec.path, 'text': text_of(rec.body_html),
                'hash': rec.hash, 'fields': rec.fields, 'depth': ledger.depth(rec)}

    def chat(self, data):
        message = data.get('message')
        if not isinstance(message, str) or not 1 <= len(message.strip()) <= 4000:
            raise ValueError('Chat needs 1–4000 characters')
        message = message.strip()
        corpus, profile = data.get('corpus'), data.get('profile', 'internal')
        if profile not in R.PROFILES or corpus not in self.roots():
            raise ValueError('Unknown corpus or profile')
        from tools import free_chat as FC
        with self.chat_lock:
            if message.casefold().strip(' .?!') in FC.STOP and FC.active(data):
                self.free_sessions.pop(data.get('session'),None)
                data=dict(data,session=None,off_record=False)
            elif FC.active(data):
                result = FC.respond(self,data)
                if isinstance(data.get('session'), str):
                    self.factual_anchors.pop(data['session'], None)
                return result
            sid = data.get('session')
            if sid:
                if sid not in self.sessions:
                    raise ValueError('Chat session expired; start a new chat')
                session = copy.deepcopy(self.sessions[sid])
                if session['corpus'] != corpus or session['profile'] != profile:
                    self.factual_anchors.pop(sid, None)
                    session['context'] = None
                    session.get('mind',{}).pop('procedure_selector',None)
                    session.get('mind',{}).pop('procedure_pending',None)
                    session.setdefault('mind',{}).pop('social',None)
                    session['mind'].pop('emotional',None)
                    session['corpus'], session['profile'] = corpus, profile
            else:
                if len(self.sessions) >= 32:
                    raise ValueError('Save slots full; explicitly restart an old session to free one. No session was deleted.')
                sid = uuid.uuid4().hex
                session = {'corpus': corpus, 'profile': profile, 'context': None, 'log': [], 'mind': {'notes': []}}
            if len(session['log']) >= 1000:
                raise ValueError('1000-turn save limit reached. State retained; export before an explicit restart.')
            wiki = data.get('wiki', 'simple')
            memory=session.setdefault('mind',{'notes':[]})
            if T.casual_key(message) not in {'yes','yes please','lets explore',"let's explore",'no','no thanks','keep chatting','stay casual'}:
                memory.pop('topic_offer',None)
            from tools import structured_requests as SR
            structured=SR.parse(message,session)
            if structured['action'] not in {'select_activity','calculation_input'}:memory.pop('pending_activity',None)
            if structured['action'] not in {'select_sense','lexical_followup','lexical_nuance'} and not TD.recognize(message,session):
                memory.pop('lexical_discussion',None)
            interpretation=CC.prepare(message,session)
            original_message=message
            message=interpretation['resolved']
            if F.topic_request(original_message,session):
                message=original_message
                interpretation['resolved']=message
            else:
                memory.pop('reference_topic',None)
            language_request=LP.parse(message,memory,session.get('context'))
            casual=None
            from tools import library_chat as LC
            if not original_message.casefold().startswith(('library choose ','library choices ')):
                session['mind'].pop('library_pending',None)
            from tools import factual_chat, factual_followup
            request_sid = sid
            prior_frame = factual_followup.frame(self.sessions.get(request_sid))
            if data.get('reset_factual_context') is True:
                self.factual_anchors.pop(request_sid, None)
            anchor = copy.deepcopy(self.factual_anchors.get(request_sid))
            environment_result=factual_chat.handle(self,data,session,original_message,corpus,profile)
            if environment_result is None:
                environment_result = factual_followup.handle(self, data, session, corpus, profile, original_message, anchor)
            if environment_result is None:
                environment_result=LC.handle(self,original_message,session,profile)
            if environment_result is None:
                environment_result=PR.handle(self,session,original_message,corpus,profile)
            if environment_result is None:
                environment_result=CR.execute(self,data,session,interpretation,corpus,profile)
            memory=session['mind']
            if environment_result and data.get('default_chat') and not session.get('environment') and not session.get('context'):
                session['environment']={'mode':'chat','corpora':[],'focus_corpus':None}
            tutor=environment_result
            if tutor is None:
                tutor=SP.execute(message,session,'legacy',self,corpus,profile)
                memory=session['mind']
            if tutor is not None:result=tutor
            elif T.key(message) in T.LIST:
                try:
                    pages=[p for p in self.inventory(corpus,profile)['pages'] if p['eligible']]
                    result=M.reply('collection','Your MPLPB has '+str(len(pages))+' eligible page(s).\n\n'+('\n'.join(p['title'] for p in pages[:40]) if pages else 'No eligible pages are loaded. Choose a Wikipedia mode and build a topic collection.')+'\n\nWhich page would you like to explore?',session['context'],'INVENTORY-1',authority='local_inventory',topics=[p['title'] for p in pages[:40]],suggestions=['topic '+p['title'] for p in pages[:4]]+['how do I search?','guide me'])
                except (ValueError,OSError) as exc:
                    result=M.reply('clarify','This collection is blocked: '+str(exc)+'\n\nIts saved files remain. Use search to build a fresh collection under this runtime, or refresh the old collection by explicitly reimporting its titles. You can also use the confirmed clear controls. Help still works.',None,'INVENTORY-BLOCKED',suggestions=['how do I search?','how do I clear all?','guide me'])
            elif message.lower().startswith('search '):
                if data.get('local_only') is True:
                    raise ValueError('Local-only API: remote search is disabled')
                if len(self.sessions) >= 32: raise ValueError('Save slots full; no crawl or collection created')
                if len(self.collections.entries()) >= 32: raise ValueError('Collection limit reached; no crawl created')
                built, result = self.build_search(message[7:].strip(), wiki)
                if built:
                    corpus = built
                    if data.get('session'): sid = uuid.uuid4().hex
                    active_guide=memory.get('guide',{}).get('active')
                    session = {'corpus':corpus,'profile':profile,'context':None,'log':[], 'mind':{'notes':[]}}
                    if active_guide:session['mind']['guide']={'active':True,'step':2}
                    if profile != 'internal':
                        result['context'], result['sources'] = None, []
                        result['message'] += ' Sources remain subject to the selected delivery profile.'
            elif message.lower().startswith('find '):
                if data.get('local_only') is True:
                    raise ValueError('Local-only API: remote search is disabled')
                found = self.topic_store(corpus).search(message[5:].strip(), wiki)
                result = {'kind': 'search', 'message': 'Choose a title to import. Search snippets are not local evidence.',
                          'search': found, 'sources': [], 'reasoning': ['Explicit remote topic search; no source claims inferred.'],
                          'context': session['context']}
            elif message.lower().startswith('import '):
                if data.get('local_only') is True:
                    raise ValueError('Local-only API: remote import is disabled; use importSource with supplied text')
                imported = self.topic_store(corpus).import_title(message[7:].strip(), wiki)
                corpus = corpus if corpus.startswith('mind-') else 'topics'
                context = None
                delivery_notice = ''
                try:
                    context = C.context_for(self.root(corpus), imported['title'], profile)
                except ValueError as exc:
                    delivery_notice = ' Local capture retained, but this profile/collection cannot serve it: ' + str(exc)
                result = {'kind': 'import', 'message': imported['notice'] + delivery_notice, 'imported': imported,
                          'context': context, 'sources': [context] if context else [],
                          'reasoning': ['Main revision slot SHA-1 and wikitext SHA-256 checked; raw bytes retained.']}
            elif (guide := M.help_reply(message, session['context'])) is not None:
                result = guide
            elif message.lower().strip(' ?.!') in {'who made you', 'who is your creator', 'what are you',
                   'what can you do', 'about yourself', 'who am i', 'mplpb creator', 'who created you',
                   'who are you', 'what is mplpb', 'what is your name', 'what is your purpose',
                   'who made mplpb', 'who created mplpb', 'who built you', 'tell me about yourself',
                   'what are your rules', 'what are your limits', 'how do you work'}:
                own = self.query({'corpus': 'system', 'profile': profile, 'question': 'MPLPB system creator', 'mode':'candidates'})
                result = {'kind': own['reader']['kind'], 'message': own['reader']['text'], 'reader': own['reader'], 'source_corpus':'system',
                          'gate': own['gate'], 'context': session['context'], 'sources': own['gate']['sources'],
                          'reasoning': ['SELF-1: return the sealed self-reference page; creator attribution is a declaration, not identity authentication.']}
            else:
                interpreted=T.local_phrase(message)
                result = SP.read_source(self,corpus,self.root(corpus),profile,interpreted,session['context'],session.setdefault('mind',{'notes':[]}))
                if result['kind'] in {'not_in_corpus','unknown_relation'}:
                    offer = Q.missing(message,result.get('context'))
                    result['message'] += '\n\n' + offer['message']
                    result['suggestions'] = offer['suggestions']
                    result['source_offer'] = offer['source_offer']
                if interpreted!=message:result.setdefault('reasoning',[]).append({'rule':'PHRASE-1','interpreted_as':interpreted})
            result=RD.adjudicate(result,session.get('environment',{}).get('mode','focus' if session.get('context') or result.get('context') or result['kind'] in {'return','summary','grounded_answer','relations','federated_answers'} else 'chat'))
            if result['determination']['outcome']=='no_eligible_candidate':
                session['mind'].pop('topic_offer',None)
                session['mind']['casual_active']=False
            if result['kind'] in {'import','built'}:
                session['environment']={'mode':'focus','corpora':[corpus],'focus_corpus':corpus if result.get('context') else None}
            if session.get('environment'):
                result['environment']=copy.deepcopy(session['environment'])
                if result.get('context') and not result.get('source_corpus') and session['environment'].get('focus_corpus') and not result.get('scope_results') and result.get('authority')!='lexical_reference':
                    result['source_corpus']=session['environment']['focus_corpus']
                    result['sources']=[dict(s,corpus=result['source_corpus']) for s in result.get('sources',[])]
                result.setdefault('response_structure',{}).setdefault('mode',session['environment']['mode'])
                if result.get('authority')=='conversation_structure' and (session['environment']['mode']=='chat' or result.get('response_structure',{}).get('factual_claims') is False):
                    result['support_notice']=E.D.NOTICE
                    result['response_structure']['mplpb_supported']=False
            if result.get('determination',{}).get('basis')=='conversation':
                result['support_notice']=E.D.NOTICE
                result.setdefault('response_structure',{})['mplpb_supported']=False
            if not result.get('response_structure',{}).get('intent','').startswith('social_'):
                session['mind'].pop('social',None)
            session['corpus'], session['context'] = corpus, result.get('context')
            T.followups(result,session['mind'])
            approved_message=result.get('message','')
            result=LP.finish(result,language_request,session['mind'],len(session['log'])+1)
            result=CC.finish(interpretation,result,session)
            from tools.response_validation import validate_response
            turn = (request_sid, data, session, corpus, profile, original_message, anchor, prior_frame)
            result=validate_response(self,result,profile,corpus,approved_message,followup_turn=turn)
            try:
                next_anchor = factual_followup.seed(self, data, session, corpus, profile, original_message, result)
            except (OSError, ValueError):
                next_anchor = None
            M.record(session.setdefault('mind', {'notes': []}), result)
            result['question_frame']=E.IC.PF.frame(message)
            payload = {'question': original_message, 'corpus': corpus, 'profile': profile, 'response': result}
            payload['answer_support_code'] = __import__('mplpb_answers.support', fromlist=['code_pins']).code_pins()
            payload['chat_phrasing_sha256']=hashlib.sha256(Path(CX.__file__).with_name('chat_phrasing.py').read_bytes()).hexdigest()
            payload['skill_planner_version']=SP.VERSION
            payload['skill_planner_sha256']=hashlib.sha256(Path(SP.__file__).read_bytes()).hexdigest()
            payload['conversation_router_version']=CR.VERSION
            payload['conversation_router_sha256']=hashlib.sha256(Path(CR.__file__).read_bytes()).hexdigest()
            payload['conversation_continuity_version']=CC.VERSION
            payload['conversation_continuity_sha256']=hashlib.sha256(Path(CC.__file__).read_bytes()).hexdigest()
            payload['conversation_branches_version']=CB.VERSION
            payload['conversation_branches_sha256']=hashlib.sha256(Path(CB.__file__).read_bytes()).hexdigest()
            payload['conversation_engine_version']=CE.VERSION
            payload['conversation_engine_sha256']=hashlib.sha256(Path(CE.__file__).read_bytes()).hexdigest()
            payload['context_index_version']=CX.VERSION
            payload['context_index_sha256']=hashlib.sha256(Path(CX.__file__).read_bytes()).hexdigest()
            payload['dialogue_rules_version']=DR.VERSION
            payload['dialogue_rules_sha256']=hashlib.sha256(Path(DR.__file__).read_bytes()).hexdigest()
            payload['conversation_memory_version']=CM.VERSION
            payload['conversation_memory_sha256']=hashlib.sha256(Path(CM.__file__).read_bytes()).hexdigest()
            payload['proposition_chat_version']=PC.VERSION
            payload['proposition_chat_sha256']=hashlib.sha256(Path(PC.__file__).read_bytes()).hexdigest()
            payload['self_knowledge_version']=SK.VERSION
            payload['self_knowledge_sha256']=hashlib.sha256(Path(SK.__file__).read_bytes()).hexdigest()
            payload['language_planner_version']=LP.VERSION
            payload['language_planner_sha256']=hashlib.sha256(Path(LP.__file__).read_bytes()).hexdigest()
            payload['mind_version'] = M.VERSION
            payload['mind_sha256'] = hashlib.sha256(Path(M.__file__).read_bytes()).hexdigest()
            payload['grounded_chat_version'] = Q.VERSION
            payload['grounded_chat_sha256'] = hashlib.sha256(Path(Q.__file__).read_bytes()).hexdigest()
            payload['emotional_rules_version']=E.EM.VERSION
            payload['emotional_rules_sha256']=hashlib.sha256(Path(E.EM.__file__).read_bytes()).hexdigest()
            payload['determination_version']=RD.VERSION
            payload['determination_sha256']=hashlib.sha256(Path(RD.__file__).read_bytes()).hexdigest()
            payload['casual_rules_version']=E.D.VERSION
            payload['casual_rules_sha256']=hashlib.sha256(Path(E.D.__file__).read_bytes()).hexdigest()
            payload['question_frame_version'] = E.IC.PF.VERSION
            payload['question_frame_sha256'] = hashlib.sha256(Path(E.IC.PF.__file__).read_bytes()).hexdigest()
            payload['idea_chat_version'] = E.IC.VERSION
            payload['idea_chat_sha256'] = hashlib.sha256(Path(E.IC.__file__).read_bytes()).hexdigest()
            payload['environment_version'] = E.VERSION
            payload['environment_sha256'] = hashlib.sha256(Path(E.__file__).read_bytes()).hexdigest()
            payload['construction_version'] = N.VERSION
            payload['construction_sha256'] = hashlib.sha256(Path(N.__file__).read_bytes()).hexdigest()
            payload['social_chat_version'] = S.VERSION
            payload['social_chat_sha256'] = hashlib.sha256(Path(S.__file__).read_bytes()).hexdigest()
            # A successful build can select a new destination session. The
            # original saved session must still match the frame we started with.
            if factual_followup.frame(self.sessions.get(request_sid)) != prior_frame:
                self.factual_anchors.pop(request_sid, None)
                raise ValueError('The chat session changed before delivery. Ask the full question again.')
            entry = C.log_turn(session['log'], payload)
            updated = dict(self.sessions, **{sid: session})
            self.session_store.save(updated)
            self.sessions = updated
            self.factual_anchors.pop(request_sid, None)
            if next_anchor is not None:
                self.factual_anchors[sid] = next_anchor
            return {'session': sid, 'corpus': corpus, 'profile': profile, 'response': result,
                    'turn': entry['index'], 'turn_sha256': entry['sha256'],
                    'mind': {'notes': list(session['mind']['notes']), 'context': session['context']},
                    'logic_version': M.VERSION, 'notice': 'Deterministic chat; explicit context and rules. No language model.'}

    def export_chat(self, data):
        with self.chat_lock:
            if data.get('session') not in self.sessions:
                raise ValueError('Unknown chat session')
            log = self.sessions[data['session']]['log']
            return {'schema': 1, 'turns': list(log), 'chain_intact': C.verify_log(log),
                    'notice': 'Hash continuity only. Not authenticated authorship, source truth or an evaluation score.'}

    def reset_chat(self, data):
        if str(data.get('session','')).startswith('free:'):
            self.free_sessions.pop(data['session'],None)
            return {'reset':True,'notice':'Ephemeral conversation cleared.'}
        with self.chat_lock:
            updated = dict(self.sessions)
            updated.pop(data.get('session'), None)
            self.session_store.save(updated)
            self.sessions = updated
            self.factual_anchors.pop(data.get('session'), None)
        return {'reset': True}

    def resume_chat(self, data):
        with self.chat_lock:
            sid = data.get('session')
            if sid not in self.sessions:
                raise ValueError('Saved session unavailable. Nothing was automatically restarted.')
            session = self.sessions[sid]
            self.factual_anchors.pop(sid, None)
            return {'session': sid, 'corpus': session['corpus'], 'profile': session['profile'],
                    'context': session['context'], 'notes': list(session.get('mind', {}).get('notes', [])),
                    'turns': copy.deepcopy(session['log']), 'chain_intact': C.verify_log(session['log'])}

    def history(self, corpus=None):
        head_path = W.KIT / 'head.json'
        head = json.loads(head_path.read_text()) if head_path.exists() else None
        versions = []
        for folder in ('captures', 'archives'):
            for path in sorted((W.KIT / folder).glob('*/manifest.json'), reverse=True):
                manifest = json.loads(path.read_text())
                rel = path.parent.relative_to(W.KIT).as_posix()
                versions.append({'path': rel, 'active': bool(head and head['snapshot'] == rel),
                    'schema': manifest.get('schema'), 'source': manifest.get('api'),
                    'observed_at': manifest.get('request', {}).get('retrieved_at'),
                    'renderer': manifest.get('renderer'), 'pages': manifest.get('pages', []),
                    'history': manifest.get('history'), 'status': manifest.get('status', 'retained capture'),
                    'code_matches_now': not W.code_errors(manifest.get('code', {}))})
        versions.sort(key=lambda item: item.get('observed_at') or '', reverse=True)
        collection = None
        topics = self.topics
        if isinstance(corpus, str) and corpus.startswith('mind-'):
            self.collections.root(corpus)
            topics = self.collections.topics(corpus)
            entry = self.collections.entries()[corpus]
            collection = {'name': entry['name'], 'captures': [json.loads((self.collections.path(corpus) / 'captures' / c['id'] / 'manifest.json').read_text()) for c in entry.get('captures', [])],
                          'crawl': json.loads((self.collections.path(corpus)/'crawl.json').read_text()) if entry.get('crawl_sha256') else None}
        return {'head': head, 'versions': versions, 'topic_history': topics.history(), 'collection_history': collection,
                'notice': 'Capture and verification dates are separate. Stored passes are historical; this view makes no live request.'}

    def experiment(self):
        base = ROOT / 'docs/patch-canned/supplied'
        return {'report': json.loads((base / 'experiment/results.json').read_text()),
                'note': (base / 'EXPERIMENT.md').read_text(),
                'status': 'Supplied experiment, preserved unchanged; live claims not independently rerun.'}


def handler(app):
    html = (ROOT / 'index.html').read_bytes()
    scripts = re.findall(rb'<script>(.*?)</script>', html, re.DOTALL)
    script_pins = ' '.join("'sha256-" + base64.b64encode(hashlib.sha256(script.replace(b'\r\n', b'\n').replace(b'\r', b'\n')).digest()).decode() + "'" for script in scripts)
    class Handler(BaseHTTPRequestHandler):
        def send(self, status, body, mime='application/json; charset=utf-8'):
            if not isinstance(body, bytes):
                body = json.dumps(body, ensure_ascii=False).encode()
            self.send_response(status)
            self.send_header('Content-Type', mime)
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Cache-Control', 'no-store')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Content-Security-Policy', "default-src 'self'; style-src 'self' 'unsafe-inline'; script-src " + script_pins + "; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(body)

        def local(self):
            port = self.server.server_port
            return self.headers.get('Host') in {f'127.0.0.1:{port}', f'localhost:{port}'}

        def do_GET(self):
            if not self.local():
                return self.send(403, {'error': 'Local host required'})
            route = urlsplit(self.path)
            if app.work_store is not None:
                return self.send(404, {'error': 'Dedicated specialist work API; use authenticated /api/work'})
            try:
                if route.path in ('/', '/index.html'):
                    return self.send(200, html, 'text/html; charset=utf-8')
                if route.path == '/api/inventory':
                    q = parse_qs(route.query)
                    return self.send(200, app.inventory(q['corpus'][0], q.get('profile', ['internal'])[0]))
                if route.path == '/api/team-building':
                    return self.send(200, app.team_building_role(parse_qs(route.query).get('role', [None])[0]))
                if route.path == '/api/state':
                    return self.send(200, app.state())
                if route.path == '/api/history':
                    return self.send(200, app.history(parse_qs(route.query).get('corpus', [None])[0]))
                if route.path == '/api/experiment':
                    return self.send(200, app.experiment())
                if route.path == '/api/page':
                    q = parse_qs(route.query)
                    return self.send(200, app.page(q['corpus'][0], q['path'][0], q.get('profile', ['internal'])[0]))
                return self.send(404, {'error': 'Not found'})
            except (OSError, ValueError, TypeError, KeyError, W.SourceUnavailable) as exc:
                return self.send(400, {'error': str(exc)})

        def do_POST(self):
            if not self.local():
                return self.send(403, {'error': 'Local host required'})
            origin = self.headers.get('Origin')
            if origin and origin != 'http://' + self.headers.get('Host', ''):
                return self.send(403, {'error': 'Origin rejected'})
            if app.work_store is not None and self.path != '/api/work':
                return self.send(404, {'error': 'Not found'})
            operations = {'/api/work': lambda data: app.work(data, (self.headers.get('Authorization', '')[7:] if self.headers.get('Authorization', '').startswith('Bearer ') else '')), '/api/retrieve': app.retrieve, '/api/query': app.query, '/api/chat': app.chat,
                          '/api/collections/reset-many': app.reset_collections,
                          '/api/collections/export': app.export_collection, '/api/collections/restore': app.restore_collection, '/api/sorter/preview': app.sort_sources,
                          '/api/collections/create': app.create_collection, '/api/collections/reset': app.reset_collection, '/api/source/import': app.import_source,
                          '/api/chat/resume': app.resume_chat, '/api/chat/export': app.export_chat, '/api/chat/reset': app.reset_chat}
            if self.path not in operations:
                return self.send(404, {'error': 'Not found'})
            if self.headers.get('Content-Type', '').split(';')[0] != 'application/json':
                return self.send(415, {'error': 'JSON required'})
            try:
                length = int(self.headers.get('Content-Length', '0'))
                limit = 24_000_100 if self.path == '/api/collections/restore' else (11_250_000 if self.path == '/api/sorter/preview' else 16_384)
                if not 0 < length <= limit:
                    raise ValueError('Invalid request size')
                data = json.loads(self.rfile.read(length))
                if not isinstance(data, dict):
                    raise ValueError('Request must be an object')
                return self.send(200, operations[self.path](data))
            except (OSError, ValueError, TypeError, KeyError, W.SourceUnavailable) as exc:
                return self.send(400, {'error': str(exc)})
    return Handler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path)
    parser.add_argument('--library-manifest', type=Path, help='Explicit hierarchy over registered corpus keys')
    parser.add_argument('--work-store', type=Path, help='Explicit initialized specialist work store; seat RPC uses bearer capabilities')
    parser.add_argument('--reader-model', help='Explicit installed local model for opt-in assisted queries')
    parser.add_argument('--reviewer-model')
    parser.add_argument('--reader-endpoint', default='http://127.0.0.1:11434')
    parser.add_argument('--reader-digest'); parser.add_argument('--reviewer-digest')
    parser.add_argument('--port', type=int, default=8766)
    parser.add_argument('--open', action='store_true', help='Open the local UI in your default browser')
    args = parser.parse_args()
    local_reader = None
    if args.reader_model:
        from mplpb_answers.local_reader import OllamaLocalReader
        local_reader = OllamaLocalReader(args.reader_model, args.reader_endpoint, args.reviewer_model, model_digest=args.reader_digest, reviewer_digest=args.reviewer_digest)
    app = App(args.root, local_reader=local_reader, work_store=args.work_store, library_manifest=json.loads(args.library_manifest.read_text()) if args.library_manifest else None)
    server = ThreadingHTTPServer(('127.0.0.1', args.port), handler(app))
    label = 'Specialist work API' if args.work_store else 'Local ledger UI'
    print(f'{label}: http://127.0.0.1:{server.server_port}', flush=True)
    if args.open and not args.work_store:
        import threading
        import webbrowser
        browser_url = f'http://127.0.0.1:{server.server_port}'
        if args.root:
            browser_url += '?corpus=custom'
        threading.Thread(target=webbrowser.open, args=(browser_url,), daemon=True).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == '__main__':
    main()
