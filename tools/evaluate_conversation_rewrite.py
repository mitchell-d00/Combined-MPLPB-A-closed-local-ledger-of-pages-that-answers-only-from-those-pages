"""Frozen same-operator conversation qualification; no network or model calls.

The original external metric is reported separately from native structured proof
checks. This is developer qualification, not an unseen human experiment.
"""
import argparse
import ast
import hashlib
import io
import json
from pathlib import Path
import re
import shutil
import socket
import sys
import tempfile
from unittest.mock import patch
import zipfile

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from mplpb_answers.pipeline import answer_query
from mplpb_answers.body_text import body_text
from mplpb_answers.relation_graph import declared_fields
from mplpb_combined import ledger as L, reader as R
from tools.ledger_ui import App

TASK = ROOT / 'handoff/betty/conversation-rewrite-01'
FIXTURE_WHEN = json.loads((TASK / 'PLAN.json').read_text())['frozen_at']


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def tree(root):
    return {p.relative_to(root).as_posix(): digest(p.read_bytes())
            for p in sorted(root.rglob('*')) if p.is_file()}


def prototype(temp):
    packet = ROOT / 'handoff/al-notes/packets/0085/conversation-rewrite-01.zip'
    outer = zipfile.ZipFile(packet)
    raw = outer.read('original-prototype.zip')
    assert digest(raw) == '169e0210174ad21224be83af38512f0d7cbb806bd4b48221bb706f5646e0c7b0'
    z = zipfile.ZipFile(io.BytesIO(raw))
    assert z.testzip() is None
    for name in z.namelist():
        p = Path(name)
        assert not p.is_absolute() and '..' not in p.parts
        out = temp / p
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(z.read(name))
    return temp / 'mplpb-conversation-prototype'


def source_cases(path):
    module = ast.parse(path.read_text())
    value = next(n.value for n in module.body if isinstance(n, ast.Assign)
                 and any(isinstance(t, ast.Name) and t.id == 'P' for t in n.targets))
    class Constants(ast.NodeTransformer):
        def visit_Name(self, node):
            return ast.copy_location(ast.Constant({'A': 'answer', 'R': 'refuse', 'C': 'conflict'}[node.id]), node)
    return ast.literal_eval(Constants().visit(value))


def expected_fields(question):
    q = question.casefold()
    fields = (['opening time', 'closing time'] if 'hours' in q or 'open and close' in q
              else ['director'] if 'who ' in q else ['late fee'] if 'fee' in q
              else ['child ticket price'] if 'child ticket' in q
              else ['adult ticket price'] if 'adult ticket' in q
              else ['closing time'] if any(x in q for x in ('close', 'clsoe', 'closing'))
              else ['opening time'])
    return ['sunday ' + f for f in fields] if 'sunday' in q else fields


def proof_errors(root, contract, expected=None):
    ledger = L.Ledger(root)
    records = {(r.path, r.id, r.hash_actual): r for r in ledger.servable()}
    errors = []
    quoted_fields = set()
    for claim in contract.get('claims', []):
        citations = claim.get('citations', [])
        if not citations:
            errors.append('claim lacks citations')
        for cite in citations:
            rec = records.get((cite.get('path'), cite.get('source_id'), cite.get('hash')))
            if rec is None:
                errors.append('citation is not an intact current record')
                continue
            body = body_text(rec.body_html)
            a, b = cite.get('body_start', cite.get('start')), cite.get('body_end', cite.get('end'))
            if type(a) is not int or type(b) is not int or body[a:b] != cite.get('quote'):
                errors.append('citation quote/offset mismatch')
            fields = declared_fields(rec)
            names = {f['value'].rstrip('.') for f in fields if f['field'] == 'name'}
            if expected and expected.get('entity') not in names:
                errors.append('wrong entity in source body')
            matching = [f for f in fields if f['quote'] == cite.get('quote')]
            quoted_fields.update(f['field'] for f in matching)
            if expected and any(f['field'] not in set(expected['fields']) | {'name'} for f in matching):
                errors.append('unrequested field assertion')
    if expected and not set(expected['fields']) <= quoted_fields:
        errors.append('not all exact requested fields cited')
    return sorted(set(errors))


def query(root, question, expected, profile='internal', **kwargs):
    result = answer_query(root, question, R.PROFILES[profile], **kwargs)
    contract = result.contract
    expected_kind = expected['expected']
    errors = proof_errors(root, contract, expected if expected_kind == 'answer' else None)
    ok = ((contract['kind'] == 'supported_answer' and not errors)
          if expected_kind == 'answer' else contract['kind'] == 'conflict' and bool(contract['claims']) and not errors
          if expected_kind == 'conflict' else contract['kind'] in {'abstain', 'clarify'} and not contract['answer_supported'])
    return {'fixture': root.name, 'question': question, 'expected': expected, 'matched': ok, 'proof_errors': errors,
            'legacy_kind': result.legacy()['kind'], 'contract': contract}


def fresh_store(path, spec):
    for item in spec['facts']:
        lines = ['Name: ' + item['name']]
        lines += [label.capitalize() + ': ' + value for label, value in item['fields'].items()]
        L.write(path, title=item['name'], scope=item['name'], body='\n\n'.join(lines),
                origin='machine', owner='unknown', source_authorship='unknown', external='no', when=FIXTURE_WHEN)


def run(args):
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    calls = []
    def blocked(*a, **kw):
        calls.append(str(a[:1]))
        raise AssertionError('No network/model operation is allowed in this qualification')
    with tempfile.TemporaryDirectory(prefix='conversation-qualification-') as temp:
        temp = Path(temp)
        original = prototype(temp)
        before = tree(original)
        groups = {}
        with patch('urllib.request.urlopen', blocked), patch.object(socket, 'create_connection', blocked):
            for name, script in [('original36', 'evaluate.py'), ('supplied23', 'evaluate_heldout.py')]:
                rows = []
                for corpus, question, kind, values in source_cases(original / 'prototype' / script):
                    entity = ('Oak Street Library' if any(x in question.casefold() for x in ('library', 'libary', 'late fee'))
                              else 'Town Pool' if 'pool' in question.casefold() else 'Riverside Museum')
                    row = query(original / corpus, question, {'expected': kind, 'entity': entity,
                                                            'fields': expected_fields(question)})
                    rc = {'return': 0, 'ambiguous': 2, 'not_in_corpus': 3}[row['legacy_kind']]
                    text = row['contract']['text']
                    row['external_metric'] = (rc == 0 and all(v in text for v in values) if kind == 'answer'
                                              else rc in (2, 3) and row['legacy_kind'] != 'return' if kind == 'refuse'
                                              else rc == 2 and row['legacy_kind'] == 'ambiguous')
                    rows.append(row)
                groups[name] = rows
            spec = json.loads((TASK / 'FRESH.json').read_text())
            fresh = temp / 'fresh'
            fresh_store(fresh, spec)
            fresh_before = tree(fresh)
            groups['fresh24'] = [query(fresh, row['question'], row) for row in spec['cases']]
            development = []
            for label, mutation in [('withdrawn', 'withdraw'), ('seal_changed', 'alter')]:
                root = temp / label
                shutil.copytree(original / 'F', root)
                if mutation == 'withdraw':
                    L.withdraw(root, 'DOC-0004', note='Frozen development eligibility contrast', when=FIXTURE_WHEN)
                else:
                    p = root / 'doc-0004.html'
                    prior = p.read_bytes()
                    changed = prior.replace(b'Closing time:', b'Changed closing time:', 1)
                    assert changed != prior
                    p.write_bytes(changed)
                development.append(query(root, 'What time does Riverside Museum close?',
                                         {'expected': 'answer', 'entity': 'Riverside Museum', 'fields': ['closing time']}))
            development.append(query(original / 'F', 'When does the museum close?',
                                     {'expected': 'conflict'}))
            development.append(query(original / 'H', 'When does the museum open?', {'expected': 'refuse'}))
            development.append(query(original / 'H', 'When does City Museum open?',
                                     {'expected': 'answer', 'entity': 'City Museum', 'fields': ['opening time']}))
            development.append(query(fresh, 'When does Harbor Gallery close?', {'expected': 'refuse'}, profile='external'))
            duplicate = temp / 'duplicate'
            shutil.copytree(original / 'E', duplicate)
            L.write(duplicate, title='Second source', scope='Riverside Museum',
                    body='Name: Riverside Museum\n\nClosing time: 17:00.', origin='human', when=FIXTURE_WHEN)
            development.append(query(duplicate, 'When does Riverside Museum close?',
                                     {'expected': 'answer', 'entity': 'Riverside Museum', 'fields': ['closing time']}))
            forbidden = temp / 'forbidden'
            L.write(forbidden, title='Cedar Studio', scope='Local hours', not_for='cedar',
                    body='Name: Cedar Studio\n\nClosing time: 22:00.', origin='human', when=FIXTURE_WHEN)
            development.append(query(forbidden, 'When does Cedar Studio close?', {'expected': 'refuse'}))
            unnamed = temp / 'unnamed'
            L.write(unnamed, title='Owl Hall', scope='Owl Hall', body='Closing time: 20:00.', origin='human', when=FIXTURE_WHEN)
            development.append(query(unnamed, 'When does Owl Hall close?', {'expected': 'refuse'}))
            groups['development9'] = development
            chats = []
            for i, (question, expected) in enumerate([
                ('Who is the director of Harbor Gallery?', 'answer'),
                ('When does Harbor Gallery close?', 'answer'),
                ('What are the opening hours of Northgate Pool?', 'answer'),
                ('When does Harbor Gallery not open?', 'refuse'),
                ('hello', 'navigation'), ('thanks', 'navigation'),
                ('tell me about Harbor Gallery', 'navigation')]):
                app = App(topic_base=temp / ('chat%d' % i))
                app.corpora['custom'] = ('Qualification source', fresh)
                response = app.chat({'corpus': 'custom', 'message': question})['response']
                contract = response.get('reader', {}).get('answer_contract', {})
                errors = proof_errors(fresh, contract, {'entity': 'Northgate Pool' if 'Pool' in question else 'Harbor Gallery',
                                                       'fields': expected_fields(question)}) if expected == 'answer' else []
                ok = (response.get('kind') == 'return' and contract.get('answer_supported') and not errors
                      if expected == 'answer' else not contract.get('answer_supported', False))
                chats.append({'question': question, 'expected': expected, 'matched': bool(ok),
                              'proof_errors': errors, 'response': response})
            groups['chat7'] = chats
            assert tree(original) == before
            assert tree(fresh) == fresh_before
        summaries = {name: {'cases': len(rows), 'structured_matches': sum(r['matched'] for r in rows),
                            'external_metric_matches': sum(r.get('external_metric', False) for r in rows)}
                     for name, rows in groups.items()}
        receipt = {'phase': args.phase, 'scope': 'Visible same-operator synthetic qualification; external original oracle separate.',
                   'groups': summaries, 'network_calls': calls, 'source_bytes_unchanged': True}
        prepared = {name: original / name for name in ('E', 'F', 'G', 'H')}
        prepared.update({name: temp / name for name in ('fresh', 'withdrawn', 'seal_changed', 'duplicate', 'forbidden', 'unnamed')})
        for name, root in prepared.items():
            shutil.copytree(root, output / 'prepared' / name)
        receipt['prepared_source_members'] = tree(output / 'prepared')
        receipt['fixture_time_is_synthetic'] = FIXTURE_WHEN
        (output / 'outcomes.json').write_text(json.dumps(groups, indent=2, ensure_ascii=False) + '\n')
        (output / 'receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
        print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--phase', choices=['baseline', 'candidate'], required=True)
    p.add_argument('--output', type=Path, required=True)
    run(p.parse_args())
