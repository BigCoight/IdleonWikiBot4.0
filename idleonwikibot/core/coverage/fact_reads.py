"""Where in the bundle each fact reads, found by watching its reader work.

Most facts read the whole file and declare no location, so a list of code that
"no fact reads" cannot be taken from the declarations. Instead every reader runs
over a source that notes each byte range it slices; the ranges are where the
fact took its text from.

**A short slice is a read; a long one is a search.** A reader looking for its
function slices whole bodies to match against, and one fact scanning that way
touches thousands of functions it takes nothing from. A slice longer than
:data:`LONGEST_READ` is therefore not counted. It costs a reader that takes a
long expression in one slice and parses it itself, which then reads as not
having read it; that errs towards listing data a person will find already done,
never towards hiding data nobody has read.
"""

from __future__ import annotations

import bisect
import re
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field, replace
from typing import Any, SupportsIndex

from tree_sitter import Node, Tree

from idleonwikibot.core.extract.facts import Fact, Record, read_facts
from idleonwikibot.core.extract.workers import worker_count
from idleonwikibot.facts._core.registry import all_facts

#: The longest slice counted as a read, in bytes. Long enough for the longest
#: literal a fact takes whole -- a packed table string -- and short enough to
#: leave out the bodies a reader scans.
LONGEST_READ = 4000

#: The share of a structure's literals a fact must slice, and the share of their
#: values its record must keep, to have read it. Measured on 1.22: facts that
#: read a structure keep 0.5 to 0.83 of its values; readers that only search
#: past it keep at most 0.2.
READ_SHARE = 0.5


class _Watched(bytes):
    """The bundle, noting each slice taken of it against the fact reading now."""

    reads: FactReads
    reading: str

    def __getitem__(self, index: SupportsIndex | slice) -> Any:
        if (
            isinstance(index, slice)
            and index.start is not None
            and index.stop is not None
            and 0 < index.stop - index.start <= LONGEST_READ
        ):
            self.reads.note(self.reading, index.start, index.stop)
        return bytes.__getitem__(self, index)


@dataclass
class FactReads:
    """The byte ranges each fact's reader took text from, and what it kept."""

    ranges: dict[str, list[tuple[int, int]]] = field(default_factory=dict)
    #: Every value each fact's record holds, spelt as :func:`spellings` spells
    #: a literal, by fact name.
    kept: dict[str, set[str]] = field(default_factory=dict)
    #: Facts that refused, by name, and why.
    refused: dict[str, str] = field(default_factory=dict)
    _starts: list[int] = field(default_factory=list, repr=False)
    _merged: list[tuple[int, int, str]] = field(default_factory=list, repr=False)

    def note(self, fact: str, start: int, end: int) -> None:
        self.ranges.setdefault(fact, []).append((start, end))
        self._merged = []

    def slicers(self, start: int, end: int) -> set[str]:
        """Every fact that sliced the bytes ``start:end`` whole."""
        if not self._merged:
            self._merged = sorted(
                (a, b, fact) for fact, found in self.ranges.items() for a, b in found
            )
            self._starts = [a for a, _, _ in self._merged]
        # Slices are short, so one covering `start` began at most LONGEST_READ
        # before it.
        low = bisect.bisect_left(self._starts, start - LONGEST_READ)
        high = bisect.bisect_right(self._starts, start)
        return {fact for a, b, fact in self._merged[low:high] if a <= start and end <= b}

    def reader_of(self, spans: list[tuple[int, int]], source: bytes) -> str | None:
        """The fact that read the literals at ``spans``, if one did.

        A fact reads them when it sliced at least :data:`READ_SHARE` of them
        **and** its record keeps at least that share of their values. Either
        test alone over-counts: a reader searching for its function slices
        thousands of literals and keeps none of them, and a record holding
        ``100`` holds a value half the bundle's literals share.
        """
        if not spans:
            return None
        sliced: dict[str, int] = {}
        values: set[str] = set()
        for start, end in spans:
            values |= spellings(source[start:end].decode("utf-8", "replace"))
            for fact in self.slicers(start, end):
                sliced[fact] = sliced.get(fact, 0) + 1
        best: tuple[float, str] | None = None
        for fact, count in sliced.items():
            if count < READ_SHARE * len(spans):
                continue
            share = len(values & self.kept.get(fact, set())) / len(values)
            if share >= READ_SHARE and (best is None or share > best[0]):
                best = (share, fact)
        return None if best is None else best[1]


def spellings(text: str) -> set[str]:
    """A literal's values as a record could hold them.

    A number is spelt as its float; a string as its content and as each number
    inside it, so a packed ``"5 15 25"`` matches a record holding ``15``, and a
    rule's expression text matches the literals it was written from.
    """
    found = {text.strip("\"'")}
    for number in _NUMBER.findall(text):
        found.add(repr(float(number)))
    return found


#: A number standing alone in a string: ``15`` in ``"5 15 25"``, not the ``1`` of
#: ``"Grasslands1"``.
_NUMBER = re.compile(r"(?<![\w.])-?\d+(?:\.\d+)?(?:e[+-]?\d+)?(?![\w.])")


def _kept(record: Any, into: set[str]) -> None:
    if isinstance(record, dict):
        for one in record.values():
            _kept(one, into)
    elif isinstance(record, (list, tuple)):
        for one in record:
            _kept(one, into)
    elif isinstance(record, bool):
        return
    elif isinstance(record, (int, float)):
        into.add(repr(float(record)))
    elif isinstance(record, str):
        into.update(spellings(record))


#: What one process tracing facts peaks at: its own parse and what the pass remembers.
PER_WORKER = 2_400 * 2**20


def trace_facts(
    tree: Tree, source: bytes, facts: tuple[Fact[Any], ...] | None = None, workers: int | None = 1
) -> FactReads:
    """Run every fact's reader over ``source``, noting what each one slices.

    One pass per process, so the readers share the queries the facts pass
    shares. With ``workers`` other than ``1`` the facts are shared among
    processes, every ``count``-th to one, each parsing the bundle itself.
    """
    chosen = all_facts() if facts is None else facts
    count = 1 if len(chosen) < 8 else worker_count(PER_WORKER, len(chosen), workers)
    if count > 1:
        reads = FactReads()
        with ProcessPoolExecutor(count - 1) as pool:
            jobs = [pool.submit(_trace_share, source, [one.name for one in chosen[at::count]]) for at in range(1, count)]
            parts = [_trace(tree, source, chosen[::count]), *(job.result() for job in jobs)]
        for part in parts:
            reads.ranges.update(part.ranges)
            reads.kept.update(part.kept)
            reads.refused.update(part.refused)
        return reads
    return _trace(tree, source, chosen)


def _trace_share(source: bytes, names: list[str]) -> FactReads:
    """Trace the facts named on a parse of this process's own. Run in a worker."""
    from idleonwikibot.core.extract.locate import parse
    from idleonwikibot.facts._core.registry import fact_named

    return _trace(parse(source), source, tuple(fact_named(name) for name in names))


def _trace(tree: Tree, source: bytes, chosen: tuple[Fact[Any], ...]) -> FactReads:
    reads = FactReads()
    watched = _Watched(source)
    watched.reads = reads
    watched.reading = ""

    def attributed(fact: Fact[Any]) -> Fact[Any]:
        def read(node: Node, given: bytes) -> Record:
            watched.reading = fact.name
            try:
                return fact.read(node, given)
            finally:
                watched.reading = ""

        return replace(fact, read=read)

    records, reads.refused = read_facts(tree, watched, tuple(attributed(one) for one in chosen))
    for name, record in records.items():
        _kept(record, reads.kept.setdefault(name, set()))
    return reads
