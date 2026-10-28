"""A page that cannot be built because the build lacks a code fact or rule it needs."""

from __future__ import annotations


class FactMissing(LookupError):
    """A page cannot be built because a code fact (or a rule) it needs is missing from the build.

    The page is refused and named, and every other page still builds; nothing is built
    from a missing fact, and the message says which one and how to read it.
    """


def needs[T](value: T | None, what: str) -> T:
    """``value``, or ``FactMissing`` naming ``what`` when the build holds none (None or an empty list).

    Raises:
        FactMissing: Naming the fact. Never ``assert``: a missing fact skips its own pages only.
    """
    if value is None or (isinstance(value, (list, tuple, dict, set)) and not value):
        raise FactMissing(f"{what} is missing from this build: run extract --facts-only")
    return value
