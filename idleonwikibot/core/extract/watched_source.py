"""A bundle that notes which of its bytes each fact's reader took, as the reader works.

**A short slice is a read; a long one is a search.** A reader looking for its
function slices whole bodies to match against, and one fact scanning that way
touches thousands of functions it takes nothing from. A slice longer than
:data:`LONGEST_READ` is therefore not counted. It costs a reader that takes a
long expression in one slice and parses it itself, which then reads as not
having read it; that errs towards listing data a person will find already done,
never towards hiding data nobody has read.
"""

from __future__ import annotations

from collections.abc import Generator
from contextlib import contextmanager
from typing import SupportsIndex, overload

from idleonwikibot.overrides.constants import bot_parameter

#: The longest slice counted as a read, in bytes. Long enough for the longest
#: literal a fact takes whole -- a packed table string -- and short enough to
#: leave out the bodies a reader scans.
LONGEST_READ = bot_parameter(4000, why="past this a read is a scan of the bundle, not of a fact's own code")

#: A slice, as ``(start, end)`` bytes of the bundle.
type Span = tuple[int, int]

type _Slice = slice[SupportsIndex | None, SupportsIndex | None, SupportsIndex | None]


class WatchedSource(bytes):
    """The bundle, noting each slice taken of it while a reader is :meth:`watched`."""

    _noted: set[Span] | None = None

    @overload
    def __getitem__(self, index: SupportsIndex) -> int: ...
    @overload
    def __getitem__(self, index: _Slice) -> bytes: ...
    def __getitem__(self, index: SupportsIndex | _Slice) -> int | bytes:
        # A byte at a time is the common ask, and the protocol check costs more than the read.
        if isinstance(index, (int, SupportsIndex)):
            return bytes.__getitem__(self, index)
        if self._noted is not None and index.start is not None and index.stop is not None:
            start, stop = index.start.__index__(), index.stop.__index__()
            if 0 < stop - start <= LONGEST_READ:
                self._noted.add((start, stop))
        return bytes.__getitem__(self, index)

    @contextmanager
    def watched(self, into: set[Span]) -> Generator[None]:
        """Note the slices taken inside the block into ``into``."""
        self._noted = into
        try:
            yield
        finally:
            self._noted = None
