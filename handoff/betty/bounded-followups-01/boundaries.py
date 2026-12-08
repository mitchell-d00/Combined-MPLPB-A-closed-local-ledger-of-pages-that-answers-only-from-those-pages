"""Adversarial local state transitions on the production HTTP route."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from exercise import fixtures, host, write
from mplpb_answers import pipeline
from mplpb_combined import ledger

FIRST = 'When does Morrow Quay open?'
SECOND = 'And on Sundays?'


def successful(post, session=None, **data):
    code, response = post('chat', {'message': FIRST, 'corpus': 'custom', **data, 'session': session})
    assert code == 200, response
    return response


def blocked(code, envelope):
    assert code == 200, envelope
    result = envelope['response']
    assert result['response_validation']['status'] == 'blocked', result
    assert result['factual_followup']['status'] == 'discarded_before_delivery', result
    assert not result['sources'] and 'reader' not in result, result


def scenario(kind):
    with TemporaryDirectory(prefix='bf-boundary-') as temp:
        root = Path(temp)
        main = fixtures(root / 'sources', 'quay')
        write(root / 'other', 'Morrow Quay', ['Opening time: 08:30.'])
        with host(root) as (app, post):
            if kind == 'browser_scope':
                no_scope = successful(post, message=SECOND, default_chat=True)
                assert no_scope['response']['factual_followup']['status'] == 'scope_required'
                session = successful(post, no_scope['session'], message='load mplpb', default_chat=True,
                                     loaded_corpora=['custom'])['session']
                qualified = successful(post, session, default_chat=True)
                assert qualified['response']['response_validation']['status'] == 'checked'
                reset = successful(post, session, message=SECOND, default_chat=True, reset_factual_context=True)
                assert reset['response']['factual_followup']['status'] == 'anchor_required'
                return [no_scope, qualified, reset]
            origin = successful(post)
            sid = origin['session']
            assert sid in app.factual_anchors
            if kind == 'restart':
                before = origin
            elif kind == 'forged_session':
                code, reply = post('chat', {'corpus': 'custom', 'session': sid + 'fake', 'message': SECOND,
                                            'context': app.factual_anchors[sid]})
                assert code == 400 and 'expired' in reply['error']
                return [origin, {'http_status': code, 'payload': reply}]
            else:
                existing = pipeline.answer_query
                matches = 0

                def mutate(*args, **kwargs):
                    nonlocal matches
                    answer = existing(*args, **kwargs)
                    if args[1].endswith('on Sundays?'):
                        matches += 1
                        # Mutate after the second native check has generated an
                        # otherwise valid proof for the original Sunday bytes.
                        if matches == 2:
                            if kind == 'source':
                                ledger.withdraw(root / 'sources', main.id, when='2026-01-03T12:00:00Z')
                            elif kind == 'anchor':
                                app.factual_anchors[sid]['subject'] = 'Barrow Hall'
                            elif kind == 'session':
                                app.sessions[sid]['profile'] = 'external'
                    return answer

                with patch.object(pipeline, 'answer_query', side_effect=mutate):
                    code, reply = post('chat', {'corpus': 'custom', 'session': sid, 'message': SECOND})
                assert matches == 2
                if kind == 'session':
                    assert code == 400 and 'session changed' in reply['error']
                    assert app.sessions[sid]['profile'] == 'external'
                else:
                    blocked(code, reply)
                return [origin, {'http_status': code, 'payload': reply}]
        with host(root) as (app, post):
            assert sid in app.sessions and not app.factual_anchors
            reply = successful(post, sid, message=SECOND)
            assert reply['response']['factual_followup']['status'] == 'anchor_required'
            return [before, reply]


def main(path):
    report = {}
    for case in ('source', 'anchor', 'session', 'restart', 'forged_session', 'browser_scope'):
        try:
            report[case] = {'results': scenario(case)}
        except (AssertionError, ValueError, OSError) as exc:
            report[case] = {'error': repr(exc)}
    Path(path).write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n')
    failures = {name: entry['error'][:200] for name, entry in report.items() if 'error' in entry}
    print(f"Boundary cases {len(report) - len(failures)}/{len(report)}")
    print(failures)
    return bool(failures)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
