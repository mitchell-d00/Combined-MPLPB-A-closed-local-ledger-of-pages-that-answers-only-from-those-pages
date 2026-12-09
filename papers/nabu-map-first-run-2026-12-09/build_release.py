"""Build the completed paper packet after actual integration has a receipt."""
from pathlib import Path
import datetime
import hashlib
import importlib.metadata
import json
import platform
import subprocess
import sys
import zipfile

root=Path(__file__).resolve().parent
shipping=json.loads((root/'SHIPPING.json').read_text());assert shipping['fix_merged'] is True
subprocess.run([sys.executable,str(root/'render_pdf.py')],check=True)
pdf=root/'Nabu_Is_a_Map_Not_a_Courtroom_v1.1.pdf';before=pdf.read_bytes()
subprocess.run([sys.executable,str(root/'render_pdf.py')],check=True);assert pdf.read_bytes()==before,'PDF renderer is not deterministic'
fonts=Path('/usr/share/fonts/truetype/dejavu')
build={'built_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'python':platform.python_version(),'reportlab':importlib.metadata.version('reportlab'),'reproducible_pdf_metadata_epoch':'2026-12-09T00:00:00Z','pdf_sha256':hashlib.sha256(before).hexdigest(),'two_identical_renders':True,'font_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [fonts/n for n in ['DejaVuSerif.ttf','DejaVuSerif-Bold.ttf','DejaVuSerif-Italic.ttf','DejaVuSans.ttf','DejaVuSans-Bold.ttf','DejaVuSansMono.ttf']]}}
(root/'BUILD.json').write_text(json.dumps(build,indent=2)+'\n')
excluded={'manifest.json','SHA256SUMS','paper-and-evidence.zip'}
files=[p for p in sorted(root.rglob('*')) if p.is_file() and p.name not in excluded and p.suffix in {'.md','.txt','.json','.jsonl','.log','.py','.pdf','.zip'} and '__pycache__' not in p.parts]
manifest={'schema':'nabu-map-worked-example-v1','publication_date':'2026-12-09','scope':'Original cold result, guided continuation, separately frozen sandbox repair, exact-head qualification and shipping receipt.','files':{str(p.relative_to(root)):{'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in files}}
(root/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
files.append(root/'manifest.json')
(root/'SHA256SUMS').write_text(''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+str(p.relative_to(root))+'\n' for p in sorted(files)))
files.append(root/'SHA256SUMS')
subprocess.run([sys.executable,str(root/'verify.py')],check=True)
out=root/'paper-and-evidence.zip'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(files):z.write(p,p.relative_to(root))
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None
 assert set(z.namelist())=={str(p.relative_to(root)) for p in files}
 for line in z.read('SHA256SUMS').decode().splitlines():
  h,n=line.split('  ',1);assert hashlib.sha256(z.read(n)).hexdigest()==h
print(json.dumps({'packet_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'pdf_sha256':hashlib.sha256(before).hexdigest(),'members':len(files),'bytes':out.stat().st_size}))
