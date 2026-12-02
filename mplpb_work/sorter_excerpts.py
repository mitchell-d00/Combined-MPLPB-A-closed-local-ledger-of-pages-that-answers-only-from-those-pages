"""Exact review excerpts from oversized paragraphs in a fresh sorter graph."""
from collections import defaultdict
from pathlib import Path
import re

from . import sorter

PARAGRAPH_BREAK = re.compile(r'(?:\r?\n)[ \t]*(?:\r?\n)')
EXCERPT_CHARACTERS = 1024
MAX_EXCERPTS = 256


def paragraph_ranges(text, start, end):
    # Match the physical paragraph boundaries used by Sorter V1.
    for gap in PARAGRAPH_BREAK.finditer(text, start, end):
        yield start, gap.start()
        start = gap.end()
    yield start, end


def excerpt_ranges(text, start, end):
    while start < end:
        stop = min(start + EXCERPT_CHARACTERS, end)
        if stop < end:
            # Prefer a word boundary in the latter half and retain its whitespace.
            stop = next((point for point in range(stop, start + EXCERPT_CHARACTERS // 2, -1)
                         if text[point - 1].isspace()), stop)
        yield start, stop
        start = stop


def oversized_excerpts(directory, graph):
    occurrences = defaultdict(list)
    for node in graph['nodes']:
        if node['kind'] == 'source_occurrence':
            occurrences[node['span']['source_id']].append(node['span'])
    for source in graph['sources']:
        if source['id'] not in occurrences:
            continue
        raw = sorter._read(directory, source['path'], graph['limits']['file_bytes'])
        if raw is None or sorter.sha(raw) != source['raw_sha256']:
            raise sorter.SortError('Source changed during long paragraph review')
        text = raw.decode('utf-8')
        offsets = None
        for occurrence in occurrences[source['id']]:
            for start, end in paragraph_ranges(text, occurrence['char_start'], occurrence['char_end']):
                if end - start <= graph['limits']['statement_chars'] or not text[start:end].strip():
                    continue
                if offsets is None:
                    offsets = sorter._byte_offsets(text)
                for lo, hi in excerpt_ranges(text, start, end):
                    yield {
                        'kind': 'long_paragraph_excerpt',
                        'paragraph_char_range': [start, end],
                        'span': sorter._span(source, text, offsets, lo, hi),
                        'assessment': sorter.assessment('review_excerpt'),
                    }


def add_excerpt_review(directory, graph):
    """Attach a separately hashed review to a graph just built by the sorter."""
    if 'statement_character_budget' not in graph['limits_or_exclusions']:
        return graph
    review = {
        'schema': 'mplpb-long-paragraph-review-v1',
        'graph_sha256': graph['graph_sha256'],
        'excerpt_character_limit': EXCERPT_CHARACTERS,
        'excerpt_count_limit': MAX_EXCERPTS,
        'excerpts': [],
        'limits_or_exclusions': [],
    }
    for excerpt in oversized_excerpts(Path(directory), graph):
        if len(review['excerpts']) == MAX_EXCERPTS:
            review['limits_or_exclusions'].append('excerpt_count_budget')
            break
        review['excerpts'].append(excerpt)
    review['review_sha256'] = sorter.digest(review)
    return {'graph': graph, 'long_paragraph_review': review}
