"""A build's changelog data page: its systems by place, what it holds back, and the files written for it."""

from __future__ import annotations

import json
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path
from typing import Any

from idleonwikibot.core.diff.changelog.pages import PatchPages
from idleonwikibot.core.diff.data import ExportDiff
from idleonwikibot.core.diff.subjects import UNRESOLVED, Names
from idleonwikibot.core.export.run import PROBLEMS
from idleonwikibot.core.store.archived_version import ArchivedVersion
from idleonwikibot.core.wiki import changes
from idleonwikibot.core.wiki.changelog_page.marking import marking, published_in
from idleonwikibot.core.wiki.changelog_page.restated import without_restated
from idleonwikibot.core.wiki.changelog_page.rows import cards_kept, system
from idleonwikibot.core.wiki.changelog_page.titles import (
    BUILDS_FILE,
    BUILDS_TITLE,
    DATA_FILE,
    HELD_FILE,
    SPLIT_FILE,
    _split_record,
    area_text,
    area_title,
    data_title,
    former_name,
    page_text,
    page_title,
    split_text,
    unit_text,
    unit_title,
)
from idleonwikibot.repos._core import places
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.views.picture_index import PictureIndex


@cache
def _placed() -> dict[str, places.Placed]:
    """Every registered repository's place, by class name."""
    found: dict[str, places.Placed] = {}
    for one in all_repositories():
        try:
            found[one.__name__] = places.place_of(one)
        except places.PlaceError:
            continue
    return found


def place(slug: str, folder: str = "") -> tuple[str, ...]:
    """A table's place, ``("World 6", "Sneaking", "Jade Emporium")``: the registry's,
    or its export folder's for a repository the registry does not hold."""
    placed = _placed().get(slug)
    if placed is not None:
        return placed.parts
    parts = tuple(one for one in folder.split("/") if one) or ("General",)
    return parts if len(parts) > 1 else (parts[0], parts[0])


def _word(one: str) -> str:
    one = one.lower()
    return one[:-1] if one.endswith("s") else one


def short_name(title: str, at: tuple[str, ...]) -> str:
    """A table's name under its place: the leading words the place already says
    are dropped (``Jade Emporium Order`` under Jade Emporium is ``Order``; a word
    matches its plural), never every word."""
    said = {_word(one) for part in at[1:] for one in part.split()}
    parts = title.split()
    start = 0
    while start < len(parts) - 1 and _word(parts[start]) in said:
        start += 1
    return " ".join(parts[start:])


def places_with_rows(rows: Mapping[str, int]) -> frozenset[tuple[str, ...]]:
    """Every system and subsystem (``(area, system)``, ``(area, system, subsystem)``)
    where some repository, plumbing included, has rows."""
    found: set[tuple[str, ...]] = set()
    for name, placed in _placed().items():
        if rows.get(name):
            found.add(placed.parts[:2])
            found.add(placed.parts[:3])
    return frozenset(found)


def _ordered(names: Iterable[str], order: Iterable[str]) -> list[str]:
    """``names`` in ``order``; one it does not list goes last, in the order met."""
    at = {one: index for index, one in enumerate(order)}
    return sorted(names, key=lambda one: at.get(one, len(at)))


def _node(
    name: str, at: tuple[str, ...], tables: list[dict[str, Any]], existed: frozenset[tuple[str, ...]] | None
) -> dict[str, Any]:
    out: dict[str, Any] = {"name": name}
    if existed is not None and at not in existed:
        out["arrived"] = True
    if tables:
        out["tables"] = sorted(tables, key=lambda one: not one.get("arrived"))
    return out


def _nested(tables: list[dict[str, Any]], existed: frozenset[tuple[str, ...]] | None) -> list[dict[str, Any]]:
    """Tables grouped area -> system -> subsystem, in ``places.toml``'s order.

    A table the newer build brings leads its group. A system or subsystem none of
    whose repositories had rows on the older build is marked ``arrived``;
    ``existed`` is ``None`` where the older build's rows are not known.
    """
    grouped: dict[str, dict[str, dict[str, list[dict[str, Any]]]]] = {}
    for one in tables:
        at = one["place"]
        below = at[2] if len(at) > 2 else ""
        grouped.setdefault(at[0], {}).setdefault(at[1], {}).setdefault(below, []).append(one)
    known = {one.name: one for one in places.areas()}
    out = []
    for area_name in _ordered(grouped, known):
        order = known[area_name].systems if area_name in known else {}
        systems = []
        for system_name in _ordered(grouped[area_name], order):
            under = grouped[area_name][system_name]
            drawn = _node(system_name, (area_name, system_name), under.get("", []), existed)
            subsystems = [
                _node(one, (area_name, system_name, one), under[one], existed)
                for one in _ordered((one for one in under if one), order.get(system_name, ()))
            ]
            if subsystems:
                drawn["subsystems"] = subsystems
            systems.append(drawn)
        out.append({"name": area_name, "systems": systems})
    return out


@dataclass
class Built:
    """One build's data page, and what was left off it."""

    page: dict[str, Any]
    held: dict[str, str]
    undecided: list[str]
    tables: int
    #: Builds whose problems were not recorded, so nothing could be held for them.
    unchecked: list[str] = field(default_factory=list)


def data_page(
    pages: PatchPages,
    diff: ExportDiff,
    held_back: Mapping[str, str],
    export: Mapping[str, Any] | None = None,
    pictures: PictureIndex | None = None,
    arrived: frozenset[str] = frozenset(),
    names: Names = UNRESOLVED,
    existed: frozenset[tuple[str, ...]] | None = None,
    holding: Mapping[str, int] | None = None,
) -> Built:
    """The build's data page: areas -> systems -> subsystems -> tables, in ``places.toml``'s order.

    Each table is one repository's rows, named without its place's words, with
    its full name (``table``) and its place. A table the newer build brings is
    marked ``arrived`` and leads its group.

    Args:
        pages: The patch as the changelog's pages (whole values, names resolved).
        diff: The data comparison the pages were built from, for whole rows.
        held_back: The repositories :func:`held` holds back.
        arrived: The repositories with no rows on the older build.
        existed: The places with rows on the older build (:func:`places_with_rows`),
            for marking a system the newer build brings; ``None`` marks none.
        holding: The rows of each repository either build holds, for :func:`published_in`.
    """
    repos = {one.name: one for one in diff.repos}
    published = published_in(holding or {})
    tables: list[dict[str, Any]] = []
    undecided: set[str] = set()
    for page in pages.data:
        if page.slug not in published or page.slug in held_back or page.slug not in repos:
            continue
        drawn = system(page, repos[page.slug], undecided, export, pictures, names, (pages.old_version, pages.new_version))
        if drawn is None:
            continue
        if page.slug in arrived:
            drawn = cards_kept(drawn)
        at = place(page.slug, page.category)
        title = marking().title_of(page.slug)
        drawn = {
            **drawn, "name": title or short_name(page.title, at), "table": title or page.title, "place": list(at),
            "repository": page.slug,
        }
        if page.slug in arrived:
            drawn["arrived"] = True
        tables.append(drawn)
    tables, was = without_restated(tables), former_name(pages.new_version)
    return Built(
        page={
            "_generated": {"from": pages.new_version},
            "old": changes.wiki_label(pages.old_version),
            "new": changes.wiki_label(pages.new_version),
            **({"was": was} if was else {}),
            "areas": _nested(tables, existed),
        },
        held=dict(held_back),
        undecided=sorted(undecided),
        tables=len(tables),
    )


def problems_of(version: ArchivedVersion) -> dict[str, list[str]] | None:
    """The problems a capture recorded by repository, or ``None`` where it kept none."""
    for path in (version.directory / PROBLEMS, *sorted((version.directory / "exported").glob(f"*/{PROBLEMS}"))):
        if path.is_file():
            return dict(json.loads(path.read_text(encoding="utf-8")))
    return None


def row_counts(version: ArchivedVersion) -> dict[str, int]:
    """Each repository's row count in a capture, by class name."""
    return {
        key.rpartition("/")[2]: len(rows)
        for key, rows in version.data().values.items()
    }


def write(root: Path, built: Built, year: str = "") -> Path:
    """The data page and the held repositories, into a changelog tree.

    The page says the ``year`` its build was published, whose notes page holds the entries added by hand.

    A split an earlier run recorded is removed: whether this page splits is
    measured again.
    """
    root.mkdir(parents=True, exist_ok=True)
    (root / SPLIT_FILE).unlink(missing_ok=True)
    (root / BUILDS_FILE).unlink(missing_ok=True)
    (root / HELD_FILE).write_text(json.dumps(built.held, indent=1) + "\n", encoding="utf-8", newline="\n")
    path = root / DATA_FILE
    path.write_text(json.dumps({"year": year, **built.page} if year else built.page, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    return path


def written(root: Path, build: str) -> list[tuple[str, str]]:
    """What a changelog tree sends, in order: the data page, then the pages drawing it.

    A build split by area (:data:`SPLIT_FILE`) sends its contents page and one
    page per area.
    """
    path = root / DATA_FILE
    if not path.is_file():
        return []
    data = [(data_title(build), path.read_text(encoding="utf-8"))]
    if (root / BUILDS_FILE).is_file():
        data.append((BUILDS_TITLE, (root / BUILDS_FILE).read_text(encoding="utf-8")))
    record = _split_record(root)
    if record is None:
        return [*data, (page_title(build), page_text(build))]
    pages = [*data, (page_title(build), split_text(build))]
    for area in record["areas"]:
        units = record["units"].get(area)
        pages.append((area_title(build, area), area_text(build, area, units_paged=bool(units))))
        for unit, parts in (units or {}).items():
            pages.append((unit_title(build, area, unit), unit_text(build, area, unit, parts=parts if parts > 1 else 0)))
            if parts > 1:
                pages += [(unit_title(build, area, unit, k), unit_text(build, area, unit, part=k)) for k in range(1, parts + 1)]
    return pages


def held_written(root: Path) -> dict[str, str]:
    """The repositories a written tree held back, or none where it records none."""
    path = root / HELD_FILE
    return dict(json.loads(path.read_text(encoding="utf-8"))) if path.is_file() else {}
