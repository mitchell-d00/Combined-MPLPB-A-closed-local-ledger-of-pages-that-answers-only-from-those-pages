"""Strict length checking on the declared Python 3.8 minimum."""
from itertools import zip_longest


def strict_zip(*iterables):
    """Yield tuples and reject unequal lengths; never silently truncate witnesses."""
    missing = object()
    for row in zip_longest(*iterables, fillvalue=missing):
        if any(value is missing for value in row):
            raise ValueError('Strict zip arguments have different lengths')
        yield row
