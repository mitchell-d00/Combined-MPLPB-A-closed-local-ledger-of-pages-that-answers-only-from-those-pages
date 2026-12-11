"""Isolated installed-wheel smoke for the declared native Python minimum."""
import hashlib,json,tempfile,sys
import mplpb_answers, mplpb_combined, mplpb_work
from pathlib import Path
from mplpb_combined.ledger import write, withdraw
from mplpb_answers.pipeline import answer_query
from mplpb_combined.reader import PROFILES
from mplpb_work.byte_audit import integer_description, compare_bytes
from mplpb_work.local_artifacts import inspect
for package in (mplpb_answers, mplpb_combined, mplpb_work):
 assert Path(sys.prefix).resolve() in Path(package.__file__).resolve().parents, 'Run with the installed virtual environment and -I'
with tempfile.TemporaryDirectory() as folder:
 root=Path(folder);ledger=root/'ledger'
 write(ledger, doc_id='INSTALL-1',title='Archive',scope='museum opening time',body_html='<p>Name: Garden Museum</p><p>Opening time: 09:30</p>')
 result=answer_query(ledger,'What time does Garden Museum open?',profile=PROFILES['internal']).contract
 assert result['answer_supported'],result
 assert any('09:30' in c['text'] for c in result['claims'])
 withdraw(ledger,'INSTALL-1');assert not answer_query(ledger,'What time does Garden Museum open?',profile=PROFILES['internal']).contract['answer_supported']
 (root/'artifacts').mkdir();(root/'artifacts'/'result').write_bytes(b'installed exact bytes')
 assert inspect(root,'result',hashlib.sha256(b'installed exact bytes').hexdigest())['matches_expected']
 assert integer_description('10**20','100000000000000000000')['equal']
 assert not compare_bytes(b'first',b'second')['identical']
print(json.dumps({'native_install_smoke':'PASS','source_confirmation':'source_attributed_only','device_install':'NOT_RUN'}))
