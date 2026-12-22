"""Entries editors add, put into the History of the articles they are about.

An entry's ``group`` names headings of its build's changelog page, from the area or the system down. Here it is
read against every heading any build has, so a system a build changed nothing in is still found. What is kept is
the headings as the article draws them: its own area, system and table are the article itself, so they are left out.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field

from idleonwikibot.core.wiki.changelog_notes import Added
from idleonwikibot.core.wiki.history.pairs import Pair
from idleonwikibot.core.wiki.history.shapes import (
    Build,
    EntryByHand,
    History,
    text,
)
from idleonwikibot.core.wiki.history.subject import SYSTEM, article_of


@dataclass
class Heading:
    """One heading of the changelog's pages and those below it, by name in lower case."""

    name: str = ""
    below: dict[str, Heading] = field(default_factory=dict[str, "Heading"])
    #: Whether it is a table of the game's data.
    table: bool = False

    def under(self, name: str, *, table: bool = False) -> Heading:
        """The heading ``name`` below this one, made where there is none."""
        found = self.below.setdefault(name.lower(), Heading(name))
        found.table = found.table or table
        return found


@dataclass(frozen=True)
class Where:
    """What a group names."""

    area: str = ""
    system: str = ""
    #: The headings below the system; below the area, or all of them, where no system is found.
    headings: tuple[str, ...] = ()
    #: How many of ``headings`` lead to a table that stands directly in its system: 1 or 0.
    own_table: int = 0

    @property
    def last(self) -> str:
        """The heading an entry without a name of its own is called by."""
        return (*filter(None, (self.area, self.system)), *self.headings)[-1]


def headings(pairs: Sequence[Pair]) -> Heading:
    """Every area, system, subsystem and table of the pairs' changelog pages."""
    root = Heading()
    for pair in pairs:
        for one in pair.tables:
            at = root.under(one.area).under(one.system)
            place = one.entry.get("place")
            for name in place[2:] if isinstance(place, list) else ():
                at = at.under(str(name))
            at.under(text(one.entry, "name"), table=True)
    return root


def _leading(group: str, at: Heading) -> tuple[Heading | None, str]:
    """The heading a group starts with, the longest that matches, and what follows it; ``None`` where it starts with none."""
    lowered = group.lower()
    for name in sorted(at.below, key=len, reverse=True):
        rest = group[len(name):].lstrip()
        if lowered.startswith(name) and (not rest or rest.startswith(",")):
            return at.below[name], rest[1:].strip()
    return None, group


def _systems(root: Heading) -> Heading:
    """Every area's systems as one level; a system named as its area is the area."""
    level = Heading()
    for area in root.below.values():
        for name, system in area.below.items():
            if name not in root.below:
                level.below.setdefault(name, Heading(system.name, {area.name: area}))
    return level


def where(group: str, root: Heading) -> Where:
    """The place a group names, as the changelog page finds it: an area first, then a system of any area."""
    area, rest = _leading(group.strip(), root)
    system: Heading | None = None
    if area is not None:
        system, rest = _leading(rest, area) if rest else (None, rest)
        own = area.below.get(area.name.lower())
        system = system or own
    else:
        found, rest = _leading(rest, _systems(root))
        if found is not None:
            area = next(iter(found.below.values()))
            system = area.below[found.name.lower()]
    at, path, own_table = system or Heading(), list[str](), 0
    while rest:
        found, after = _leading(rest, at)
        if found is None:
            name, _, after = rest.partition(",")
            found = Heading(name.strip())
        elif found.table and not path:
            own_table = 1
        rest, at = after.strip(), found
        if found.name:
            path.append(found.name)
    return Where(area.name if area else "", system.name if system else "", tuple(path), own_table)


def _drawn(place: Where, page_kind: str, system: tuple[str, str] | None) -> list[str]:
    """The headings an article draws an entry under (``Module:History``'s ``table_path``).

    Args:
        system: The area and system the article is about, or ``None`` for an entity's.
    """
    if system == (place.area, place.system) and place.system:
        path = list(place.headings)
    elif page_kind != SYSTEM and place.system and place.system == place.area:
        path = list(place.headings[place.own_table:])
    else:
        path = [*filter(None, [place.system]), *place.headings]
    return [name for at, name in enumerate(path) if at == 0 or path[at - 1] != name]


def _build(history: History, label: str, order: Mapping[str, int], dates: Mapping[str, str | None]) -> Build:
    """A build of an article's list, put in its place where the game changed nothing there."""
    builds = history["builds"]
    at = next((at for at, one in enumerate(builds) if order[one["build"]] <= order[label]), len(builds))
    if at < len(builds) and builds[at]["build"] == label:
        return builds[at]
    made: Build = {"build": label, "tables": []}
    if date := dates.get(label):
        made["date"] = date
    builds.insert(at, made)
    return made


def add(
    added: Sequence[Added], systems: Mapping[tuple[str, str, str], History], entities: Mapping[tuple[str, str], History],
    pairs: Sequence[Pair], dates: Mapping[str, str | None],
) -> list[str]:
    """Put each entry into its articles' Histories, in the order written; returns a line for each one drawn on none.

    An entry goes on the article of the system its group names, and on the article its ``page`` names: every
    entity and system of that title, since an article draws one of them.
    """
    order, root = {pair.new: at for at, pair in enumerate(pairs)}, headings(pairs)
    problems: list[str] = []
    for one in added:
        if one.build not in order:
            problems.append(f"{one.where}: the History holds no build {one.build}")
            continue
        place = where(one.group, root)
        targets: list[tuple[str, tuple[str, str] | None, History]] = [
            (SYSTEM, (area, system), history) for (area, system, claim), history in systems.items()
            if (one.page and (claim or article_of(system)) == one.page) or (not claim and (area, system) == (place.area, place.system))]
        targets += [(kind, None, history) for (kind, title), history in entities.items() if title == one.page]
        if one.page and not any(kind != SYSTEM for kind, _, _ in targets) and not any(
                (claim or article_of(system)) == one.page for _, system, claim in systems):
            problems.append(f"{one.where}: {one.page} has no History")
        elif not targets:
            problems.append(f"{one.where}: {one.group} is no article's History; name its article in page")
        for kind, system, history in targets:
            entry: EntryByHand = {"path": _drawn(place, kind, system), "what": one.what or place.last}
            if one.before:
                entry["before"] = one.before
            if one.after:
                entry["after"] = one.after
            _build(history, one.build, order, dates).setdefault("entries", []).append(entry)
    return problems
