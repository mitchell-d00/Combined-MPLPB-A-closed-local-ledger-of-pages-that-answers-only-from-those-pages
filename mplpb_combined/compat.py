"""Strict length checking on the declared Python 3.8 minimum."""


def strict_zip(*iterables):
    """Yield tuples and reject unequal lengths; never silently truncate witnesses."""
    iterators = tuple(iter(value) for value in iterables)
    if not iterators:
        return
    missing = object()
    while True:
        row = []
        for iterator in iterators:
            try:
                row.append(next(iterator))
            except StopIteration:
                if row or any(next(other, missing) is not missing for other in iterators[1:]):
                    raise ValueError('Strict zip arguments have different lengths')
                return
        yield tuple(row)


def path_is_relative_to(path, *other):
    """Python 3.9 Path predicate, preserving lexical containment and errors."""
    try:
        path.relative_to(*other)
    except ValueError:
        return False
    return True


def install_path_compatibility():
    """Supply the missing stdlib method on 3.8; never replace an existing one.

    Frozen acquisition/evaluation files keep their exact original bytes. The
    compatibility layer is part of the separately pinned native runtime.
    """
    from pathlib import Path
    if not hasattr(Path, 'is_relative_to'):
        Path.is_relative_to = path_is_relative_to
