"""Select public new documents by frozen publisher order and annotation layout."""
from pathlib import Path
import re
from xml.parsers import expat
from xml.etree import ElementTree as ET

ID = '{http://www.w3.org/XML/1998/namespace}id'
NUMBER = re.compile('[1-9][0-9]*')
REFERENCE = re.compile(r'(?:See )?Document ([1-9][0-9]*)\.')
NOTE = re.compile(rb'<note\b[^>]*>(.*?)</note>', re.S)
REF = re.compile(rb'<ref\b[^>]*>(.*?)</ref>', re.S)
BLOCK = re.compile(rb'<(?:note|p|figure|graphic|head|item|row|signed|dateline|opener|closer)\b')


def documents(raw):
    parser = expat.ParserCreate()
    depth = 0
    active = None
    docs = {}

    def start(tag, attrs):
        nonlocal depth, active
        depth += 1
        if tag == 'div' and attrs.get('type') == 'document' and attrs.get('xml:id'):
            assert active is None
            active = attrs['xml:id'], parser.CurrentByteIndex, depth

    def end(tag):
        nonlocal depth, active
        if active and tag == 'div' and depth == active[2]:
            ident, start, _ = active
            docs[ident] = raw[start:raw.index(b'>', parser.CurrentByteIndex) + 1]
            active = None
        depth -= 1

    parser.StartElementHandler = start
    parser.EndElementHandler = end
    parser.Parse(raw, True)
    return docs


def notes(fragment):
    rows = []
    for match in NOTE.finditer(fragment):
        enclosed = match[1]
        if BLOCK.search(enclosed):
            return ()
        try:
            node = ET.fromstring(match[0])
        except ET.ParseError:
            return ()
        number, ident = node.get('n'), node.get(ID)
        if not number or not NUMBER.fullmatch(number) or not ident:
            return ()
        children = tuple(node.iter('ref'))
        refs = tuple(REF.finditer(enclosed))
        if len(children) != len(refs):
            return ()
        printed = ' '.join(''.join(node.itertext()).split())
        target = None
        pointer = REFERENCE.fullmatch(printed)
        if pointer and len(children) == 1 and children[0].get('target') == '#d' + pointer[1]:
            target = 'd' + pointer[1]
        edges = (enclosed, *(ref[1] for ref in refs))
        wrapped = any(edge.strip() != edge for edge in edges)
        rows.append({'number': number, 'id': ident, 'target': target, 'ref_count': len(refs),
                     'wrapped': wrapped, 'display': 'Editorial note: ' + printed})
    if len({r['number'] for r in rows}) != len(rows) or len({r['id'] for r in rows}) != len(rows):
        return ()
    if fragment.count(b'<note ') != len(rows):
        return ()
    return rows


def select(source_dir):
    for path in sorted(source_dir.glob('*.xml')):
        raw = path.read_bytes()
        docs = documents(raw)
        wrapped = compact = None
        for ident, fragment in docs.items():
            group = notes(fragment)
            if not 2 <= len(group) <= 8:
                continue
            pointerless = next((r for r in group if not r['ref_count']), None)
            for row in group:
                if not row['target'] or row['target'] == ident or row['target'] not in docs:
                    continue
                if wrapped is None and row['wrapped'] and pointerless:
                    wrapped = (ident, row, pointerless)
                if compact is None and not any(r['wrapped'] for r in group) and len(group) >= 2:
                    compact = (ident, row)
            if wrapped and compact and wrapped[0] != compact[0]:
                return path, raw, wrapped, compact
    raise ValueError('No same-volume wrapped+compact pair met the selection rule')
