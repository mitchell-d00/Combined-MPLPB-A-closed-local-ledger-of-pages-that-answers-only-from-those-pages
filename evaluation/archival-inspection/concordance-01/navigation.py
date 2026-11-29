"""Lab-only ordering hints derived from exact eligible source lines."""
from dataclasses import dataclass, replace
from hashlib import sha256
import re
from time import perf_counter

from mplpb_answers import documentary_reference_index as flat


_PATTERNS = (
    ('identifier', re.compile(r'^Archive identifier: ([A-Z0-9-]+)$', re.M)),
    ('reference', re.compile(r'^See archive record ([A-Z0-9-]+)\.$', re.M)),
    ('terms', re.compile(r'^Index terms: ([A-Za-z][A-Za-z0-9 ,\-]{0,250})$', re.M)),
)
_MAX_CHUNKS = 3
_MAX_READ = 63_000
_MAX_ENTRIES = 8192


@dataclass(frozen=True)
class Entry:
    kind: str
    identity: tuple
    chunk: str
    start: int
    end: int
    quote: str
    keys: tuple


@dataclass(frozen=True)
class Appendix:
    binding: tuple
    directory_seal: tuple
    complete: bool
    projected: int
    entries: tuple


def build(index, directory):
    binding = flat._binding(index)
    entries = []
    projected = 0
    if not directory.complete or directory.binding != binding:
        return Appendix(binding, directory.expected_chunks, False, projected, ())
    by_key = {flat._identity(record): record for record in index.records}
    for chunk in directory.chunks:
        for member in chunk.members:
            body = flat.body_text(by_key[member.identity].body_html)
            projected += len(body)
            if (projected > flat._MAX_CANONICAL
                    or sha256(body.encode()).hexdigest() != member.projection_sha256):
                return Appendix(binding,directory.expected_chunks,False,projected,())
            for kind,pattern in _PATTERNS:
                for found in pattern.finditer(body):
                    if len(entries) == _MAX_ENTRIES:
                        return Appendix(binding,directory.expected_chunks,False,projected,())
                    keys = tuple(term.strip().casefold() for term in found[1].split(','))
                    entries.append(Entry(kind,member.identity,chunk.identity,
                                         found.start(),found.end(),found[0],keys))
    return Appendix(binding,directory.expected_chunks,True,projected,tuple(entries))


def _ranking(appendix, chunks, seed):
    initial = [row for row in appendix.entries if row.identity[1]==seed]
    known_ids = {key for row in initial if row.kind=='reference' for key in row.keys}
    known_terms = {key for row in initial if row.kind=='terms' for key in row.keys}
    matches = {}
    for row in appendix.entries:
        if row.identity[1]==seed:
            continue
        if row.kind=='identifier':
            value = (int(bool(known_ids.intersection(row.keys))),0)
        elif row.kind=='terms':
            value = (0,len(known_terms.intersection(row.keys)))
        else:
            continue
        if value != (0,0):
            old = matches.get(row.chunk,(0,0))
            matches[row.chunk] = tuple(max(a,b) for a,b in zip(value,old,strict=True))
    ranked = sorted(chunks,key=lambda chunk: matches.get(chunk.identity,(0,0)),reverse=True)
    return ranked, matches


def navigate(index, directory, appendix, seed, hints):
    state = dict(status='current', eligibility=[], reads=[], read_characters=0,
                 explicit_hints=0, possible_idea_hints=0, placed_hints=[])
    actual_seal = tuple((chunk.identity,chunk.digest) for chunk in directory.chunks)
    if (flat._binding(index) != appendix.binding or not appendix.complete or not directory.complete
            or directory.binding != appendix.binding or appendix.directory_seal != actual_seal
            or directory.expected_chunks != actual_seal
            or not all(chunk.complete for chunk in directory.chunks)):
        return {**state,'status':'index_coverage'}
    by_key = {flat._identity(row): row for row in index.records}
    all_members = [member for chunk in directory.chunks for member in chunk.members]
    if tuple(member.identity for member in all_members) != tuple(by_key):
        return {**state,'status':'index_coverage'}
    state['eligibility'] = [
        dict(path=m.identity[0],id=m.identity[1],revision=m.identity[2],projected_sha256=m.projection_sha256)
        for m in all_members
    ]
    source_chunk = next((chunk for chunk in directory.chunks
                         if any(member.identity[1]==seed for member in chunk.members)),None)
    if source_chunk is None:
        return {**state,'status':'seed_unavailable'}
    tail = [chunk for chunk in directory.chunks if chunk is not source_chunk]
    matches = {}
    if hints:
        tail,matches = _ranking(appendix,tail,seed)
    for chunk in (source_chunk,*tail):
        if len(state['reads']) >= _MAX_CHUNKS:
            break
        size = sum(item.characters for item in chunk.members)
        if state['read_characters']+size > _MAX_READ:
            break
        read = []
        for member in chunk.members:
            path,ident,revision = member.identity
            body = flat.body_text(by_key[member.identity].body_html)
            if sha256(body.encode()).hexdigest()!=member.projection_sha256:
                return {**state,'status':'index_coverage'}
            read.append(dict(id=ident,path=path,revision=revision,body=body))
        state['read_characters']+=size
        state['reads'].append(dict(id=chunk.identity,members=read))
        explicit,theme=matches.get(chunk.identity,(0,0))
        if explicit or theme:
            state['placed_hints'].append(dict(chunk=chunk.identity,explicit=bool(explicit),term_overlap=theme))
        state['explicit_hints']+=explicit
        state['possible_idea_hints']+=bool(theme)
    return state


def directory_observer(_chunks, original, seed, hints):
    def assemble(index):
        directory=original(index)
        started=perf_counter()
        appendix=build(index,directory)
        build_s=perf_counter()-started
        started=perf_counter()
        visit=navigate(index,directory,appendix,seed,hints)
        elapsed=perf_counter()-started
        counts={**directory.counts,
                'advisory_status':visit['status'],'explicit_hints':visit['explicit_hints'],
                'idea_hints':visit['possible_idea_hints'],'advisory_read_count':len(visit['reads']),
                'advisory_read_characters':visit['read_characters'],'appendix_build_s':build_s,
                'advisory_navigation_s':elapsed}
        return replace(directory,counts=counts)
    return assemble


def advisory_builder(chunks, seed, hints):
    observe=directory_observer(chunks,chunks.build,seed,hints)
    def census(index, _predicate):
        return chunks.resolve(index,observe(index))
    return census
