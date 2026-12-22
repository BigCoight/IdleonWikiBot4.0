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
draws every row of its slice. An entity page is its kind (``{{History|item}}``,
``{{History|enemy}}``) and its title, and draws only the entity's own rows: a
row whose name is drawn through the wiki's display template
(:data:`subject_drawings.DISPLAY`), ``{{ItemDisplay|X}}``, is X's (its item row, its card
row; an enemy's row, not a pet's). A row of another table that names
the entity in a field (an enemy's drop, a recipe using the item) is not drawn on
the entity's page; it belongs to its own.

**Introduced** is the first archived build whose data holds the row's key
(:func:`introduced`), for the rows an entity page draws as its own; a row
already in the earliest archived build reads :data:`BEFORE_FIRST`.
"""

from __future__ import annotations

import json
import re
import zlib
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot.core.diff.presentation.model_style import style_for
from idleonwikibot.core.diff.subjects import Names
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.store.entry import Artefact
from idleonwikibot.core.wiki.changelog_page.marking import gameplay
from idleonwikibot.core.wiki.changelog_page.titles import DATA_FILE
from idleonwikibot.core.wiki.client import INCLUDE_CAP, Wiki
from idleonwikibot.core.wiki.read_client import BATCH
from idleonwikibot.core.wiki.subject_drawings import DISPLAY, DRAWN, heading_kind
from idleonwikibot.core.wiki.trees import Tree, folder_of
from idleonwikibot.core.wiki.update_checks import WORKERS as RENDERING
from idleonwikibot.repos._core.names import NameSource

#: Where the History footer's pages live.
HISTORY = "Module:History"
#: The page index the footer reads first.
INDEX_TITLE = f"{HISTORY}/data.json"
#: What a row already in the earliest archived build is said to be introduced in.
BEFORE_FIRST = "before 1.00"
#: The kinds of page the index holds: a system's, and an entity's by the
#: namespace its key is in. **An entity is its kind and its key**, never its
#: name: the item Copper Ore and the ore node of the same name are two pages.
SYSTEM = "system"
KIND = {NameSource.ITEM: "item", NameSource.MONSTER: "enemy"}
#: The kind of entity each of the wiki's display templates draws.
DRAWS = {DRAWN[DISPLAY[source]]: kind for source, kind in KIND.items()}
#: An entity named through one of the wiki's display templates.
NAMED = re.compile(r"\{\{(" + "|".join(sorted(DRAWS)) + r")\|([^|}]+)")
#: The row lists of a table node.
KINDS = ("changed", "new", "removed")
#: Where a written history tree keeps its pages, under the newest build's changelog tree.
FOLDER = "history"
#: Builds read at once by :func:`introduced`: each worker holds one build's whole data.
WORKERS = 4
#: Rendered bytes per byte of a build's slice data: the footer's estimate of
#: what a build adds to a page. Measured on the 1.23 sandbox: Spelunking 4.8
#: (17,110 rendered for 3,551 of data), Alchemy 4.3 (47,970 for 11,049).
RENDERED_PER_BYTE = 5
#: Room left unspent under the include cap, for an article's own growth.
MARGIN = 50_000
#: A redirect, and the page it names.
REDIRECT = re.compile(r"^\s*#redirect\s*\[\[([^\]|#]+)", re.IGNORECASE)
#: An article's own History call, taken out to measure the page without it.
CALL = re.compile(r"\{\{\s*History\s*(\|[^{}]*)?\}\}\n?")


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


def named(text: str) -> list[tuple[str, str]]:
    """The entities a text names through a display template, as ``(kind, title)``, once each."""
    return list(dict.fromkeys((DRAWS[template], title.strip()) for template, title in NAMED.findall(text)))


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
    """Every slice, and the index: each page's slices and rows, by kind and title."""

    builds: list[str]
    slices: dict[str, Slice]
    #: ``(kind, title)`` -> slice key -> ``True`` (every row, a system page) or the
    #: entity's ``[repository, key]`` rows.
    pages: dict[tuple[str, str], dict[str, Any]]
    #: ``(kind, title)`` -> the ``(repository, key)`` rows that are the entity.
    own: dict[tuple[str, str], list[tuple[str, str]]]
    #: A system page's room for its History, in rendered bytes (:func:`rooms`), by article.
    room: dict[str, int] = field(default_factory=dict)
    #: The article each system's title leads to (:func:`articles`); ``""`` where
    #: it leads to no article. A system not named here is its own article.
    articles: dict[str, str] = field(default_factory=dict)

    def article(self, title: str) -> str:
        """The article a system's History is drawn on: one History per page."""
        return self.articles.get(title, title)

    def index(self, introduced: Introduced | None = None) -> dict[str, Any]:
        """The index page: the builds, then each kind's pages by title;
        ``introduced`` (:func:`introduced`) adds each entity's first build."""
        out: dict[str, Any] = {"_generated": {"from": self.builds[0] if self.builds else ""}, "builds": self.builds}
        for kind in (SYSTEM, *KIND.values()):
            out[kind] = {}
        subpages = self.subpages()
        for kind, title in sorted(self.pages):
            at = self.article(title) if kind == SYSTEM else title
            if not at:
                continue
            entry = out[kind].setdefault(at, {"slices": {}})
            entry["slices"].update(self.pages[kind, title])
            first = introduced.first(self.own.get((kind, title), [])) if introduced else ""
            if first:
                entry["introduced"] = first
            if kind == SYSTEM and (kind, at) in subpages:
                entry["subpage"] = True
        return out

    def with_entities(self, found: Mapping[tuple[str, str], Iterable[tuple[str, str]]]) -> History:
        """Every entity of the newest build (:func:`entities`) on the index, changed or
        not, so a page with no change still says when it was introduced."""
        for page, rows in found.items():
            mine = self.own.setdefault(page, [])
            mine.extend(one for one in rows if one not in mine)
            self.pages.setdefault(page, {})
        return self

    def subpages(self) -> set[tuple[str, str]]:
        """The system pages whose whole History does not fit their article's room.

        Such an article's footer draws its newest build and links its History
        subpage (``Spelunking/History``, :func:`subpage_title`), which draws every
        build with the whole include budget to itself.
        """
        sizes: dict[str, int] = {}
        for (kind, title), reached in self.pages.items():
            if kind == SYSTEM and self.article(title):
                size = sum(one["size"] for where in reached for one in self.slices[where].builds)
                sizes[self.article(title)] = sizes.get(self.article(title), 0) + size
        return {(SYSTEM, at) for at, size in sizes.items() if at in self.room and size > self.room[at]}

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
    reach: dict[tuple[str, str], dict[str, Any]] = {}
    own: dict[tuple[str, str], list[tuple[str, str]]] = {}

    def add(page: tuple[str, str], where: str, repo: str, key: str) -> None:
        rows = reach.setdefault(page, {}).setdefault(where, [])
        if rows is not True and [repo, key] not in rows:
            rows.append([repo, key])

    for page in pages:
        for area in page["areas"]:
            for system in area["systems"]:
                one = slices.setdefault(slice_key(area["name"], system["name"]), Slice(area["name"], system["name"]))
                tables = list(_tables(system))
                drawn: dict[str, Any] = {
                    "build": page["new"], "old": page["old"], "tables": tables,
                    "size": RENDERED_PER_BYTE * len(json.dumps(tables, ensure_ascii=False).encode("utf-8")),
                }
                if system.get("arrived"):
                    drawn["arrived"] = True
                one.builds.append(drawn)
                reach.setdefault((SYSTEM, system["name"]), {})[one.key] = True
                for table in tables:
                    repo = table.get("repository")
                    if not repo:
                        continue
                    for kind in KINDS:
                        for row in table.get(kind, []):
                            key = str(row["key"])
                            for entity in named(row["name"]):
                                add(entity, one.key, repo, key)
                                if (repo, key) not in own.setdefault(entity, []):
                                    own[entity].append((repo, key))
    return History([page["new"] for page in pages], slices, reach, own)


def entities(data: Mapping[str, Any], names: Names) -> dict[tuple[str, str], list[tuple[str, str]]]:
    """Every row of a build's data that is an entity, by its kind and the page title it is drawn as.

    A published repository whose style declares the namespace of its keys
    (:attr:`RowStyle.names`, an item or a monster) draws each row as that
    entity's display template, named as the changelog names it: the game's
    name for the row, or a card's own name where the item table gives none.
    """
    published = gameplay()
    found: dict[tuple[str, str], list[tuple[str, str]]] = {}
    for path, rows in data.items():
        repo = path.rpartition("/")[2]
        style = style_for(repo)
        kind = KIND.get(style.names) if style.names and heading_kind(style) is DISPLAY.get(style.names) else None
        if repo not in published or kind is None or not isinstance(rows, Mapping):
            continue
        for key, row in rows.items():
            name = style.name_of(row)
            if not name or name == key:
                card = names.card_name(str(key))
                name = "" if card == key else card
            if name:
                found.setdefault((kind, name), []).append((repo, str(key)))
    return found


def _keys(job: tuple[Path, str, frozenset[str]]) -> tuple[str, dict[str, list[str]]]:
    """One archived build's row keys of the named repositories (run in a worker)."""
    root, label, wanted = job
    data = Archive(root).by_label(label).data().values
    return label, {
        path.rpartition("/")[2]: list(rows)
        for path, rows in data.items()
        if path.rpartition("/")[2] in wanted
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


#: The most bytes one History page holds: under the wiki's 2,097,152-byte page
#: limit, with room for the wiki's own re-layout of the JSON.
PART_LIMIT = 1_800_000


def _text(page: Mapping[str, Any]) -> str:
    return json.dumps(page, ensure_ascii=False, indent=1) + "\n"


def _bucket(repository: str, key: str, parts: int) -> int:
    """Which part (1 to ``parts``) holds a row: by its repository and key, the same on every run."""
    return zlib.crc32(f"{repository}|{key}".encode()) % parts + 1


def _parted(page: Mapping[str, Any], parts: int) -> list[dict[str, Any]]:
    """A slice's page as ``parts`` pages, each holding the rows whose key falls in it."""
    out = []
    for part in range(1, parts + 1):
        builds = []
        for build in page["builds"]:
            tables = []
            for table in build["tables"]:
                kept = {
                    side: [row for row in table.get(side, []) if _bucket(table.get("repository", ""), str(row.get("key")), parts) == part]
                    for side in ("new", "changed", "removed")
                }
                if any(kept.values()):
                    tables.append({**{k: v for k, v in table.items() if k not in kept}, **{k: v for k, v in kept.items() if v}})
            if tables:
                builds.append({**build, "tables": tables})
        out.append({**page, "builds": builds, "part": part, "parts": parts})
    return out


def _split_slices(pages: Mapping[str, dict[str, Any]]) -> tuple[dict[str, dict[str, Any]], dict[str, int]]:
    """Each slice page under :data:`PART_LIMIT` as it is, and each larger one as parts
    ``<slice>/1`` to ``/N`` split by row key: the pages to write, and each split slice's parts."""
    written: dict[str, dict[str, Any]] = {}
    split: dict[str, int] = {}
    for where, page in pages.items():
        if len(_text(page).encode()) <= PART_LIMIT:
            written[where] = page
            continue
        parts = -(-len(_text(page).encode()) // PART_LIMIT) + 1
        while True:
            pieces = _parted(page, parts)
            if all(len(_text(one).encode()) <= PART_LIMIT for one in pieces):
                break
            parts += 1
        split[where] = parts
        for one in pieces:
            written[f"{where}/{one['part']}"] = one
    return written, split


def _index_parts(index: dict[str, Any], split: Mapping[str, int]) -> dict[str, Any]:
    """The index with each split slice named by its parts: a whole-slice reader reads
    every part, a reader of some rows only the parts holding them."""
    for kind, pages in index.items():
        if not isinstance(pages, dict) or kind == "_generated":
            continue
        for entry in pages.values():
            if not isinstance(entry, dict) or "slices" not in entry:
                continue
            slices: dict[str, Any] = {}
            for where, wanted in entry["slices"].items():
                parts = split.get(where)
                if not parts:
                    slices[where] = wanted
                elif wanted is True:
                    slices.update({f"{where}/{k}": True for k in range(1, parts + 1)})
                else:
                    for row in wanted:
                        slices.setdefault(f"{where}/{_bucket(row[0], str(row[1]), parts)}", []).append(row)
            entry["slices"] = slices
    return index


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
    pages, split = _split_slices({f"{one.area}/{one.system}": one.page(newest) for one in history.slices.values()})
    for where, page in pages.items():
        path = root / where / "data.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(_text(page), encoding="utf-8", newline="\n")
        written.append(path)
    path = root / "data.json"
    root.mkdir(parents=True, exist_ok=True)
    path.write_text(_text(_index_parts(history.index(introduced), split)), encoding="utf-8", newline="\n")
    written.append(path)
    return written


def from_archive(
    archive: Archive, exported_root: Path, newest: ArchivedVersion, names: Names,
    order: Sequence[str] | None = None,
) -> tuple[History, Introduced]:
    """The History from every build page written under ``exported_root`` up to ``newest``,
    with every entity of ``newest``'s data and each one's introducing build.

    A build whose changelog page has not been written is not in the History: it
    joins when its page is (``wiki-changes <old> <build>``).
    """
    order = list(order or [entry.label for entry in archive.in_build_order()])
    upto = order[: order.index(newest.label) + 1] if newest.label in order else order
    pages = []
    for label in reversed(upto):
        path = folder_of(exported_root / label, Tree.CHANGES) / DATA_FILE
        if generated_files.exists(path):
            pages.append(json.loads(generated_files.read_bytes(path)))
    history = build(pages).with_entities(entities(newest.data().values, names))
    return history, introduced(archive, history.repositories())


def articles(wiki: Wiki, titles: Iterable[str]) -> dict[str, str]:
    """The article each system title leads to, where it is a redirect: its
    target, or ``""`` where the target is not an article (``Category:NPC``).

    A system whose game name is not its article's title (``Deathnote``, the wiki's
    ``Death Note``) is drawn on that article, merged with whatever else is filed
    there: one History per page.
    """
    found = {}
    for title, text in _texts(wiki, titles).items():
        match = REDIRECT.match(text or "")
        if match:
            target = match.group(1).strip().replace("_", " ")
            found[title] = "" if ":" in target else target
    return found


def _texts(wiki: Wiki, titles: Iterable[str]) -> dict[str, str | None]:
    asked = list(dict.fromkeys(titles))
    texts: dict[str, str | None] = {}
    for at in range(0, len(asked), BATCH):
        texts.update(wiki.read_many(asked[at : at + BATCH]))
    return texts


def subpage_title(title: str) -> str:
    """A system's History subpage: ``Spelunking/History``."""
    return f"{title}/History"


def subpage_text(title: str) -> str:
    """What a History subpage holds: the footer's call for its article."""
    return f"{{{{History|page={title}}}}}\n"


def rooms(wiki: Wiki, titles: Iterable[str]) -> dict[str, int]:
    """Each system article's room for its History: the include cap, less what the
    article renders to without its History call, less :data:`MARGIN`.

    A system whose whole History does not fit draws its newest build and links
    its History subpage (:meth:`History.subpages`), so a page already near the
    cap (Spelunking renders 1,960,959 of 2,097,152 bytes without one) never
    stops expanding.
    An article that does not exist is left out, and its footer draws everything.
    """
    drawn = {title: CALL.sub("", text) for title, text in _texts(wiki, titles).items() if text}
    # Each is a render, paced as every render is; side by side, the server's answer is not waited for alone.
    with ThreadPoolExecutor(RENDERING) as pool:
        used = list(pool.map(wiki.include_size, drawn, drawn.values()))
    return {title: max(0, INCLUDE_CAP - size - MARGIN) for title, size in zip(drawn, used, strict=True)}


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

