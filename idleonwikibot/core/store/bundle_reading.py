"""What the picture commands read out of a bundle: worked out once per bundle in a process.

Each picture export (the NPCs, every scenery actor, the player's gear, the coins) asks the same bundle for its asset
layout, its resource table and the facts that say how its frames play. Each of those reads the whole bundle, so the
last bundle's answers are held; an answer is a function of the bytes it is asked of, and nothing here changes one.
"""

from __future__ import annotations

from collections.abc import Callable

from pydantic import BaseModel

from idleonwikibot.core.extract.facts import Fact, Record, read_facts
from idleonwikibot.core.extract.kept_facts import KeptFacts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.manifest import Asset, read_manifest
from idleonwikibot.core.extract.mbs_resources import Catalogue, read_catalogue
from idleonwikibot.core.extract.mbs_types import Typedefs, read_typedefs


class _Last[T]:
    """The answer to the last question asked."""

    def __init__(self) -> None:
        self._held: tuple[tuple[bytes | str, ...], T] | None = None

    def of(self, asked: tuple[bytes | str, ...], work: Callable[[], T]) -> T:
        if self._held is None or self._held[0] != asked:
            self._held = asked, work()
        return self._held[1]


_LAYOUT: _Last[list[Asset]] = _Last()
_TYPES: _Last[Typedefs] = _Last()
_CATALOGUE: _Last[Catalogue] = _Last()
_FACTS: dict[str, _Last[tuple[Record | None, str]]] = {}


def layout(source: bytes) -> list[Asset]:
    """The bundle's asset manifest."""
    return _LAYOUT.of((source,), lambda: read_manifest(source))


def types_of(source: bytes) -> Typedefs:
    """Every ``.mbs`` type the bundle declares."""
    return _TYPES.of((source,), lambda: read_typedefs(parse(source)))


def catalogue_of(source: bytes, packed: bytes) -> Catalogue:
    """The resource table ``packed`` holds, read with the bundle's own types."""
    return _CATALOGUE.of((source, packed), lambda: read_catalogue(packed, types_of(source)))


def fact_of(source: bytes, fact: Fact[BaseModel]) -> tuple[Record | None, str]:
    """One fact's record, or None and why the code refused it: as the facts pass kept it, else read now."""

    def read() -> tuple[Record | None, str]:
        kept = KeptFacts(source).answers([fact])
        records, refused = kept.records, kept.refused
        if fact.name not in records and fact.name not in refused:
            records, refused = read_facts(parse(source), source, (fact,))
        return records.get(fact.name), refused.get(fact.name, "not read")

    return _FACTS.setdefault(fact.name, _Last()).of((source,), read)
