"""The History's pages as JSON."""

from __future__ import annotations

from collections.abc import Iterator
from typing import NotRequired, TypedDict

from idleonwikibot.core.extract.game_values import Json

#: A table or a row as a build's changelog page holds it.
type Entry = dict[str, Json]
#: An article an entity is drawn on: its kind and its title.
type Page = tuple[str, str]

#: A table's row lists, in the order they are drawn.
SIDES = ("new", "changed", "removed")

#: The build a page was made from.
Generated = TypedDict("Generated", {"from": str})


class Introduced(TypedDict):
    """The build that brought an article's subject; ``before`` where the oldest archived build held it already."""

    build: str
    date: NotRequired[str]
    before: NotRequired[bool]


class SourceChange(TypedDict):
    """One way of getting an item that came (``after`` alone), left (``before`` alone) or changed its terms.

    One that changed has both, each holding the terms the other has not: ``""`` where it has no others.
    """

    kind: str
    name: str
    before: NotRequired[str]
    after: NotRequired[str]


class EntryByHand(TypedDict):
    """An entry an editor added: the headings it is under, what it is about, and its old and its new value.

    One of the values may be left out: ``after`` alone is new, ``before`` alone removed.
    """

    path: list[str]
    what: str
    before: NotRequired[str]
    after: NotRequired[str]


class Listing(TypedDict):
    """An entity joining a list (``after`` alone) or leaving it (``before`` alone), in the words drawn."""

    name: str
    before: NotRequired[str]
    after: NotRequired[str]


class Build(TypedDict):
    """What one build changed: tables as its changelog page holds them, an item's sources, and editors' entries."""

    build: str
    date: NotRequired[str]
    arrived: NotRequired[bool]
    tables: list[Entry]
    sources: NotRequired[list[SourceChange]]
    listed: NotRequired[list[Listing]]
    entries: NotRequired[list[EntryByHand]]


class History(TypedDict):
    """One article's History, newest build first."""

    introduced: NotRequired[Introduced]
    builds: list[Build]
    #: The periods an item was a Limited Special, newest first: its first and last build, ``""`` where it still is.
    limited: NotRequired[list[list[str]]]


class SystemPage(TypedDict):
    _generated: Generated
    area: str
    system: str
    history: History


class EntityPage(TypedDict):
    """Every entity whose title falls in one of the 256 pages, by ``<kind>:<title>``."""

    _generated: Generated
    entities: dict[str, History]


def objects(value: Json) -> list[Entry]:
    """The objects of a list; none where the value is no list."""
    return [one for one in value if isinstance(one, dict)] if isinstance(value, list) else []


def text(entry: Entry, name: str) -> str:
    """A field that holds text, or ``""``."""
    value = entry.get(name)
    return value if isinstance(value, str) else ""


def tables(system: Entry) -> Iterator[Entry]:
    """A system's tables, its subsystems' after its own."""
    yield from objects(system.get("tables"))
    for below in objects(system.get("subsystems")):
        yield from tables(below)
