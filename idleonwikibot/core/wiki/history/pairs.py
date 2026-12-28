"""One compared pair of builds as the History reads it: drawn once, from its stored change alone."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

from idleonwikibot.core.diff import stored_change
from idleonwikibot.core.diff.data import RepoDiff
from idleonwikibot.core.diff.stored_change import Stored
from idleonwikibot.core.wiki import changelog_store
from idleonwikibot.core.wiki.history.left_out import kept_table
from idleonwikibot.core.wiki.history.limited import Slot, slots_changed
from idleonwikibot.core.wiki.history.shapes import (
    SIDES,
    Entry,
    Page,
    SourceChange,
    objects,
    tables,
    text,
)
from idleonwikibot.core.wiki.history.sources import source_changes
from idleonwikibot.core.wiki.history.subject import claimed
from idleonwikibot.overrides.constants import bot_parameter
from idleonwikibot.repos._core.overrides import wiki_names
from idleonwikibot.views.picture_index import PictureIndex

#: Pairs drawn at once.
WORKERS = bot_parameter(5, why="each worker holds one pair's rows, and drawing is all processor")

#: The kind of the article an entity's row is claimed for, by the row: ``repository``, ``key``.
type Row = tuple[str, str]


@dataclass
class DrawnTable:
    """One table of the pair, filed under its area and system."""

    area: str
    system: str
    entry: Entry


@dataclass
class Pair:
    """What the History keeps of one pair."""

    old: str
    new: str
    tables: list[DrawnTable] = field(default_factory=list[DrawnTable])
    #: The systems the newer build brings, as ``(area, system)``.
    arrived: list[tuple[str, str]] = field(default_factory=list[tuple[str, str]])
    #: The keys each repository gained.
    added: dict[str, list[str]] = field(default_factory=dict[str, list[str]])
    #: The repositories the older build held rows of.
    held: frozenset[str] = frozenset()
    #: The rows a claim draws on articles of their own.
    claims: dict[Row, Page] = field(default_factory=dict[Row, Page])
    #: Each item's sources that changed, by the item's key.
    sources: dict[str, list[SourceChange]] = field(default_factory=dict[str, list[SourceChange]])
    slots: list[Slot] = field(default_factory=list[Slot])
    #: The code each repository was compared with, ``{}`` where the pair recorded none.
    codes: dict[str, str] = field(default_factory=dict[str, str])


def _claims(repo: RepoDiff) -> dict[Row, Page]:
    return {(repo.name, key): page for key, row in repo.rows.items() if (page := claimed(repo.name, key, row)) is not None}


def pair_of(stored: Stored, pictures: PictureIndex | None = None, named: Mapping[str, str] | None = None) -> Pair:
    """A stored change as the History keeps it; ``named`` gives an item the newest build's name by key."""
    names = dict(named or {})

    def item(key: str) -> str:
        return wiki_names().get(f"item:{key}") or names.get(key) or stored.names.get(f"item:{key}") or key

    pair = Pair(stored.old, stored.new, held=frozenset(name for name, count in stored.rows_before.items() if count), codes=stored.code_digests)
    page: Entry = changelog_store.draw(stored, pictures, names).page
    for area in objects(page.get("areas")):
        for system in objects(area.get("systems")):
            where = (text(area, "name"), text(system, "name"))
            if system.get("arrived") is True:
                pair.arrived.append(where)
            pair.tables += [DrawnTable(*where, kept) for one in tables(system) if (kept := kept_table(one)) is not None]
    drawn = {text(one.entry, "repository") for one in pair.tables}
    for repo in stored.diff.repos:
        if repo.name in drawn:
            pair.added[repo.name] = list(repo.added)
            pair.claims.update(_claims(repo))
    pair.sources = source_changes(stored, item)
    pair.slots = slots_changed(stored)
    return pair


def _read(job: tuple[Path, str, str, str, Path, dict[str, str]]) -> Pair | None:
    root, old, new, pictured, exported_root, named = job
    stored = stored_change.load(root, old, new)
    if stored is None:
        return None
    return pair_of(stored, PictureIndex.load(pictured, exported_root) if pictured else None, named)


def read_pairs(
    exported_root: Path, order: Sequence[str], named: Mapping[str, str], pictured: str = "", workers: int = WORKERS,
) -> tuple[list[Pair], list[str]]:
    """Every stored pair of the builds in ``order``, oldest first, and each pair no stored change answers.

    Args:
        named: Each item's name in the newest build, by key.
        pictured: The build whose picture index draws the rows; ``""`` draws none.
    """
    root = stored_change.root_of(exported_root)
    couples = list(zip(order[:-1], order[1:], strict=True))
    jobs = [(root, old, new, pictured, exported_root, dict(named)) for old, new in couples]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        read = list(pool.map(_read, jobs, chunksize=4))
    missing = [f"{old} -> {new}" for (old, new), one in zip(couples, read, strict=True) if one is None]
    return [one for one in read if one is not None], missing


def rows_of(table: Entry) -> list[tuple[str, Entry]]:
    """A table's rows, each with its side."""
    return [(side, row) for side in SIDES for row in objects(table.get(side))]
