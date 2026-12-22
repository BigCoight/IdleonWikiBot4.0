"""Where every repository and subject sits: area -> system -> subsystem.

One taxonomy serves every reader that groups by what a thing is part of: the
export's folders, the bonus lists' system names and families, and the
changelog's areas. A repository declares only its system (and subsystem):
``place = Place("Sneaking")``. Which area a system belongs to, and in what
order areas and systems are shown, is ``overrides/layout/places.toml``, so
moving a system to another world is one line there.

- **Areas** are the worlds (``World 1`` ... ``World 7``, each titled with the
  wiki's page name for it) and the cross-world areas (Items, Cards, Talents,
  ...). A system sits in the world the game opens it in; an area of its own is
  for a system no world opens.
- **A subsystem** is a named sub-screen of a system (The Caverns -> The Bell).
  A repository with none sits at its system.
- **Plumbing** is what a player does not do: the project's own indexes and the
  server repositories are the area ``Plumbing``; a system's own fill or order
  table stays in its system with ``plumbing=True``. The changelog publishes
  neither.
- **A subject** declares its place on its class (``place = Place("Construction")``),
  or ``Place(ALL_SYSTEMS)`` for a page about many systems; a page built by a
  function declares ``PLACE`` in its module. A test checks each page reads a
  repository of the system it declares.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass
from functools import cache
from typing import TYPE_CHECKING

from idleonwikibot.models.overrides.layout.places import PlacesFile
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.read_inputs import REGISTRY
from idleonwikibot.repos._core.reads import note_input

if TYPE_CHECKING:
    from idleonwikibot.repos._core.base import AnyRepository

#: Where a subject reading many systems is filed.
ALL_SYSTEMS = "All systems"


@dataclass(frozen=True)
class Place:
    """A repository's system, its subsystem if it has one, and whether it is plumbing."""

    system: str
    subsystem: str = ""
    plumbing: bool = False

    @classmethod
    def named(cls, text: str) -> Place:
        """The place ``Sneaking`` or ``The Caverns / The Bell`` names."""
        system, _, subsystem = (part.strip() for part in text.partition("/"))
        return cls(system, subsystem)

    def spelled(self) -> str:
        """The place as its declaration writes it: ``Place("The Caverns", "The Bell")``."""
        return f'Place("{self.system}", "{self.subsystem}")' if self.subsystem else f'Place("{self.system}")'


@dataclass(frozen=True)
class Area:
    """One area of the taxonomy, as ``places.toml`` lists it."""

    name: str
    #: The wiki's page name for a world (``Blunder Hills``); the name otherwise.
    title: str
    #: Its systems in order, each with its subsystems in order.
    systems: dict[str, tuple[str, ...]]
    #: An area of shared lookups (Items, NPCs): a subject reading one is not
    #: filed under it while it reads a system of its own.
    shared: bool = False
    #: The heading the bonus lists group its systems under; its name by default.
    family: str = ""


@dataclass(frozen=True)
class Placed:
    """A place resolved against the taxonomy."""

    area: Area
    system: str
    subsystem: str = ""
    plumbing: bool = False

    @property
    def parts(self) -> tuple[str, ...]:
        """``("World 5", "The Caverns", "The Bell")``, the subsystem only if set."""
        return (self.area.name, self.system, *((self.subsystem,) if self.subsystem else ()))

    @property
    def folder(self) -> str:
        """The export folder: ``World 5/The Caverns/The Bell``. A system named as
        its area is the area's own folder: ``Items``, not ``Items/Items``."""
        parts = self.parts
        if len(parts) == 2 and parts[0] == parts[1]:
            parts = parts[:1]
        return "/".join(parts)

    @property
    def name(self) -> str:
        """The deepest name: the subsystem, or the system."""
        return self.subsystem or self.system

    @property
    def gameplay(self) -> bool:
        """Whether a player does it: neither in ``Plumbing`` nor marked plumbing."""
        return not (self.plumbing or self.area.name == "Plumbing")


class PlaceError(ValueError):
    """A repository with no place, or a place the taxonomy does not list."""


@cache
def snake(name: str) -> str:
    """``The Caverns`` -> ``the_caverns``."""
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


def folder_path(folder: str) -> str:
    """A place's export folder as a package path: ``World 5/The Caverns`` -> ``world_5/the_caverns``."""
    return "/".join(snake(part) for part in folder.split("/"))


def areas() -> tuple[Area, ...]:
    """``places.toml``'s areas, in order."""
    return tuple(
        Area(
            name=one.name,
            title=one.title or one.name,
            systems={system: tuple(one.subsystems.get(system, ())) for system in one.systems},
            shared=one.shared,
            family=one.family or one.name,
        )
        for one in override_file(PlacesFile).area
    )


@cache
def _area_of() -> dict[str, Area]:
    """System -> its area. A system listed in two areas is an error."""
    found: dict[str, Area] = {}
    for area in areas():
        for system in area.systems:
            if system in found:
                raise PlaceError(f"{system!r} is listed under {found[system].name} and {area.name}")
            found[system] = area
    return found


def area(name: str) -> Area:
    """One area by its name (``World 7``)."""
    for one in areas():
        if one.name == name:
            return one
    raise PlaceError(f"no area {name!r} in places.toml")


def world_names() -> tuple[str, ...]:
    """The worlds' names in order: ``Blunder Hills`` ... (the wiki's page titles)."""
    return tuple(one.title for one in areas() if one.name.startswith("World "))


def named_openings() -> dict[str, str]:
    """``[opened_by]``: system -> the map station whose screen opens it, where that station is
    named otherwise (the Resource Fund opens from ``Stamps``)."""
    return dict(override_file(PlacesFile).opened_by)


def opening_station(system: str) -> str:
    """The name of the map station whose screen opens ``system``: its ``[opened_by]`` entry,
    else the system's own name (the station ``Hat Rack`` opens the Hat Rack)."""
    return named_openings().get(system, system)


def resolve(place: Place) -> Placed:
    """``place`` against the taxonomy.

    Raises:
        PlaceError: If its system or subsystem is not listed.
    """
    found = _area_of().get(place.system)
    if found is None:
        raise PlaceError(f"system {place.system!r} is in no area of places.toml")
    if place.subsystem and place.subsystem not in found.systems[place.system]:
        raise PlaceError(f"{place.system!r} lists no subsystem {place.subsystem!r} in places.toml")
    return Placed(found, place.system, place.subsystem, place.plumbing)


def place_of(repository: type[AnyRepository]) -> Placed:
    """A repository's resolved place.

    Raises:
        PlaceError: If it declares none, or one the taxonomy does not list.
    """
    declared = getattr(repository, "place", None)
    if not isinstance(declared, Place):
        raise PlaceError(f"{repository.__name__} declares no place")
    try:
        return resolve(declared)
    except PlaceError as error:
        raise PlaceError(f"{repository.__name__}: {error}") from None


def folder_of(repository: type[AnyRepository]) -> str:
    """A repository's export folder: ``World 6/Sneaking``."""
    return place_of(repository).folder


def folder_by_name(name: str) -> str | None:
    """The folder today's repository of that class name is filed under, if it exists."""
    note_input(REGISTRY)
    return _folders().get(name)


def key_of(name: str) -> str:
    """Today's export key of a repository, ``Folder/Name``: how a keyed export
    read through ``renamed.current_keyed`` holds it.

    Raises:
        PlaceError: If no repository has that name.
    """
    folder = folder_by_name(name)
    if folder is None:
        raise PlaceError(f"no repository {name!r}")
    return f"{folder}/{name}"


@cache
def _folders() -> dict[str, str]:
    from idleonwikibot.repos._core.registry import all_repositories

    found = {}
    for one in all_repositories():
        try:
            found[one.__name__] = folder_of(one)
        except PlaceError:
            continue
    return found


def faults(repositories: Iterable[type[AnyRepository]]) -> list[str]:
    """Every repository with no place or one not in the taxonomy, and every
    system no repository sits in."""
    found: list[str] = []
    used: set[tuple[str, str]] = set()
    for one in repositories:
        try:
            placed = place_of(one)
        except PlaceError as error:
            found.append(str(error))
            continue
        used.add((placed.system, placed.subsystem))
    for listed in areas():
        for system, subsystems in listed.systems.items():
            if not any(s == system for s, _ in used):
                found.append(f"{listed.name} / {system} holds no repository")
            found += [
                f"{system} / {sub} holds no repository"
                for sub in subsystems
                if (system, sub) not in used
            ]
    return found
