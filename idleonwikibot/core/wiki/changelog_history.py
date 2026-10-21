"""The History footer's data: every build's changes, sliced by system, and the page index.

``Module:Changelog/<build>/data.json`` holds one build's changes. The History
footer (``{{History}}``, drawn by ``Module:History``) draws, at
the foot of an entity's or a system's page, every build that changed it, newest
build open and older builds folded, every changed field before -> after. It reads:

- ``Module:History/<area>/<system>/data.json`` (:func:`slice_title`):
  every build that changed the system, newest first, each holding that build's
  tables as its build page holds them;
- ``Module:History/data.json`` (:data:`INDEX_TITLE`): the builds
  newest first, and for each page title the slices it reads, the rows it draws
  from each, and an entity's introducing build.

**Built from the written build pages alone**, rewritten whole on each update; a
build's page is the one source, so a build added to the archive's changelog
adds its rows here.

**Which page a row reaches.** A system page is titled by its system's name and
draws every row of its slice. An entity page draws only the entity's own rows: a
row whose name is drawn through the wiki's display template
(:data:`changes.DISPLAY`), ``{{ItemDisplay|X}}``, is X's (its item row, its card
row; an enemy's row and its companion row). A row of another table that names
the entity in a field (an enemy's drop, a recipe using the item) is not drawn on
the entity's page; it belongs to its own.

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

from idleonwikibot.core.diff.presentation import style_for
from idleonwikibot.core.diff.subjects import Names
from idleonwikibot.core.store.archive import Archive, ArchivedVersion
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.wiki import changelog_page, changes
from idleonwikibot.core.wiki.trees import Tree, folder_of

#: Where the History footer's pages live.
HISTORY = "Module:History"
#: The page index the footer reads first.
INDEX_TITLE = f"{HISTORY}/data.json"
#: What a row already in the earliest archived build is said to be introduced in.
BEFORE_FIRST = "before 1.00"
#: A page title named through one of the wiki's display templates.
NAMED = re.compile(r"\{\{(?:" + "|".join(sorted(changes.DISPLAY.values())) + r")\|([^|}]+)")
#: The row lists of a table node.
KINDS = ("changed", "new", "removed")
#: Where a written history tree keeps its pages, under the newest build's changelog tree.
FOLDER = "history"
#: Builds read at once by :func:`introduced`: each worker holds one build's whole data.
WORKERS = 4


def slice_title(area: str, system: str) -> str:
    """One system's slice: ``Module:History/World 2/Arcade/data.json``."""
    return f"{HISTORY}/{area}/{system}/data.json"


def slice_key(area: str, system: str) -> str:
    """How the index names a slice: ``World 2/Arcade``."""
    return f"{area}/{system}"


def _tables(node: Mapping[str, Any]) -> Iterator[Mapping[str, Any]]:
    """A system's tables, its subsystems' after its own."""
    yield from node.get("tables", [])
    for below in node.get("subsystems", []):
        yield from _tables(below)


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
    #: Title -> slice key -> ``True`` (every row) or the entity's ``[repository, key]`` rows.
    pages: dict[str, dict[str, Any]]
    #: Title -> the ``[repository, key]`` rows that are the entity's own.
    own: dict[str, list[tuple[str, str]]]

    def index(self, introduced: Introduced | None = None) -> dict[str, Any]:
        """The index page; ``introduced`` (:func:`introduced`) adds each entity's first build."""
        pages: dict[str, Any] = {}
        for title in sorted(self.pages):
            entry: dict[str, Any] = {"slices": self.pages[title]}
            first = introduced.first(self.own.get(title, [])) if introduced else ""
            if first:
                entry["introduced"] = first
            pages[title] = entry
        return {"_generated": {"from": self.builds[0] if self.builds else ""}, "builds": self.builds, "pages": pages}

    def with_entities(self, found: Mapping[str, Iterable[tuple[str, str]]]) -> History:
        """Every entity of the newest build (:func:`entities`) on the index, changed or
        not, so a page with no change still says when it was introduced."""
        for title, rows in found.items():
            mine = self.own.setdefault(title, [])
            mine.extend(one for one in rows if one not in mine)
            self.pages.setdefault(title, {})
        return self

    def repositories(self) -> set[str]:
        """Every repository whose rows an entity page draws as its own."""
        return {repo for rows in self.own.values() for repo, _key in rows}


@dataclass
class Introduced:
    """Each row's first archived build, by repository and key, and the builds oldest first."""

    rows: dict[str, dict[str, str]]
    order: list[str]

    def first(self, rows: Sequence[tuple[str, str]]) -> str:
        """The oldest introducing build among an entity's own rows, or ``""`` where none is known."""
        found = [self.rows[repo][key] for repo, key in rows if key in self.rows.get(repo, {})]
        if not found:
            return ""
        at = {build: index for index, build in enumerate(self.order)}
        return min(found, key=lambda build: -1 if build == BEFORE_FIRST else at.get(build, len(at)))


def build(pages: Sequence[Mapping[str, Any]]) -> History:
    """The slices and the index from the build pages, given newest build first.

    Each table keeps its build page's shape (``name``, ``table``, ``place``,
    ``repository``, ``arrived`` and its rows); a table without ``repository``
    (a page written before the field) is kept and reaches system pages only.
    """
    slices: dict[str, Slice] = {}
    reach: dict[str, dict[str, Any]] = {}
    own: dict[str, list[tuple[str, str]]] = {}

    def add(title: str, where: str, repo: str, key: str) -> None:
        rows = reach.setdefault(title, {}).setdefault(where, [])
        if rows is not True and [repo, key] not in rows:
            rows.append([repo, key])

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
                                add(title, one.key, repo, key)
                                if (repo, key) not in own.setdefault(title, []):
                                    own[title].append((repo, key))
    return History([page["new"] for page in pages], slices, reach, own)


def entities(data: Mapping[str, Any], names: Names) -> dict[str, list[tuple[str, str]]]:
    """Every row of a build's data that is an entity, by the page title it is drawn as.

    A published repository whose style declares the namespace of its keys
    (:attr:`RowStyle.names`, an item or a monster) draws each row as that
    entity's display template, named as the changelog names it: the game's
    name for the row, or a card's own name where the item table gives none.
    """
    published = changelog_page.gameplay()
    found: dict[str, list[tuple[str, str]]] = {}
    for path, rows in data.items():
        repo = path.rpartition("/")[2]
        style = style_for(repo)
        if repo not in published or style.names is None or not isinstance(rows, Mapping):
            continue
        for key, row in rows.items():
            name = style.name_of(row)
            if not name or name == key:
                card = names.card_name(str(key))
                name = "" if card == key else card
            if name:
                found.setdefault(name, []).append((repo, str(key)))
    return found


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
) -> Introduced:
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
    return Introduced(found, labels)


def write(root: Path, history: History, introduced: Introduced | None = None) -> list[Path]:
    """Every slice and the index, under ``root``, as ``<area>/<system>/data.json`` and ``data.json``.

    The History is rewritten whole: a slice an earlier run wrote and this one
    does not is removed first, so the upload, which reads the tree by listing,
    never sends it.
    """
    newest = history.builds[0] if history.builds else ""
    if root.is_dir():
        for path in root.rglob("data.json"):
            path.unlink()
        for path in sorted(root.rglob("*"), key=lambda one: -len(one.parts)):
            if path.is_dir() and not any(path.iterdir()):
                path.rmdir()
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


def from_archive(archive: Archive, exported_root: Path, newest: ArchivedVersion, names: Names) -> tuple[History, Introduced]:
    """The History from every build page written under ``exported_root`` up to ``newest``,
    with every entity of ``newest``'s data and each one's introducing build.

    A build whose changelog page has not been written is not in the History: it
    joins when its page is (``wiki-changes <old> <build>``).
    """
    order = [entry.label for entry in archive.in_build_order()]
    upto = order[: order.index(newest.label) + 1] if newest.label in order else order
    pages = []
    for label in reversed(upto):
        path = folder_of(exported_root / label, Tree.CHANGES) / changelog_page.DATA_FILE
        if path.is_file():
            pages.append(json.loads(path.read_text(encoding="utf-8")))
    history = build(pages).with_entities(entities(newest.read(Artefact.DATA), names))
    return history, introduced(archive, history.repositories())


def written(root: Path) -> list[tuple[str, str]]:
    """What a written History tree sends, in order: every slice, then the index naming them."""
    if not root.is_dir():
        return []
    slices = sorted(path for path in root.rglob("data.json") if path.parent != root)
    found = [(f"{HISTORY}/{path.relative_to(root).as_posix()}", path.read_text(encoding="utf-8")) for path in slices]
    index = root / "data.json"
    if index.is_file():
        found.append((INDEX_TITLE, index.read_text(encoding="utf-8")))
    return found

