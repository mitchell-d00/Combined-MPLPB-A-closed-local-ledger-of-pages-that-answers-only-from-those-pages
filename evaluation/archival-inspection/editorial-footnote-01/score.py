"""Score the sealed locator witnesses separately from native answer support."""
import argparse
import json
from pathlib import Path
import re


def read(path):
    return json.loads(path.read_bytes())


def grade(row, run, key, locator):
    source = key['source']
    note, = (item for item in key['notes'] if item['n'] == locator)
    target_ref, = note['original_references']
    target = target_ref['target'][1:]
    start, end = note['canonical_characters']
    body = run['records'][source]['body']
    quote_survives = body[start:end] == note['canonical_text']
    marker_survives = (note['xml_id'] in body or bool(re.search(
        rf'^Editorial note (?:number )?{re.escape(locator)}[:. ]', body, re.M)))
    covering_units = [unit for unit in run['annotations']['units']
                      if unit['body_start'] <= start < unit['body_end']
                      or start <= unit['body_start'] < end]
    applicable_maps = [unit['original_byte_mapping'] for unit in covering_units
                       if unit['original_byte_mapping'] is not None]
    native_pointer_indexed = any(ident == source and lo <= start and end <= hi
                                 for ident, lo, hi in run['indexed_spans'])
    heading_spans = {ident: tuple(key['canonical_headings'][ident][:2]) for ident in (source, target)}
    answer = row.get('answer', {})
    claims = answer.get('claims', [])
    supported = False
    if answer.get('kind') == 'supported_answer' and row['exact_citations'] and len(claims) == 1:
        claim, = claims
        prop = claim['proposition']
        spans = [(c['source_id'], c['body_start'], c['body_end']) for c in claim['citations']]
        supported = (
            prop.get('relation') == 'publisher_editorial_reference'
            and prop.get('reference_attribution') == 'publication_editors'
            and prop.get('reference_source_id') == source and prop.get('target_source_id') == target
            and spans == [(source, *heading_spans[source]), (source, start, end),
                          (target, *heading_spans[target])]
            and (marker_survives or bool(applicable_maps))
        )
    return {
        'note': locator, 'target': target, 'projected_pointer_exact': quote_survives,
        'eligible_source_and_target': {source, target} <= set(run['eligible_ids']),
        'pointer_in_index': native_pointer_indexed,
        'target_heading_in_index': any(ident == target and lo <= heading_spans[target][0]
                                       and heading_spans[target][1] <= hi
                                       for ident, lo, hi in run['indexed_spans']),
        'marker_in_native_body': marker_survives, 'applicable_unit_mappings': applicable_maps,
        'covering_unit_layers': [unit['documentary_layer'] for unit in covering_units],
        'kind': answer.get('kind'), 'strict_stop': answer.get('diagnostic', {}).get('code'),
        'exact_selected_note_answer': supported, 'claims': len(claims),
        'unsupported_claims': 0 if supported else len(claims),
        'ranking_calls': len(row['trace']['ranking']),
        'native_proposals': row['trace']['native_proposals'],
        'execution_failure': row.get('execution_failure'),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('key', type=Path)
    parser.add_argument('returns', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    key, run = read(args.key), read(args.returns)
    assert [row['id'] for row in run['cases']] == ['EF01-N2', 'EF01-N3']
    report = {row['id']: grade(row, run, key, locator)
              for row, locator in zip(run['cases'], ('2', '3'), strict=True)}
    with args.output.open('x', encoding='utf8') as out:
        json.dump(report, out, indent=2)
        out.write('\n')


if __name__ == '__main__':
    main()
