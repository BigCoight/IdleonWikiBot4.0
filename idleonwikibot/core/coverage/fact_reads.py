"""Where in the bundle each fact reads, found by watching its reader work.

Most facts read the whole file and declare no location, so a list of code that
"no fact reads" cannot be taken from the declarations. Instead every reader runs
over a source that notes each byte range it slices; the ranges are where the
fact took its text from.

The slices are noted as the facts pass reads (:mod:`core.extract.watched_source`,
which says what counts as a read) and kept with each fact's answer, so a build
whose facts are read is traced without reading them again.
"""

from __future__ import annotations

import bisect
import re
from dataclasses import dataclass, field
from typing import Any

from tree_sitter import Tree

from idleonwikibot.core.extract.facts import Fact
from idleonwikibot.core.extract.facts_pass import answers_for
from idleonwikibot.core.extract.watched_source import LONGEST_READ
from idleonwikibot.facts._core.registry import all_facts

#: The share of a structure's literals a fact must slice, and the share of their
#: values its record must keep, to have read it. Measured on 1.22: facts that
#: read a structure keep 0.5 to 0.83 of its values; readers that only search
#: past it keep at most 0.2.
READ_SHARE = 0.5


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


def trace_facts(
    source: bytes, facts: tuple[Fact[Any], ...] | None = None, workers: int | None = 1, tree: Tree | None = None
) -> FactReads:
    """What every fact's reader slices of ``source``: kept from the facts pass, and read now for a fact it
    did not read (:func:`core.extract.facts_pass.answers_for`).

    Args:
        facts: The facts to trace; every fact by default.
        workers: Processes reading the facts nothing is kept for.
        tree: The bundle's tree, where it is parsed already.
    """
    found = answers_for(tree, source, all_facts() if facts is None else facts, workers)
    reads = FactReads(ranges={name: [*spans] for name, spans in found.spans.items() if spans}, refused=dict(found.refused))
    for name, record in found.records.items():
        _kept(record, reads.kept.setdefault(name, set()))
    return reads
