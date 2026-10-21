"""The History footer's data: every build's changes, sliced by system, and the page index.

``Module:Changelog/<build>/data.json`` holds one build's changes. The History
footer (``{{History}}``, drawn by ``Module:Changelog``'s ``history``) draws, at
the foot of an entity's or a system's page, every build that changed it, newest
build open and older builds folded, every changed field before -> after. It reads:

- ``Module:Changelog/history/<area>/<system>/data.json`` (:func:`slice_title`):
  every build that changed the system, newest first, each holding that build's
  tables as its build page holds them;
- ``Module:Changelog/history/data.json`` (:data:`INDEX_TITLE`): the builds
  newest first, and for each page title the slices it reads, the rows it draws
  from each, and an entity's introducing build.

**Built from the written build pages alone**, rewritten whole on each update; a
build's page is the one source, so a build added to the archive's changelog
adds its rows here.

**Which page a row reaches.** A system page is titled by its system's name and
draws every row of its slice. An entity is named by the wiki's display template
(:data:`changes.DISPLAY`): a row drawn ``{{ItemDisplay|X}}`` is X's own row, and a
row whose fields name ``{{ItemDisplay|X}}`` or ``{{MonsterDisplay|X}}`` is drawn
on X's page too (an enemy's drop on the item's page).

**Introduced** is the first archived build whose data holds the row's key
(:func:`introduced`), for the rows an entity page draws as its own; a row
already in the earliest archived build reads :data:`BEFORE_FIRST`.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.wiki import changes

#: Where the History footer's pages live.
HISTORY = f"Module:{changes.MODULE}/history"
#: The page index the footer reads first.
INDEX_TITLE = f"{HISTORY}/data.json"
#: What a row already in the earliest archived build is said to be introduced in.
BEFORE_FIRST = "before 1.00"
#: A page title named through one of the wiki's display templates.
NAMED = re.compile(r"\{\{(?:" + "|".join(sorted(changes.DISPLAY.values())) + r")\|([^|}]+)")
#: The row lists of a table node.
KINDS = ("changed", "new", "removed")
#: How an entity page reaches a row: its own, or a row whose fields name it.
OWN = "own"
NAMED_IN = "named"
#: Where a written history tree keeps its pages, under the newest build's changelog tree.
FOLDER = "history"
#: Builds read at once by :func:`introduced`: each worker holds one build's whole data.
WORKERS = 4


def slice_title(area: str, system: str) -> str:
    """One system's slice: ``Module:Changelog/history/World 2/Arcade/data.json``."""
    return f"{HISTORY}/{area}/{system}/data.json"


def slice_key(area: str, system: str) -> str:
    """How the index names a slice: ``World 2/Arcade``."""
    return f"{area}/{system}"


def _tables(node: Mapping[str, Any]) -> Iterator[Mapping[str, Any]]:
    """A system's tables, its subsystems' after its own."""
    yield from node.get("tables", [])
    for below in node.get("subsystems", []):
        yield from _tables(below)


def _strings(value: Any) -> Iterator[str]:
    if isinstance(value, str):
        yield value
    elif isinstance(value, Mapping):
        for one in value.values():
            yield from _strings(one)
    elif isinstance(value, list):
        for one in value:
            yield from _strings(one)


def named(text: str) -> list[str]:
    """The page titles a text names through a display template, in order, once each."""
    return list(dict.fromkeys(one.strip() for one in NAMED.findall(text)))


@dataclass
class Slice:
    """One system's builds, newest first."""

    area: str
    system: str
    builds: list[dict[str, Any]] = field(default_factory=list)

    @property
    def key(self) -> str:
        return slice_key(self.area, self.system)

    def page(self, newest: str) -> dict[str, Any]:
        return {"_generated": {"from": newest}, "area": self.area, "system": self.system, "builds": self.builds}


@dataclass
class History:
    """Every slice, and the index: each page title's slices and rows."""

    builds: list[str]
    slices: dict[str, Slice]
    #: Title -> slice key -> ``True`` (every row) or ``[repository, key, how]`` rows,
    #: ``how`` being ``own`` (the entity's row) or ``named`` (a row whose fields name it).
    pages: dict[str, dict[str, Any]]
    #: Title -> the ``[repository, key]`` rows that are the entity's own.
    own: dict[str, list[tuple[str, str]]]

    def index(self, introduced: Mapping[str, Mapping[str, str]] | None = None) -> dict[str, Any]:
        """The index page; ``introduced`` (:func:`introduced`) adds each entity's first build."""
        pages: dict[str, Any] = {}
        for title in sorted(self.pages):
            entry: dict[str, Any] = {"slices": self.pages[title]}
            first = _first(self.own.get(title, []), introduced or {}, self.builds)
            if first:
                entry["introduced"] = first
            pages[title] = entry
        return {"_generated": {"from": self.builds[0] if self.builds else ""}, "builds": self.builds, "pages": pages}

    def repositories(self) -> set[str]:
        """Every repository whose rows an entity page draws as its own."""
        return {repo for rows in self.own.values() for repo, _key in rows}


def _first(rows: Sequence[tuple[str, str]], introduced: Mapping[str, Mapping[str, str]], order: Sequence[str]) -> str:
    """The oldest introducing build among an entity's own rows."""
    found = [introduced[repo][key] for repo, key in rows if key in introduced.get(repo, {})]
    if not found:
        return ""
    if BEFORE_FIRST in found:
        return BEFORE_FIRST
    # ``order`` is newest first: the oldest is the one furthest down it.
    at = {build: index for index, build in enumerate(order)}
    return max(found, key=lambda build: at.get(build, -1))


def build(pages: Sequence[Mapping[str, Any]]) -> History:
    """The slices and the index from the build pages, given newest build first.

    Each table keeps its build page's shape (``name``, ``table``, ``place``,
    ``repository``, ``arrived`` and its rows); a table without ``repository``
    (a page written before the field) is kept and reaches system pages only.
    """
    slices: dict[str, Slice] = {}
    reach: dict[str, dict[str, Any]] = {}
    own: dict[str, list[tuple[str, str]]] = {}

    def add(title: str, where: str, repo: str, key: str, how: str) -> None:
        rows = reach.setdefault(title, {}).setdefault(where, [])
        if rows is True:
            return
        for one in rows:
            if one[:2] == [repo, key]:
                if how == OWN:
                    one[2] = OWN
                return
        rows.append([repo, key, how])

    for page in pages:
        for area in page["areas"]:
            for system in area["systems"]:
                one = slices.setdefault(slice_key(area["name"], system["name"]), Slice(area["name"], system["name"]))
                tables = list(_tables(system))
                drawn: dict[str, Any] = {"build": page["new"], "old": page["old"], "tables": tables}
                if system.get("arrived"):
                    drawn["arrived"] = True
                one.builds.append(drawn)
                reach.setdefault(system["name"], {})[one.key] = True
                for table in tables:
                    repo = table.get("repository")
                    if not repo:
                        continue
                    for kind in KINDS:
                        for row in table.get(kind, []):
                            key = str(row["key"])
                            for title in named(row["name"]):
                                add(title, one.key, repo, key, OWN)
                                if (repo, key) not in own.setdefault(title, []):
                                    own[title].append((repo, key))
                            for title in named(" ".join(_strings(row.get("fields", [])))):
                                add(title, one.key, repo, key, NAMED_IN)
    return History([page["new"] for page in pages], slices, reach, own)


def _keys(job: tuple[Path, str, frozenset[str]]) -> tuple[str, dict[str, list[str]]]:
    """One archived build's row keys of the named repositories (run in a worker)."""
    root, label, wanted = job
    data = Archive(root).by_label(label).read(Artefact.DATA)
    return label, {
        path.rpartition("/")[2]: [str(key) for key in rows]
        for path, rows in data.items()
        if path.rpartition("/")[2] in wanted and isinstance(rows, Mapping)
    }


def introduced(
    archive: Archive, repositories: Iterable[str], workers: int = WORKERS,
    progress: Callable[[str], None] | None = None,
) -> dict[str, dict[str, str]]:
    """Each row's first archived build, by repository and key.

    Every archived build's data is read, oldest first, in worker processes. A
    key in the oldest build is :data:`BEFORE_FIRST`.
    """
    wanted = frozenset(repositories)
    labels = [entry.label for entry in archive.in_build_order() if archive.open(entry).holds(Artefact.DATA)]
    found: dict[str, dict[str, str]] = {}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        read = dict(pool.map(_keys, [(archive.root, label, wanted) for label in labels]))
    for at, label in enumerate(labels):
        if progress:
            progress(label)
        for repo, keys in read[label].items():
            seen = found.setdefault(repo, {})
            for key in keys:
                seen.setdefault(key, BEFORE_FIRST if at == 0 else label)
    return found


def write(root: Path, history: History, introduced: Mapping[str, Mapping[str, str]] | None = None) -> list[Path]:
    """Every slice and the index, under ``root``, as ``<area>/<system>/data.json`` and ``data.json``."""
    newest = history.builds[0] if history.builds else ""
    written = []
    for one in history.slices.values():
        path = root / one.area / one.system / "data.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(one.page(newest), ensure_ascii=False, indent=1) + "\n", encoding="utf-8",
                        newline="\n")
        written.append(path)
    path = root / "data.json"
    root.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(history.index(introduced), ensure_ascii=False, indent=1) + "\n", encoding="utf-8",
                    newline="\n")
    written.append(path)
    return written
