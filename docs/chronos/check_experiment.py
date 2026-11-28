"""Frozen first-slice acceptance. Run from a Git checkout with the pinned history."""
import copy
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from mplpb_combined.ledger import Ledger, withdraw, write
from test_tools.chronos import AUTHORITIES, CATALOG, INDEX, Chronos, ancestry


ROOT = Path.cwd()
OBS = 'FRUS-D157-WRITTEN'
EXAM = 'FRUS01-BASELINE'
SECRET = 'Washington, June 2, 1971'


class FrozenChronos(unittest.TestCase):
    def setUp(self):
        self.workspace = tempfile.TemporaryDirectory()
        self.addCleanup(self.workspace.cleanup)
        self.root = Path(self.workspace.name)
        self.repo = self.root/'snapshot'
        self.repo.mkdir()
        gitdir = subprocess.check_output(['git','rev-parse','--absolute-git-dir'],text=True).strip()
        (self.repo/'.git').write_text('gitdir: '+gitdir+'\n')
        for name in (*AUTHORITIES,CATALOG,INDEX):
            dest = self.repo/name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT/name,dest)
        self.chronos = Chronos(self.repo)
        self.ledger = self.root/'ledger'
        self.ledger.mkdir()

    def amend(self, edited):
        catalog = copy.deepcopy(self.chronos.catalog)
        edited(catalog)
        (self.repo/CATALOG).write_text(json.dumps(catalog))
        self.chronos = Chronos(self.repo)
        return self.chronos.refresh()

    def source(self, **kwargs):
        return self.chronos.read(event=OBS,ledger=self.ledger,**kwargs)

    def assert_withheld(self):
        for query in ({'event':OBS},{'event':EXAM,'depth':1,'peer':True}):
            result = self.chronos.read(ledger=self.ledger,**query)
            row = next(row for row in result['events'] if row['id']==OBS)
            for field in ('witness','times','assessment','evidence'):
                self.assertNotIn(field,row)
            self.assertNotIn(SECRET,json.dumps(result))
            self.assertNotEqual(row['source_state'],'verified_printed_witness')

    def test_C01_repeat_generation(self):
        self.assertTrue(self.chronos.refresh())
        original = (self.repo/INDEX).read_bytes()
        self.assertTrue(Chronos(self.repo).refresh())
        self.assertEqual(original,(self.repo/INDEX).read_bytes())
        self.assertNotIn(SECRET,original.decode())

    def test_C02_reciprocal_project_navigation(self):
        view = self.chronos.read(component='reader',timeline='project')
        rows = {row['id']:row for row in view['events']}
        for id in ('IR130-BLOCKED','IR131-REPAIR','IR132-INTEGRATION'):
            peer = self.chronos.read(event=id,peer=True)
            self.assertEqual(peer['events'][0],rows[id])
            self.assertIn('reader',[node['id'] for node in peer['peer']['components']])
            self.assertIn('docs/results.json',peer['peer']['authorities'])

    def test_C03_reciprocal_frus_navigation(self):
        self.chronos.example_ledger(self.ledger)
        result = self.source(peer=True,depth=1)
        row = result['events'][0]
        self.assertEqual(row['witness']['quote'],SECRET)
        self.assertFalse(row['assessment']['truth_verified'])
        self.assertIn(EXAM,[item['id'] for item in result['events']])
        reverse = self.chronos.read(event=EXAM,ledger=self.ledger,depth=1,peer=True)
        self.assertIn(row,reverse['events'])
        self.assertIn('reference-data',[node['id'] for node in result['peer']['components']])

    def test_C04_stale_and_missing_pins(self):
        (self.repo/AUTHORITIES[-1]).write_text('Different current index\n')
        self.assertEqual(self.chronos.read(event=OBS)['events'],[])
        self.assertEqual(self.chronos.freshness(),'stale')
        self.assertFalse(self.amend(lambda cat:cat['pins']['map'].update(sha256='0'*64)))
        self.assertEqual(self.chronos.read(event=OBS)['status'],'unresolved')

    def test_C05_bounded_cycles(self):
        visited = self.chronos.read(event='IR131-REPAIR',depth=2)
        self.assertTrue(visited['revisited'])
        cap = self.chronos.read(event='IR131-REPAIR',depth=2,limit=1)
        self.assertTrue(cap['truncated'])
        self.assertEqual(len(cap['events']),1)
        self.assertEqual(len(cap['links']),1)
        with self.assertRaises(ValueError):
            self.chronos.read(depth=3)

    def test_C06_uncertain_times(self):
        times = [
            {'literal':None,'role':'execution','precision':'unknown','timezone':None,'basis_ref':'tests','status':'unknown'},
            {'literal':'June 1971','role':'review','precision':'month','timezone':None,'basis_ref':'tests','status':'conflicting'},
            {'literal':'July 1971','role':'review','precision':'month','timezone':None,'basis_ref':'tests','status':'conflicting'},
        ]
        self.assertTrue(self.amend(lambda cat:cat['events'][0].update(times=times)))
        row = self.chronos.read(event='IR130-BLOCKED')['events'][0]
        self.assertEqual(row['times'],times)

    def test_C07_parent_order_with_reversed_timestamps(self):
        root = self.root/'git'
        root.mkdir()
        def git(*cmd):
            return subprocess.check_output(['git','-C',str(root),*cmd],text=True).strip()
        git('init','-q')
        git('config','user.name','Chronos synthetic fixture')
        git('config','user.email','chronos-fixture@example.invalid')
        env = {'GIT_AUTHOR_DATE':'2024-06-03T00:00:00Z','GIT_COMMITTER_DATE':'2024-06-03T00:00:00Z'}
        import os
        with patch.dict(os.environ,env):
            git('commit','-q','--allow-empty','-m','parent')
        parent = git('rev-parse','HEAD')
        with patch.dict(os.environ,{key:'2024-06-02T00:00:00Z' for key in env}):
            git('commit','-q','--allow-empty','-m','child earlier on clock')
        child = git('rev-parse','HEAD')
        self.assertGreater(git('show','-s','--format=%at',parent),git('show','-s','--format=%at',child))
        self.assertEqual(ancestry(root,parent,child),'ancestor')
        self.assertEqual(ancestry(root,child,parent),'descendant')
        self.assertEqual(ancestry(root,'0'*40,child),'unknown')

    def test_C08_distinct_public_appearances_and_candidate(self):
        self.chronos.example_ledger(self.ledger)
        def extras(cat):
            row = copy.deepcopy(next(row for row in cat['events'] if row['id']==OBS))
            row['id'] = 'SYNTHETIC-COPIED-APPEARANCE'
            row['source']['start'] += 1
            row['source']['end'] += 1
            cat['events'].append(row)
            cat['links'].append({'from':OBS,'to':row['id'],'kind':'possible_identity',
                                 'basis':'same declared name','evidence_status':'candidate','evidence_refs':['map']})
        self.assertTrue(self.amend(extras))
        ids = [row['id'] for row in self.chronos.read(timeline='source')['events']]
        self.assertIn(OBS,ids)
        self.assertIn('SYNTHETIC-COPIED-APPEARANCE',ids)
        self.assertEqual(self.source(depth=1)['events'][-1]['source_state'],'witness_unverified')

    def test_C09_no_candidate_promotion(self):
        self.chronos.example_ledger(self.ledger)
        link = next(link for link in self.source(depth=1)['links'] if link['kind']=='possible_reference')
        self.assertEqual(link['evidence_status'],'candidate')
        def promote_candidate(catalog):
            edge = next(link for link in catalog['links']
                        if link['from']=='FRUS-D159-SUBJECT' and link['to']==OBS
                        and link['kind']=='possible_reference')
            edge.update(evidence_status='documented')

        with self.assertRaises(ValueError):
            self.amend(promote_candidate)

    def test_C10_current_withdrawal_and_restriction(self):
        self.chronos.example_ledger(self.ledger)
        self.assertEqual(self.source()['events'][0]['witness']['quote'],SECRET)
        withdraw(self.ledger,'d157',when='2026-11-29T00:00Z')
        self.assert_withheld()
        old = Ledger(self.ledger, serving=False).by_id['d157'][0]
        (self.ledger/old.path).unlink()
        write(self.ledger,title=old.title,scope=old.scope,doc_id=old.id,body_html=old.body_html,
              not_for='Washington',external='no',when='2026-11-30T00:00Z',origin='machine')
        self.assertEqual(self.source()['events'][0]['source_state'],'source_restricted')
        self.assert_withheld()

    def test_C11_changed_or_conflicting_source(self):
        self.chronos.example_ledger(self.ledger)
        old = Ledger(self.ledger).by_id['d157'][0]
        duplicate = self.ledger/'duplicate'/Path(old.path).name
        duplicate.parent.mkdir()
        shutil.copyfile(self.ledger/old.path,duplicate)
        self.assert_withheld()
        duplicate.unlink()
        (self.ledger/old.path).unlink()
        write(self.ledger,title=old.title,scope=old.scope,doc_id=old.id,body_html=old.body_html+'<p>Changed.</p>',
              when='2026-11-30T00:00Z',origin='machine')
        self.assertEqual(self.source()['events'][0]['source_state'],'source_changed')
        self.assert_withheld()

    def test_C12_original_grades_visible(self):
        old = self.chronos.read(event='IR130-BLOCKED')['events'][0]
        self.assertEqual(old['assessment']['fresh'],'NOT_RUN')
        self.assertEqual(old['assessment']['git_effects'],'NOT_RUN')
        self.assertTrue(self.amend(lambda cat:cat['events'].append(dict(cat['events'][1],id='SYNTHETIC-REPAIR'))))
        self.assertEqual(old,self.chronos.read(event='IR130-BLOCKED')['events'][0])


if __name__=='__main__':
    unittest.main()
