"""The History's data pages: each system's builds, and the entities by the MD5 of their title."""

from __future__ import annotations

import hashlib
import json
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path

from pydantic import TypeAdapter

from idleonwikibot.core.wiki.history.entities import Entities
from idleonwikibot.core.wiki.history.limited import periods
from idleonwikibot.core.wiki.history.pairs import DrawnTable, Pair, rows_of
from idleonwikibot.core.wiki.history.shapes import (
    SIDES,
    Build,
    EntityPage,
    Entry,
    History,
    Introduced,
    Listing,
    Page,
    SourceChange,
    SystemPage,
    text,
)
from idleonwikibot.core.wiki.history.subject import (
    SYSTEM,
    article_of,
    listings,
    undrawn_systems,
)
from idleonwikibot.repos._core.names import NameSource

#: Where the History's pages are, the entities' folder, and the page naming each system article's pages.
HISTORY, ENTITIES, SYSTEMS = "Module:History", "pages", "systems"
#: Where a build's changelog tree keeps the History.
FOLDER = "history"
FILE = "data.json"
ITEM = NameSource.ITEM.value
#: The repository whose keys name each kind of list member.
ITEMS_OF = {ITEM: "ItemRepo"}

#: A system's place: its area, its name, and the article its rows are claimed for, or ``""``.
type Place = tuple[str, str, str]
type Row = tuple[str, str]


def bucket(kind: str, title: str) -> str:
    """The page an entity is on: the first two hex digits of the MD5 of ``<kind>:<title>``, as ``mw.hash`` gives them."""
    return hashlib.md5(f"{kind}:{title}".encode(), usedforsecurity=False).hexdigest()[:2]


@dataclass
class Histories:
    """Every article's History."""

    newest: str
    systems: dict[Place, History] = field(default_factory=dict[Place, History])
    entities: dict[Page, History] = field(default_factory=dict[Page, History])


class Arrivals:
    """The build that brought each row, from what every pair gained."""

    def __init__(self, pairs: Sequence[Pair], dates: Mapping[str, str | None]) -> None:
        self.oldest = pairs[0].old
        self.first_held = pairs[0].held
        self.dates = dates
        self.order = {pair.new: at for at, pair in enumerate(pairs)}
        self.rows: dict[Row, str] = {}
        for pair in pairs:
            for repository, keys in pair.added.items():
                for key in keys:
                    self.rows.setdefault((repository, key), pair.new)

    def said(self, build: str | None) -> Introduced:
        """A build as an article says it: ``None`` is the oldest, which held the thing already."""
        found: Introduced = {"build": build or self.oldest}
        if date := self.dates.get(found["build"]):
            found["date"] = date
        if build is None:
            found["before"] = True
        return found

    def of(self, rows: Sequence[Row]) -> Introduced | None:
        """The first build holding any of ``rows``; ``None`` where the stored pairs do not say."""
        if any(row not in self.rows and row[0] in self.first_held for row in rows):
            return self.said(None)
        found = [self.rows[row] for row in rows if row in self.rows]
        return self.said(min(found, key=self.order.__getitem__)) if found else None


def _with_rows(table: Entry, rows: Sequence[tuple[str, Entry]]) -> Entry:
    """A table holding only ``rows``."""
    out: Entry = {name: value for name, value in table.items() if name not in SIDES}
    for side in SIDES:
        if held := [row for at, row in rows if at == side]:
            out[side] = list(held)
    return out


def _founding(pairs: Sequence[Pair]) -> dict[str, str]:
    """By repository of a list, the build that brought the list: the first whose table holds anything."""
    found: dict[str, str] = {}
    for pair in pairs:
        for table in pair.tables:
            repository = text(table.entry, "repository")
            if repository in listings() and rows_of(table.entry):
                found.setdefault(repository, pair.new)
    return found


class _Gathering:
    """Every article's builds, gathered pair by pair from the newest."""

    def __init__(self, entities: Entities, dates: Mapping[str, str | None], founding: Mapping[str, str]) -> None:
        self.founding = founding
        self.entities = entities
        self.dates = dates
        self.systems: dict[Place, list[Build]] = {}
        self.pages: dict[Page, list[Build]] = {}
        #: Each entity's own rows, the newest build's and every one drawn.
        self.own: dict[Page, set[Row]] = {}
        for row, page in entities.pages.items():
            self.own.setdefault(page, set()).add(row)
        #: Each entity's joinings and leavings of a list, newest first.
        self.listed: dict[Page, list[tuple[Pair, Listing]]] = {}

    def build(self, held: list[Build], pair: Pair) -> Build:
        """The pair's build at the end of an article's list, made there if it is not."""
        if not held or held[-1]["build"] != pair.new:
            made: Build = {"build": pair.new, "tables": []}
            if date := self.dates.get(pair.new):
                made["date"] = date
            held.append(made)
        return held[-1]

    def add(self, pair: Pair) -> None:
        for table in pair.tables:
            self._table(pair, table)
        titles = self.entities.titles()
        for key, changes in pair.sources.items():
            if key in titles and (page := (ITEM, titles[key])):
                self._sources(self.build(self.pages.setdefault(page, []), pair), changes)

    @staticmethod
    def _sources(build: Build, changes: list[SourceChange]) -> None:
        held = build.setdefault("sources", [])
        held += [one for one in changes if one not in held]

    def _memberships(self, pair: Pair, repository: str, table: Entry) -> None:
        """Who a pair's table of a list added and removed; a member's new place is neither, and the build
        that brought the list added no one to it."""
        if repository not in listings():
            return
        kind, name = listings()[repository]
        for side, row in rows_of(table):
            if side == "changed" or (side == "new" and self.founding.get(repository) == pair.new):
                continue
            page = self.entities.page_of(ITEMS_OF[kind], text(row, "key"), text(row, "name"))
            if page is None:
                continue
            said: Listing = {"name": name, "after": "Added"} if side == "new" else {"name": name, "before": "Removed"}
            self.own.setdefault(page, set())
            self.listed.setdefault(page, []).append((pair, said))

    def _table(self, pair: Pair, table: DrawnTable) -> None:
        repository = text(table.entry, "repository")
        self._memberships(pair, repository, table.entry)
        systems: dict[Place, list[tuple[str, Entry]]] = {}
        own: dict[Page, list[tuple[str, Entry]]] = {}
        for side, row in rows_of(table.entry):
            key = text(row, "key")
            claim = pair.claims.get((repository, key))
            page = claim or self.entities.page_of(repository, key, text(row, "name"))
            if page is not None and page[0] != SYSTEM:
                own.setdefault(page, []).append((side, row))
                self.own.setdefault(page, set()).add((repository, key))
            if claim is None or claim[0] == SYSTEM:
                place = (table.area, table.system, claim[1] if claim else "")
                systems.setdefault(place, []).append((side, row))
        for place, rows in systems.items():
            if place[1] in undrawn_systems():
                continue
            build = self.build(self.systems.setdefault(place, []), pair)
            build["tables"].append(_with_rows(table.entry, rows))
            if not place[2] and (table.area, table.system) in pair.arrived:
                build["arrived"] = True
        for page, rows in own.items():
            self.build(self.pages.setdefault(page, []), pair)["tables"].append(_with_rows(table.entry, rows))


def _say_listings(history: History, listed: Sequence[tuple[Pair, Listing]], arrivals: Arrivals) -> None:
    """Each leaving, and each joining after the entity's own arrival, in its build of the history."""
    first = history.get("introduced")
    for pair, said in listed:
        later = first is not None and (first.get("before", False) or arrivals.order[first["build"]] < arrivals.order[pair.new])
        if "after" in said and not later:
            continue
        builds = history["builds"]
        at = next((i for i, one in enumerate(builds) if arrivals.order[one["build"]] <= arrivals.order[pair.new]), len(builds))
        if at == len(builds) or builds[at]["build"] != pair.new:
            made: Build = {"build": pair.new, "tables": []}
            if date := arrivals.dates.get(pair.new):
                made["date"] = date
            builds.insert(at, made)
        builds[at].setdefault("listed", []).append(said)


def histories(pairs: Sequence[Pair], entities: Entities, dates: Mapping[str, str | None]) -> Histories:
    """Every article's History, from every pair oldest first, the newest build's ``entities`` and each build's day."""
    gathering = _Gathering(entities, dates, _founding(pairs))
    for pair in reversed(pairs):
        gathering.add(pair)
    arrivals = Arrivals(pairs, dates)
    found = Histories(pairs[-1].new)
    for place, builds in sorted(gathering.systems.items()):
        came = next((pair.new for pair in pairs if (place[0], place[1]) in pair.arrived), None)
        found.systems[place] = {"introduced": arrivals.said(came), "builds": builds}
    titles = entities.titles()
    offered = {titles[item]: one for item, one in periods((pair.old, pair.new, pair.slots) for pair in pairs).items() if item in titles}
    for page, rows in sorted(gathering.own.items()):
        history: History = {"builds": gathering.pages.get(page, [])}
        if (first := arrivals.of(sorted(rows))) is not None:
            history = {"introduced": first, **history}
        _say_listings(history, gathering.listed.get(page, []), arrivals)
        if page[0] == ITEM and page[1] in offered:
            history["limited"] = offered[page[1]]
        found.entities[page] = history
    return found


def written_pages(found: Histories) -> dict[str, SystemPage | EntityPage | dict[str, dict[str, list[str]]]]:
    """Every page's data, by its place under :data:`HISTORY`."""
    out: dict[str, SystemPage | EntityPage | dict[str, dict[str, list[str]]]] = {}
    articles: dict[str, list[str]] = {}
    for (area, system, claim), history in found.systems.items():
        where = f"{area}/{system}" + (f"/{claim.rpartition('/')[2]}" if claim else "")
        out[where] = {"_generated": {"from": found.newest}, "area": area, "system": system, "history": history}
        articles.setdefault(claim or article_of(system), []).append(where)
    out[SYSTEMS] = {"articles": articles}
    pages: dict[str, dict[str, History]] = {}
    for (kind, title), history in found.entities.items():
        pages.setdefault(bucket(kind, title), {})[f"{kind}:{title}"] = history
    for name, held in sorted(pages.items()):
        out[f"{ENTITIES}/{name}"] = {"_generated": {"from": found.newest}, "entities": held}
    return out


def write(root: Path, found: Histories) -> list[Path]:
    """Every page under ``root``; a page an earlier run wrote and this one does not is removed, so it is never sent."""
    paths: list[Path] = []
    for where, page in written_pages(found).items():
        path = root / where / FILE
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(page, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n")
        paths.append(path)
    for path in set(root.rglob(FILE)) - set(paths):
        path.unlink()
    return paths


def written(root: Path) -> list[tuple[str, str]]:
    """What a written History sends: each page's title and text."""
    return [(f"{HISTORY}/{path.relative_to(root).as_posix()}", path.read_text(encoding="utf-8"))
            for path in sorted(root.rglob(FILE))]


_ENTITIES, _ARTICLES = TypeAdapter(EntityPage), TypeAdapter(dict[str, dict[str, list[str]]])


def article_titles(root: Path) -> dict[str, set[str]]:
    """Each kind's article titles in a written History; empty where none is written."""
    if not (root / SYSTEMS / FILE).is_file():
        return {}
    found = {SYSTEM: set(_ARTICLES.validate_json((root / SYSTEMS / FILE).read_bytes())["articles"])}
    for path in sorted((root / ENTITIES).glob(f"*/{FILE}")):
        for name in _ENTITIES.validate_json(path.read_bytes())["entities"]:
            kind, _, title = name.partition(":")
            found.setdefault(kind, set()).add(title)
    return found
