import copy
import json
from pathlib import Path
import tempfile
import unittest
from tools import imp_ticker as imp

class ImpTickerTests(unittest.TestCase):
    def event(self, ident='turn9-closed'):
        return {'id':ident,'turn':'mnemosyne','actor':'Betty','phase':'closed',
            'observed_at':'2026-12-03T18:38:53Z','summary':'Reported final result; sprint closed.',
            'evidence':['https://github.com/'+imp.REPOSITORY+'/blob/'+'a'*40+'/RESULTS.md'],'visibility':'open'}

    def test_retains_first_receipt_and_idempotent_retry(self):
        feed=imp.empty();event=self.event()
        self.assertTrue(imp.append(feed,event)); original=copy.deepcopy(feed)
        self.assertFalse(imp.append(feed,event));self.assertEqual(feed,original)
        event['summary']='Retold result'
        with self.assertRaises(ValueError):imp.append(feed,event)
        self.assertEqual(feed,original)

    def test_changed_receipt_or_reordered_history_fails(self):
        feed=imp.empty();imp.append(feed,self.event());imp.append(feed,self.event('review'))
        changed=copy.deepcopy(feed);changed['events'][0]['summary']='Edited'
        with self.assertRaises(ValueError):imp.validate(changed)
        feed['events'].reverse()
        with self.assertRaises(ValueError):imp.validate(feed)

    def test_rejects_held_content_before_appending(self):
        feed=imp.empty();event=self.event();event['visibility']='blind'
        with self.assertRaises(ValueError):imp.append(feed,event)
        self.assertEqual(feed,imp.empty())
        event=self.event();event['private_key']='must not be accepted'
        with self.assertRaises(ValueError):imp.append(feed,event)
        self.assertEqual(feed,imp.empty())

    def test_requires_immutable_own_repo_pin(self):
        for url in ['https://github.com/'+imp.REPOSITORY+'/blob/main/a.md','https://example.org/a','javascript:alert(1)',
                    'https://github.com/'+imp.REPOSITORY+'/blob/'+'a'*40+'/../secret']:
            event=self.event();event['evidence']=[url]
            with self.subTest(url=url),self.assertRaises(ValueError):imp.check_event(event)

    def test_unknown_phase_and_invalid_time_fail(self):
        for key,value in [('phase','authorized-by-ticker'),('observed_at','yesterday'),('actor','Unknown'),('summary','a\nb')]:
            event=self.event();event[key]=value
            with self.subTest(key=key),self.assertRaises(ValueError):imp.check_event(event)

    def test_file_roundtrip_preserves_receipts(self):
        feed=imp.empty();imp.append(feed,self.event())
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/'events.json';imp.save(path,feed)
            self.assertEqual(imp.validate(json.loads(path.read_text())),feed)

if __name__=='__main__':unittest.main()
