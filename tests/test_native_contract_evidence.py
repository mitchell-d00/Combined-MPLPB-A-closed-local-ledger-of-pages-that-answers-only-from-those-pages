import hashlib,json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest,zipfile
from tools.verify_native_contract_evidence import verify


class NativeEvidenceVerificationTests(unittest.TestCase):
    def packet(self,members=None,inventory=None):
        folder=TemporaryDirectory();self.addCleanup(folder.cleanup)
        path=Path(folder.name)/'evidence.zip';members={'report.log':b'original output'} if members is None else members
        inventory={k:hashlib.sha256(v).hexdigest() for k,v in members.items()} if inventory is None else inventory
        with zipfile.ZipFile(path,'x') as z:
            for name,raw in members.items():z.writestr(name,raw)
            z.writestr('MANIFEST.json',json.dumps({'schema':'native34-evidence-manifest-v1','members':inventory}))
        return path,hashlib.sha256(path.read_bytes()).hexdigest()

    def test_intact_packet_does_not_claim_behavior_or_research(self):
        path,pin=self.packet();result=verify(path,pin)
        self.assertEqual(result['status'],'PASS');self.assertEqual(result['members_verified'],1)
        self.assertFalse(result['behavior_replayed']);self.assertEqual(result['original_research_protocols_executed'],0)

    def test_wrong_outer_or_inner_pin_fails(self):
        path,pin=self.packet()
        with self.assertRaises(ValueError):verify(path,'0'*64)
        path,pin=self.packet(inventory={'report.log':'0'*64})
        with self.assertRaises(ValueError):verify(path,pin)

    def test_missing_member_or_unsafe_path_fails(self):
        path,pin=self.packet(inventory={})
        with self.assertRaises(ValueError):verify(path,pin)
        path,pin=self.packet(members={'../escape':b'content'})
        with self.assertRaises(ValueError):verify(path,pin)

    def test_duplicate_names_fail(self):
        path,_=self.packet()
        with zipfile.ZipFile(path,'a') as z:
            import warnings
            with warnings.catch_warnings():
                warnings.simplefilter('ignore',UserWarning);z.writestr('report.log',b'other')
        pin=hashlib.sha256(path.read_bytes()).hexdigest()
        with self.assertRaises(ValueError):verify(path,pin)
