from pathlib import Path
from tempfile import TemporaryDirectory
import json,sys
sys.path.insert(0,str(Path.cwd()))
from mplpb_combined.ledger import write
from tools import mplpb_mcp as M
from mplpb_answers import conversation_rewrite as N
from mplpb_combined.reader import PROFILES
rows=[]
with TemporaryDirectory(prefix='profile-doc-check-') as tmp:
 root=Path(tmp);ledger=root/'ledger'
 write(ledger,doc_id='PROFILE-001',title='Alder Museum',scope='Alder Museum',body='Name: Alder Museum\n\nOpening time: 09:10.\n\nSunday opening time: 12:20.',origin='human',when='2026-12-09T00:00:00Z')
 for profile in ['internal','external']:
  app=M.ScopedApp(root/profile,[],{'notes':ledger},profile);rt=M.Runtime(app)
  ask=rt.call('mplpb_ask',{'corpus':'notes','question':'When does Alder Museum open?'})['structuredContent']
  first=rt.call('mplpb_chat',{'corpus':'notes','message':'When does Alder Museum open?'})['structuredContent']
  second=rt.call('mplpb_chat',{'corpus':'notes','session':first['session'],'message':'And on Sundays?'})['structuredContent']
  alias=rt.call('mplpb_ask',{'corpus':'notes','question':'hey, when does the museum open?'})['structuredContent']
  rows.append({'alias_supported':alias['decision']['answer_supported'],'explicit_proposal':N.propose(ledger,'When does Alder Museum open?',PROFILES[profile]),'profile':profile,'ask_supported':ask['decision']['answer_supported'],'ask_normalization':ask['decision']['answer_contract'].get('question_normalization'),'chat_first':first,'chat_followup':second})
Path(sys.argv[1] if len(sys.argv)>1 else str(Path(__file__).with_suffix('.replay.json'))).write_text(json.dumps(rows,indent=2)+'\n')
for row in rows:
 print(json.dumps({'profile':row['profile'],'ask_supported':row['ask_supported'],'alias_supported':row['alias_supported'],'body_name_proposal':row['explicit_proposal']['status'],'body_name_reason':row['explicit_proposal'].get('reason'),'ask_normalization_reason':(row['ask_normalization'] or {}).get('reason'),'first_kind':row['chat_first']['response']['kind'],'followup_kind':row['chat_followup']['response']['kind'],'followup_message':row['chat_followup']['response']['message'],'followup_meta':row['chat_followup']['response'].get('factual_followup')}))
