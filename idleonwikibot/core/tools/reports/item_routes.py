"""Which repositories say where an item comes from, and which merely name one.

Forty-nine of the exported repositories hold an item id somewhere in a row, and
that is the trap this report exists to disarm. `AssetRepo` holds 2,415 of them
because every item has a picture; `SlabItemOrderRepo` holds 1,927 because every
item has a place in the slab. Sweeping for item ids and calling the result
"sources" produces a table that looks comprehensive and tells a reader that a
card drops from its own artwork.

So the sweep does two things and reports them side by side. It finds every
repository that references an item and **which field** carries the id, and joins
that against the verdict written down for each in
``overrides/names/item_routes.toml``. **The mentions are as much the deliverable
as the sources**: a repository named as a mention is one somebody has opened and
decided about, and it is the only thing that stops the next person mining the
art catalogue for drop chances.

A repository that references an item and has no verdict is listed as
unclassified and the run exits non-zero. That is the loud failure the whole
arrangement is for: a new repository has to be decided about, not swept up.

The report also states the coverage the three item repositories reach -- how
many items have no source of any kind, how many have no recorded use, and a
sample of the residue. **The residue is a finding.** An item nobody can trace is
better published than filled with a plausible guess.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.extract.grants import GRANTS, SEARCHED
from idleonwikibot.repos._core.base import AnyRepository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.overrides import ItemRoute, RouteVerdict, item_routes
from idleonwikibot.repos._core.registry import all_repositories
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.items.det_drops_repo import DetDropsRepo
from idleonwikibot.repos.items.item_code_grant_repo import ItemCodeGrantRepo
from idleonwikibot.repos.items.item_repo import ItemRepo
from idleonwikibot.repos.items.item_source_repo import ItemSourceRepo
from idleonwikibot.repos.items.item_usage_repo import ItemUsageRepo

REPORT = paths.REPORTS_ROOT / "item-routes.md"

#: The repositories the item id *is* the subject of. Every row of each is an
#: item, so a sweep reports them as referencing all 2,461 and says nothing.
ITEM_CORE = frozenset(
    {
        "ItemRepo",
        "ItemDetailRepo",
        "SpecificItemRepo",
        "ItemSourceRepo",
        "ItemUsageRepo",
        "DetDropsRepo",
    }
)

#: How many unaccounted items the report prints by name. Enough to see the shape
#: of what is missing, few enough that nobody mistakes it for the list.
SAMPLE = 25

#: Marks on an item that mean the game never meant to ship it. Counted apart so
#: the honest residue is not padded with rows nobody can obtain by design.
PLACEHOLDERS = ("DONTFILL", "FILLER", "ERROR")


@dataclass(frozen=True, slots=True)
class Reference:
    """One repository's item ids, and the fields they were found in."""

    repository: str
    items: frozenset[str]
    #: Field path to the ids found there, e.g. ``drops[].item``. ``<key>`` is the
    #: row key itself.
    fields: dict[str, frozenset[str]]


def _walk(value: Any, path: str, items: frozenset[str], found: dict[str, set[str]]) -> None:
    """Collect every string in ``value`` that is an item id, by field path."""
    if isinstance(value, str):
        if value in items:
            found.setdefault(path, set()).add(value)
    elif isinstance(value, dict):
        for key, inner in value.items():
            _walk(inner, f"{path}.{key}" if path else str(key), items, found)
    elif isinstance(value, list):
        for inner in value:
            _walk(inner, f"{path}[]", items, found)


def references(version: Version, items: frozenset[str]) -> list[Reference]:
    """Every repository that names an item, and the fields that name it.

    Repositories whose sections this version does not hold are left out rather
    than reported as referencing nothing, which on an old capture would be most
    of the report.
    """
    loader = Loader.for_version(version)
    found: list[Reference] = []
    for repo_cls in all_repositories():
        if repo_cls.__name__ in ITEM_CORE or not repo_cls(version).sections_present():
            continue
        repo: AnyRepository = loader.get(repo_cls)
        fields: dict[str, set[str]] = {}
        for key, row in repo.items():
            if key in items:
                fields.setdefault("<key>", set()).add(key)
            _walk(row.model_dump(by_alias=True, mode="json"), "", items, fields)
        if not fields:
            continue
        found.append(
            Reference(
                repository=repo_cls.__name__,
                items=frozenset().union(*fields.values()),
                fields={name: frozenset(ids) for name, ids in fields.items()},
            )
        )
    found.sort(key=lambda one: (-len(one.items), one.repository))
    return found


@dataclass(frozen=True, slots=True)
class Coverage:
    """What the three item repositories reach, and what they do not."""

    items: frozenset[str]
    sourced: frozenset[str]
    used: frozenset[str]
    #: Items the game marks as never meant to ship.
    placeholders: frozenset[str]

    @property
    def unsourced(self) -> frozenset[str]:
        return self.items - self.sourced

    @property
    def unused(self) -> frozenset[str]:
        return self.items - self.used

    @property
    def unaccounted(self) -> frozenset[str]:
        """Items with no source that are not placeholders."""
        return self.unsourced - self.placeholders


def coverage(version: Version) -> Coverage:
    """How much of the item list the three repositories account for.

    An item counts as sourced if either `ItemSourceRepo` or `DetDropsRepo` reaches
    it. They disagree by design -- the shared drop tables reach one and not the
    other -- and counting only the first would report a gap that is a routing
    difference rather than a missing source.
    """
    loader = Loader.for_version(version)
    items = loader.get(ItemRepo)
    sources = loader.get(ItemSourceRepo)
    drops = loader.get(DetDropsRepo)
    uses = loader.get(ItemUsageRepo)

    every = frozenset(items.by_key)
    sourced: set[str] = set()
    used: set[str] = set()
    placeholders: set[str] = set()
    for key in every:
        source = sources.get(key)
        drop = drops.get(key)
        if (source is not None and source.sources) or (drop is not None and drop.sources):
            sourced.add(key)
        use = uses.get(key)
        if use is not None and use.uses:
            used.add(key)
        item = items.get(key)
        shown = str(getattr(item, "display_name", "") or "").upper()
        if any(mark in shown or mark in key.upper() for mark in PLACEHOLDERS):
            placeholders.add(key)
    return Coverage(
        items=every,
        sourced=frozenset(sourced),
        used=frozenset(used),
        placeholders=frozenset(placeholders),
    )


def _code_search(version: Version) -> list[str]:
    """What the search of the bundle's own code found, and what it did not.

    **The calls that found nothing are the point of the table.** A route that
    pays nothing is a route nobody need try again, and a search reported only by
    its wins reads as though nothing else was tried.
    """
    grants = Loader.for_version(version).get(ItemCodeGrantRepo)
    reached: dict[str, set[str]] = {name: set() for name in GRANTS}
    calls: dict[str, int] = dict.fromkeys(GRANTS, 0)
    for row in grants.as_list:
        for grant in row.grants:
            reached.setdefault(grant.call, set()).add(str(row.item))
            calls[grant.call] = calls.get(grant.call, 0) + 1
    return [
        "## The code search",
        "",
        "| Call | Entries | Items |",
        "| --- | ---: | ---: |",
        *(
            f"| `{name}` | {calls.get(name, 0)} | {len(reached.get(name, set()))} |"
            for name in GRANTS
        ),
        "",
        "**Looked at and rejected.** Each of these reads like giving something"
        " and does not, and they are listed so the next reader does not repeat"
        " the search that found them:",
        "",
        *(f"- `{name}` -- {why}" for name, why in SEARCHED),
        "",
    ]


def unclassified(found: list[Reference], routes: dict[str, ItemRoute]) -> list[str]:
    """Repositories that name an item and have no verdict written down."""
    return sorted(one.repository for one in found if one.repository not in routes)


def _table(
    found: list[Reference], routes: dict[str, ItemRoute], verdict: RouteVerdict
) -> list[str]:
    """One markdown table of every repository carrying ``verdict``."""
    chosen = [
        one
        for one in found
        if one.repository in routes and routes[one.repository].verdict is verdict
    ]
    if not chosen:
        return []
    return [
        "| Repository | Items | Field | Why |",
        "| --- | ---: | --- | --- |",
        *(
            f"| `{one.repository}` | {len(one.items)} | "
            f"`{routes[one.repository].fields}` | {routes[one.repository].reason} |"
            for one in chosen
        ),
        "",
    ]


def _coverage_table(reach: Coverage) -> list[str]:
    return [
        "## Coverage",
        "",
        "| | |",
        "| --- | ---: |",
        f"| items | {len(reach.items)} |",
        f"| with a source | {len(reach.sourced)} |",
        f"| **with no source** | **{len(reach.unsourced)}** |",
        f"| of those, placeholders | {len(reach.unsourced & reach.placeholders)} |",
        f"| **genuinely unaccounted** | **{len(reach.unaccounted)}** |",
        f"| **with no recorded use** | **{len(reach.unused)}** |",
        "",
    ]


def _unclassified_section(missing: list[str]) -> list[str]:
    if not missing:
        return []
    return [
        "## Unclassified",
        "",
        "**These name an item and have no verdict.** Add an entry to"
        " `overrides/names/item_routes.toml` naming the field and saying what it"
        " means. Until then nothing may mine them.",
        "",
        *(f"- `{name}`" for name in missing),
        "",
    ]


def _residue_section(reach: Coverage) -> list[str]:
    return [
        "## The residue",
        "",
        f"**{len(reach.unaccounted)} items have no source and are not"
        " placeholders.** They are published rather than filled: a source nobody"
        " can trace to a route is worse than none. The first"
        f" {SAMPLE}, alphabetically:",
        "",
        *(f"- `{name}`" for name in sorted(reach.unaccounted)[:SAMPLE]),
        "",
    ]


def render(
    label: str,
    found: list[Reference],
    routes: dict[str, ItemRoute],
    reach: Coverage,
    search: list[str],
) -> str:
    """The whole page, in the order a reader needs it: what is claimed, then why."""
    mentions = sum(
        1
        for one in found
        if one.repository in routes
        and routes[one.repository].verdict is RouteVerdict.Mention
    )
    lines = [
        f"# Where a thing comes from -- {label}",
        "",
        f"**{len(found)} repositories name an item id, and {mentions} of them are"
        " not saying where it comes from.** That is what the tables below are for:"
        " a repository listed as a mention is one somebody has opened and decided"
        " about, which is the only thing that stops the next reader mining the art"
        " catalogue for drop chances.",
        "",
        *_coverage_table(reach),
        *_unclassified_section(unclassified(found, routes)),
    ]
    for verdict, heading in (
        (RouteVerdict.Source, "Sources"),
        (RouteVerdict.SourceAndUse, "Both a source and a use"),
        (RouteVerdict.Use, "Uses"),
        (RouteVerdict.Mention, "Mentions -- a reference, and not a route"),
    ):
        table = _table(found, routes, verdict)
        if table:
            lines += [f"## {heading}", "", *table]
    lines += search
    lines += _residue_section(reach)
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", default="1.20d")
    parser.add_argument("--sections-root", type=Path, default=paths.SECTIONS_ROOT)
    parser.add_argument("--out", type=Path, default=REPORT)
    args = parser.parse_args(argv)

    version = Version(args.version, args.sections_root)
    routes = item_routes()
    items = frozenset(Loader.for_version(version).get(ItemRepo).by_key)
    found = references(version, items)
    reach = coverage(version)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(
        render(args.version, found, routes, reach, _code_search(version)),
        encoding="utf-8",
    )

    for verdict in RouteVerdict:
        count = sum(
            1
            for one in found
            if one.repository in routes and routes[one.repository].verdict is verdict
        )
        print(f"{verdict.value:16} {count:>4}")
    missing = unclassified(found, routes)
    print(f"{'unclassified':16} {len(missing):>4}" + (f"  {missing}" if missing else ""))
    print(f"{'no source':16} {len(reach.unsourced):>4}")
    print(f"{'unaccounted':16} {len(reach.unaccounted):>4}")
    print(f"{'no use':16} {len(reach.unused):>4}")
    print(f"written to {args.out}")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
