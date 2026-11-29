"""Project archive OCR by physical scan leaf, retaining edition/page mappings."""
from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from xml.etree import ElementTree as ET

VERSIONS = {
    'bible': {'id':'ASV1901', 'item':'holybiblecontainnt00newy',
        'edition':'The Holy Bible, Standard American Edition of the Revised Version, Thomas Nelson, 1901',
        'translator_editor':'American Revision Committee', 'printed_edition_year':1901,
        'rights':'Public domain in the United States by publication date. Internet Archive scan and OCR carry no access restriction in its item metadata.',
        'role':'Biblical translation; OCR reading order preserves provider lines, including apparatus.'},
    'quran': {'id':'SALE1764V2', 'item':'in.ernet.dli.2015.218049',
        'edition':'The Koran, or Alcoran of Mohammed, volume II, London: L. Hawes et al., 1764',
        'translator_editor':'George Sale', 'printed_edition_year':1764,
        'rights':'Public-domain English translation and 1764 edition in the United States. Digitized for Digital Library of India from Salar Jung Museum; archive files openly downloadable.',
        'role':'Quran translation and printed explanatory notes. No speaker identity follows from the wrapper.'},
    'sbe': {'id':'SBE1881X', 'item':'wg910',
        'edition':'Sacred Books of the East X, Oxford: Clarendon Press, 1881',
        'translator_editor':'F. Max Müller (editor and Dhammapada translator); V. Fausbøll (Sutta-Nipata translator)',
        'printed_edition_year':1881,
        'rights':'Public-domain English translations and 1881 edition in the United States by publication date. Archive files openly downloadable.',
        'role':'Printed translation and its apparatus; both works retain separate part labels.'},
}
MARKS={'bible':(11,12),'quran':(3,), 'sbe':(5,7,163)}
SCHEDULE=('ASV','ASV','SALE','ASV','DHAMMA','ASV','SUTTA','ASV')


def digest(text):
    return sha256(text.encode()).hexdigest()


def project(root):
    candidates={key:[] for key in set(SCHEDULE)}
    records={}
    stats={}
    for name,edition in VERSIONS.items():
        mapper=ET.parse(root/f'{name}-scandata.xml').findall('.//page')
        scan={int(row.get('leafNum')):row for row in mapper}
        seen=set()
        stats[name]=info={'scanned_leaves':len(scan),'counts':Counter(),'title_page_ocr':{}}
        for _,node in ET.iterparse(root/f'{name}-djvu.xml',events=['end']):
            if node.tag!='OBJECT':
                continue
            leaf=int(re.search(r'_(\d+)\.djvu$',node.get('usemap'))[1])
            assert leaf in scan and leaf not in seen
            seen.add(leaf)
            row=scan[leaf]
            lines=[]
            for line in node.iter('LINE'):
                value=' '.join(' '.join(word.text or '' for word in line.iter('WORD')).split())
                if value:lines.append(value)
            node.clear()
            text='\n'.join(lines)
            if leaf in MARKS[name]:
                info['title_page_ocr'][leaf]=text[:1800]
            number=row.findtext('pageNumber','')
            if row.findtext('pageType')!='Normal' or row.findtext('addToAccessFormats')!='true':
                info['counts']['excluded_scan_leaf_type']+=1
                continue
            if not number.isascii() or not number.isdecimal():
                info['counts']['no_arabic_print_label']+=1
                continue
            if len(text)<100:
                info['counts']['too_little_ocr']+=1
                continue
            if name=='bible':
                kind='ASV'
                part='Old Testament' if leaf<955 else 'New Testament'
            elif name=='quran':
                kind,part='SALE','Quran volume II'
            elif 59<=leaf<=151:
                kind,part='DHAMMA','Dhammapada, part I'
            elif 175<=leaf<=397:
                kind,part='SUTTA','Sutta-Nipata, part II'
            else:
                info['counts']['outside_work_ranges']+=1
                continue
            ident=f'PTH-{kind}-{leaf:04d}'
            candidates[kind].append((leaf,ident,part))
            records[ident]={
                'id':ident,'text':text,'projected_text_sha256':digest(text),
                'original_path':f"{edition['id']} · {part} · printed page {number} · scan leaf {leaf}",
                'edition':edition['id'],'work':kind,'part':part,'printed_page_label':number,'scan_leaf':leaf,
                'scan_page_url':f"https://archive.org/details/{edition['item']}/page/n{leaf}/mode/1up",
                'ocr_object':f'{name}-djvu.xml','scan_map':f'{name}-scandata.xml',
                'characters':len(text),'line_count':len(lines),'ocr_leading_lines':lines[:2],
            }
            info['counts']['eligible_projected']+=1
        info['ocr_objects']=len(seen)
        info['counts']['scan_leaves_without_ocr_object']=len(set(scan)-seen)
    for kind,values in candidates.items():
        values.sort(key=lambda row:(kind=='ASV' and row[2]!='New Testament',row[0]))
    counts=Counter()
    text_pins=set()
    imported=[]
    while len(imported)<983:
        before=len(imported)
        for kind in SCHEDULE:
            rows=candidates[kind]
            while counts[kind]<len(rows):
                leaf,ident,_=rows[counts[kind]]
                counts[kind]+=1
                candidate=records[ident]
                pin=candidate['projected_text_sha256']
                if pin in text_pins:
                    stats['bible' if kind=='ASV' else 'quran' if kind=='SALE' else 'sbe']['counts']['exact_projected_duplicate']+=1
                    continue
                text_pins.add(pin)
                imported.append(candidate)
                break
            if len(imported)==983:break
        if len(imported)==before:break
    return imported,stats


if __name__=='__main__':
    root,output=map(Path,sys.argv[1:])
    rows,stats=project(root)
    output.mkdir(exist_ok=True)
    with (output/'religious-pages.json.gz').open('xb') as raw,gzip.GzipFile(filename='',mode='wb',fileobj=raw,mtime=0) as archive:
        archive.write((json.dumps({'sources':rows},ensure_ascii=False,separators=(',',':'))+'\n').encode())
    result={'projection':'IA OCR WORDs joined with space within LINE. Preserve LINE and scan leaf boundaries; no OCR correction.',
            'source_order':'ASV New Testament leaves then Old Testament; other sources ascending leaf. Cycle '+', '.join(SCHEDULE)+'. Skip exhausted sources and exact OCR-text duplicates.',
            'editions':VERSIONS,'scan_counts':stats,'tiers':{}}
    for tier in (17,100,500,1000):
        shown=rows[:tier-17]
        result['tiers'][tier]={'printed_pages':len(shown)+17,
                             'records':len(shown)+7,'by_work':dict(Counter(r['work'] for r in shown)),
                             'added_chars':sum(len(r['text']) for r in shown)}
    (output/'editions-and-tiers.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    print(result['tiers'])
