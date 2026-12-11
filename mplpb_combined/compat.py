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
