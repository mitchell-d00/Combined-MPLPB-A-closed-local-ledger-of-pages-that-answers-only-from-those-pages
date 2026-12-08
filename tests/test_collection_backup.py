"""Casting 9B prospective 24-case engineering qualification. No live sources."""
import base64
import copy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from tools import chat_logic as C, collection_backup as B, wiki_live_eval as W
from tools.ledger_ui import App
from mplpb_combined import ledger as L
from tests.test_topic_chat_sources import response


def files(root):
    return {p.relative_to(root).as_posix():p.read_bytes() for p in root.rglob('*') if p.is_file()}


def reseal(backup):
    backup['sha256']=C.digest(backup['content']); return backup


def row(name,raw):
    return dict(path=name,bytes=len(raw),sha256=B.digest(raw),base64=base64.b64encode(raw).decode())


class CollectionBackupTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.base=Path(self.tmp.name)
        self.source=App(topic_base=self.base/'source/topics'); self.dest=App(topic_base=self.base/'dest/topics')
        self.key=self.source.create_collection({'name':'Portable café'})['corpus']
        for title,url,text in [('Café Orchid','https://example.org/cafe','Type: synthetic café\nLocation: Zürich\nColor: amber'),('Café Orchid','https://example.org/cafe','Type: synthetic café\nLocation: Zürich\nColor: violet'),('Beacon','https://example.org/beacon','Type: synthetic beacon\nLocation: Oslo')]:
            self.source.import_source(dict(corpus=self.key,title=title,url=url,text=text))
        self.original=files(self.source.collections.base)
        self.backup=self.source.export_collection({'corpus':self.key})
        self.other=self.dest.create_collection({'name':'Unrelated'})['corpus']
        self.dest.import_source(dict(corpus=self.other,title='Other',url='https://example.org/other',text='Type: unrelated'))
        self.session=self.dest.chat(dict(corpus=self.other,message='remember retained'))['session']
        self.before=files(self.base/'dest')

    def tearDown(self): self.tmp.cleanup()

    def restore(self,b=None): return self.dest.restore_collection({'backup':self.backup if b is None else b})

    def refused(self,b,pattern=None):
        with self.assertRaisesRegex((ValueError,OSError,KeyError,TypeError),pattern or '.'):
            self.restore(b)
        self.assertEqual(files(self.base/'dest'),self.before)
        self.assertEqual(files(self.source.collections.base),self.original)

    def test_01_intact_readonly_export(self):
        self.assertEqual(files(self.source.collections.base),self.original)
        key,entry,raw=B.decode(self.backup)
        self.assertEqual(key,self.key);self.assertEqual(len(entry['captures']),3);self.assertEqual(len(entry['records']),3)
        for name,payload in raw.items(): self.assertEqual(payload,(self.source.collections.base/key/name).read_bytes())
        self.assertNotIn('combined',raw); self.assertEqual(len(L.Ledger(self.source.collections.base/key/'pages').servable()),2)

    def test_02_fresh_restore_and_answers(self):
        self.assertEqual(self.restore()['corpus'],self.key)
        again=self.dest.export_collection({'corpus':self.key});self.assertEqual(again,self.backup)
        for question in ['What is the color of Café Orchid?','What is the population of Café Orchid?']:
            a=self.source.query(dict(corpus=self.key,question=question)); b=self.dest.query(dict(corpus=self.key,question=question))
            ar,br=dict(a['reader']),dict(b['reader'])
            ar.pop('root',None);br.pop('root',None)  # Installation path, not source evidence.
            self.assertEqual(ar,br)
            self.assertEqual(a['reader']['kind'],'not_in_corpus')  # Original ordinary form remains unsupported.
        self.assertEqual(self.dest.query(dict(corpus=self.key,question='What is the color of Café Orchid?',profile='external'))['reader']['kind'],'not_in_corpus')

    def test_03_topics_and_crawl(self):
        topics=self.source.collections.topics(self.key)
        for rev,date,text in [(100,'2026-10-08T12:00:00Z',"'''Cat''' is a synthetic source."),(101,'2026-10-08T12:02:00Z',"'''Cat''' is a revised synthetic source.")]:
            with patch.object(W,'request',return_value=response(revision=rev,date=date,text=text)): topics.import_title('Cat')
        self.source.collections.record_crawl(self.key,{'kind':'prepared-local-fixture','network':False,'sources':['https://example.org/cafe']})
        b=self.source.export_collection({'corpus':self.key}); self.restore(b)
        self.assertEqual(self.dest.export_collection({'corpus':self.key}),b)
        self.assertEqual(self.dest.collections.topics(self.key).history(),topics.history())

    def test_04_changed_bytes(self):
        b=copy.deepcopy(self.backup); b['content']['files'][0]['base64']='A'*len(b['content']['files'][0]['base64']);self.refused(reseal(b),'checksum')
    def test_05_outer_hash(self):
        b=copy.deepcopy(self.backup); b['sha256']='0'*64;self.refused(b,'checksum')
    def test_06_missing_capture(self):
        b=copy.deepcopy(self.backup);b['content']['files']=[r for r in b['content']['files'] if not r['path'].endswith('source.bin')];self.refused(reseal(b),'Missing capture')
    def test_07_extra_member(self):
        b=copy.deepcopy(self.backup);b['content']['files'].append(row('credentials.json',b'{}'));self.refused(reseal(b),'Unsupported')
    def test_08_duplicate_member(self):
        b=copy.deepcopy(self.backup);b['content']['files'].append(b['content']['files'][0]);self.refused(reseal(b),'Duplicate')
    def test_09_malformed_inventory(self):
        b=copy.deepcopy(self.backup);del b['content']['files'][0]['bytes'];self.refused(reseal(b),'fields')
    def test_10_schema(self):
        b=copy.deepcopy(self.backup);b['schema']='mplpb-source-collection-backup-v2';self.refused(b,'schema')
    def test_11_traversal(self):
        b=copy.deepcopy(self.backup);b['content']['files'][0]['path']='pages/../../escape';self.refused(reseal(b),'Unsafe')
    def test_12_absolute(self):
        b=copy.deepcopy(self.backup);b['content']['files'][0]['path']='/tmp/escape';self.refused(reseal(b),'Unsafe')
    def test_13_backslash(self):
        b=copy.deepcopy(self.backup);b['content']['files'][0]['path']='pages\\escape.html';self.refused(reseal(b),'Unsafe')
    def test_14_json_limit(self):
        b=copy.deepcopy(self.backup);b['content']['entry']['name']='X'*B.LIMITS['json_bytes'];self.refused(b,'JSON size')
    def test_15_count_limit(self):
        b=copy.deepcopy(self.backup);b['content']['files']=[b['content']['files'][0]]*(B.LIMITS['files']+1);self.refused(reseal(b),'count')
    def test_16_file_limit(self):
        b=copy.deepcopy(self.backup);b['content']['files'][0]['bytes']=B.LIMITS['file_bytes']+1;self.refused(reseal(b),'per-file')
    def test_17_total_limit(self):
        b=copy.deepcopy(self.backup);raw=b'x'*5_500_000;b['content']['files']=[row('captures/'+str(i)*32+'/source.bin',raw) for i in range(3)];self.refused(reseal(b),'decoded-byte')
    def test_18_base64(self):
        b=copy.deepcopy(self.backup);b['content']['files'][0]['base64']='!'*len(b['content']['files'][0]['base64']);self.refused(reseal(b),'base64')
    def test_19_id_collision(self):
        self.restore(); self.before=files(self.base/'dest');self.refused(self.backup,'collision')
    def test_20_name_collision(self):
        self.dest.create_collection({'name':'Portable café'});self.before=files(self.base/'dest');self.refused(self.backup,'collision')
    def test_21_commit_rollback(self):
        with patch.object(self.dest.collections,'save',side_effect=OSError('injected registry failure')):
            self.refused(self.backup,'injected registry')
        self.assertFalse((self.dest.collections.base/self.key).exists())
    def test_22_native_seal(self):
        b=copy.deepcopy(self.backup);r=next(r for r in b['content']['files'] if r['path'].endswith('.html') and b'violet' in base64.b64decode(r['base64']));prior=base64.b64decode(r['base64']);raw=prior.replace(b'violet',b'orange');self.assertNotEqual(prior,raw);r.update(row(r['path'],raw));self.refused(reseal(b),'seal|inventory')
    def test_23_forged_delivery(self):
        # Construct an internally sealed but policy-incompatible native store.
        base=self.source.collections.base/self.key/'pages'; ledger=L.Ledger(base);old=ledger.servable()[0]
        L.revise(base,old.id,body_html=old.body_html,origin='human',owner='verified-author')
        entries=self.source.collections.entries();entries[self.key]['records']=[(r.id,B.digest((base/r.path).read_bytes())) for r in L.Ledger(base).records]
        self.source.collections.save(entries)
        with self.assertRaisesRegex(ValueError,'provenance/delivery'): self.source.export_collection({'corpus':self.key})
        self.assertEqual(files(self.base/'dest'),self.before)
    def test_24_unrelated_chat_preserved(self):
        self.restore()
        after=files(self.base/'dest')
        for name,raw in self.before.items():
            if name!='collections/index.json': self.assertEqual(after[name],raw,name)
        self.assertEqual(self.dest.resume_chat({'session':self.session})['notes'],['retained'])
        self.assertEqual(files(self.source.collections.base),self.original)

    def test_25_separate_explicit_record_positive(self):
        self.restore()
        record=next(r for r in L.Ledger(self.source.collections.base/self.key/'pages').servable() if r.title=='Café Orchid')
        q='What is the color for record '+record.id+'?'
        a=self.source.query(dict(corpus=self.key,question=q))['reader'];b=self.dest.query(dict(corpus=self.key,question=q))['reader']
        self.assertEqual(a['kind'],'return');self.assertEqual(a['text'],'Color: violet')
        self.assertEqual(a['answer_contract']['claims'],b['answer_contract']['claims'])
        self.assertEqual(a['answer_contract']['claims'][0]['citations'][0]['quote'],'Color: violet')

if __name__=='__main__': unittest.main()
