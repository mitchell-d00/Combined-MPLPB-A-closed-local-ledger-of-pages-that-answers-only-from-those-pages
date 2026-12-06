from hashlib import sha256
import json, shutil, sys
from pathlib import Path
from unittest.mock import patch
from test_tools import primary_book_test as book

work=Path(sys.argv[1]);work.mkdir()
edition=Path(sys.argv[2])
source=Path(__file__).resolve().parent/'source'
provenance=json.loads((source/'PROVENANCE.json').read_bytes())
revision=edition.read_text().strip()
positive='The keeper copied the ledger into a plain blue notebook'
changed='The keeper copied the ledger into a plain yellow notebook'
questions=[{'id':'exact','question':f'Which source contains the exact words "{positive}"?'},
           {'id':'altered','question':f'Which source contains the exact words "{changed}"?'}]
pins=tuple(provenance['files'][f'juniper-chapter-{i}.xhtml'] for i in (1,2))
assert all(sha256((source/f'juniper-chapter-{n}.xhtml').read_bytes()).hexdigest()==p for n,p in enumerate(pins,1))
fixture=(('juniper','Public synthetic fixture','The Juniper Register','fixture-local-not-networked',revision,pins),)
with patch.object(book,'BOOKS',fixture):
    book.generate(work/'generated','42',source)
    inputs=work/'generated/engine-inputs'
    provenance_used=book.read_json(inputs/'sources.json')
    report=book.run(inputs,questions)
for name,value in [('authored-questions',questions),('run',report),('tool-source-receipt',provenance_used)]:
    (work/(name+'.json')).write_text(json.dumps(value,indent=2)+'\n')
answers={row['id']:row['answer'] for row in report['cases']}
assert answers['exact']['answer_supported'] and not answers['altered']['answer_supported']
cites=[cite for claim in answers['exact']['claims'] for cite in claim['citations']]
c,= [c for c in cites if c['quote'].count(positive)==1]
assert c['source_id']=='BOOK-JUNIPER'
raw_path=inputs/'BOOK-JUNIPER.txt'
raw=raw_path.read_bytes()
actual=raw.decode()
assert actual.count(positive)==1 and changed not in actual
projected='\n'.join(line for line in actual.splitlines() if line)
assert projected[c['body_start']:c['body_end']]==c['quote']
assert provenance_used['sources'][0]['excerpt_sha256']==sha256(raw).hexdigest()
shutil.copyfile(raw_path,work/'selected-excerpt.txt')
bad=work/'mutated';shutil.copytree(source,bad)
with (bad/'juniper-chapter-1.xhtml').open('ab') as f: f.write(b'\n')
try:
    book.read_chapter('juniper','fixture-local-not-networked',revision,1,pins[0],bad)
except ValueError as e:
    assert 'Chapter checksum mismatch' in str(e)
    diagnostic=str(e)
else:
    raise AssertionError('Unexpected acceptance of altered source bytes')
print(json.dumps({'quote':positive,'span':[c['body_start'],c['body_end']],'source_id':c['source_id'],
                  'original_full_revision':revision,'rights':provenance['rights'],
                  'changed_quote_supported':False,'changed_source':diagnostic,'answer_key_used':False},indent=2))
