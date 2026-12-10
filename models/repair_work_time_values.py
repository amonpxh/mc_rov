"""Cálculo de HH efectivas por tramos de trabajo."""


def effective_seconds(intervals, *, at=None):
    """Suma los tramos con fin y, si se pide una lectura en vivo, los abiertos hasta at."""
    return sum(((end or at) - start).total_seconds() for start, end in intervals if end or at)


def effective_hours(intervals):
    return effective_seconds(intervals) / 3600


def overlaps(start, end, other_start, other_end):
    return (end is None or other_start < end) and (other_end is None or start < other_end)
