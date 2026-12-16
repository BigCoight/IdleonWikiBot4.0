"""An event box's loot table as a page draws it, from `EventBoxTableRepo`.

The repository folds the box's leaves (:mod:`repos.misc.event_box_fold`); this
names what it holds: items and monsters by the names the page's build prints,
and the maps a box cannot be opened on by the box's own build.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.types import whole_or_float
from idleonwikibot.models.events.event_box_table import (
    BoxAmount,
    BoxCounts,
    BoxRow,
    EventBoxTable,
)
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos.events.event_box_fold import BoxRefused
from idleonwikibot.repos.events.event_box_idle_table_repo import EventBoxIdleTableRepo
from idleonwikibot.repos.events.event_box_table_repo import EventBoxTableRepo
from idleonwikibot.repos.general.maps.map_name_repo import MapNameRepo

#: The scene names the opening code tests, as a page names them.
SCENES = {"Colosseum": "the Colosseum"}

__all__ = ["BoxRefused", "box_table", "corrections"]


def box_table(edition: Source, names: Source, box: str, idle: bool = False) -> dict[str, Any]:
    """The loot table of ``box`` as ``edition``'s code opens it.

    Args:
        edition: The build the edition ran in.
        names: The build whose names a page prints.
        box: The box's item id.
        idle: Read the box as opened with no event running.

    Raises:
        BoxRefused: A box the repository refused, or an item id that names no
            item and has no correction.
    """
    table = edition.repo(EventBoxIdleTableRepo if idle else EventBoxTableRepo).get(box)
    if table is None:
        raise BoxRefused(f"{box}: no outcome in {edition.version.version}")
    if table.refused is not None:
        raise BoxRefused(table.refused)
    out: dict[str, Any] = {
        "box": names.item_name(box),
        "boxId": box,
        "milestones": [
            {
                "items": [_named(names, item, box) for item in one.items],
                **_amount(one.amount),
                "from": one.start,
                "to": one.to,
                "once": one.once,
            }
            for one in table.milestones
        ],
        "rows": [_row(names, box, row) for row in table.rows],
    }
    opening = _opening(edition, table)
    if opening:
        out["notOpened"] = opening
    if table.rare is not None:
        rare = table.rare.model_dump(by_alias=True, exclude={"item"})
        out["rare"] = {**rare, **_named(names, table.rare.item, box)}
    if table.once:
        out["oncePerAccount"] = [
            {"items": [_named(names, item, box) for item in one.items], **_amount(one.amount)}
            for one in table.once
        ]
        out["onceWhileEvent"] = table.once_while_event
    if table.override is not None:
        out["override"] = {**_named(names, table.override.item, box), "oneIn": table.override.one_in}
    if table.spawns:
        out["spawns"] = [
            {"id": one.monster, "name": names.enemy_name(one.monster), "chance": float(one.chance)}
            for one in table.spawns
        ]
        out["spawned"] = {key: value.model_dump() for key, value in table.spawned.items()}
    if table.spawn_counts:
        out["spawnCounts"] = [one.model_dump() for one in table.spawn_counts]
    return out


def _row(names: Source, box: str, row: BoxRow) -> dict[str, Any]:
    out: dict[str, Any] = {
        "items": [_named(names, item, box) for item in row.items],
        "chance": float(row.chance) if row.chance is not None else None,
        **_amount(row.amount),
    }
    if row.by_count:
        out["byCount"] = [
            {"counts": [_counts(one) for one in band.counts], **_amount(band.amount)}
            for band in row.by_count
        ]
    return out


def _opening(edition: Source, table: EventBoxTable) -> list[str]:
    """Where the box cannot be opened, in a page's words; a map with no name is left off."""
    maps = {one.id: str(one.name) for one in edition.repo(MapNameRepo).as_list}
    out: list[str] = []
    for one in table.opening:
        if one.scene is not None:
            out.append(f"in {SCENES.get(one.scene, one.scene)}")
        elif one.map is not None and maps.get(one.map):
            out.append(f"in {maps[one.map]}")
    return out


def _amount(amount: BoxAmount) -> dict[str, Any]:
    if amount.low is not None:
        return {"low": whole_or_float(amount.low), "high": whole_or_float(amount.high)}
    return {"quantity": whole_or_float(amount.quantity if amount.quantity is not None else 1)}


def _counts(one: BoxCounts) -> dict[str, Any]:
    if one.after is not None:
        return {"after": one.after, "to": one.to}
    return {"from": one.start, "to": one.to}


def _named(names: Source, item: str, box: str) -> dict[str, Any]:
    """An item as a page names it. **An internal id is never a name on the wiki.**

    An id no item carries -- a build's misspelling -- is drawn as the item a
    ``[[correction]]`` in `event_editions.toml` names, with its note; without
    one the box is refused.

    Raises:
        BoxRefused: An id that names no item and has no correction.
    """
    name = names.item_name(item)
    if name not in ("", item):
        return {"id": item, "name": name}
    fixed = corrections().get(item)
    if fixed is None:
        raise BoxRefused(f"{box}: {item} names no item and has no correction")
    return {"id": fixed["item"], "name": names.item_name(fixed["item"]), "note": fixed["note"]}


def corrections() -> dict[str, dict[str, str]]:
    """``{id the game wrote: {"item", "note"}}`` from `event_editions.toml`."""
    return {
        str(one["wrote"]): {"item": str(one["item"]), "note": str(one["note"])}
        for one in load("event_editions").get("correction", [])
    }

