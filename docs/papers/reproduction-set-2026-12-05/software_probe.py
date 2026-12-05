"""New synthetic code demonstration; not the paper's original 7,773 probe."""
import json
from pathlib import Path
import tempfile
from mplpb_work import sorter, sorter_excerpts

with tempfile.TemporaryDirectory() as directory:
    root = Path(directory)
    raw = b'x' * 8001
    (root / 'synthetic.txt').write_bytes(raw)
    graph = sorter.sort_directory(root)
    assert 'statement_character_budget' in graph['limits_or_exclusions']
    review = sorter_excerpts.add_excerpt_review(root, graph)
    assert review['graph'] == graph
    spans = review['long_paragraph_review']['excerpts']
    assert ''.join(row['span']['text'] for row in spans).encode() == raw
    cursor = 0
    for row in spans:
        span = row['span']
        assert span['byte_start'] == cursor
        assert raw[cursor:span['byte_end']].decode() == span['text']
        assert not row['assessment']['answer_supported']
        cursor = span['byte_end']
    assert cursor == 8001
    assert (root / 'synthetic.txt').read_bytes() == raw
    print(json.dumps({'new_synthetic_bytes': 8001, 'recovered_bytes': cursor,
                      'original_source_changed': False, 'native_graph_changed': review['graph'] != graph,
                      'scope': 'New unsplit ASCII fixture at pinned PR189 code; not original paper input, private-corpus rerun or new model study.'}))
