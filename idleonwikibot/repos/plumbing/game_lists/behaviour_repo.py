"""The behaviour catalogue, out of the file the editor wrote it to."""

from __future__ import annotations

from typing import Any

from idleonwikibot.models.plumbing.game_lists.behaviour import (
    Behaviour,
    BehaviourBlock,
    BehaviourEvent,
    BehaviourSetting,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class BehaviourRepo(Repository[Behaviour]):
    """Every behaviour script, keyed by its name.

    Decoded from ``behaviors.mbs`` -- see `core.extract.behaviours`. It is the
    game's own account of what each script can be configured with and what it
    answers to, and it is the only thing that can put a name to a value a map
    carries: a map lists its behaviours' settings by the per-script ids this
    holds.

    **Nothing in it names anything the game stores.** A setting's id is unique
    within its own script, so a name here that matches a save container is a
    script that reads it, not a name for a slot of it.
    """

    sections = ("_behaviours",)
    place = Place("Game Lists")

    def build(self) -> None:
        for row in self.section("_behaviours"):
            self.add(str(row["name"]), _behaviour(row))


def _settings(row: dict[str, Any]) -> dict[str, BehaviourSetting]:
    """A script's settings, keyed by the name the editor showed.

    Unique within a script on every build measured. A repeat would be two
    settings under one name, and the first is kept rather than the last so that
    the id a map's configured value names still resolves.
    """
    found: dict[str, BehaviourSetting] = {}
    for one in row.get("attributes") or []:
        found.setdefault(str(one.get("fullName", "")), _setting(one))
    return found


def _behaviour(row: dict[str, Any]) -> Behaviour:
    return Behaviour(
        id=row["id"],
        name=row["name"],
        classname=row.get("classname", ""),
        package=row.get("package", ""),
        type=row.get("type", ""),
        actor_id=row.get("actorId", 0),
        scene_id=row.get("sceneId", 0),
        description=row.get("description", ""),
        draw_order=row.get("drawOrder", 0),
        settings=_settings(row),
        events=[_event(one) for one in row.get("events") or []],
        blocks=[_block(one) for one in row.get("blocks") or []],
    )


def _setting(row: dict[str, Any]) -> BehaviourSetting:
    return BehaviourSetting(
        id=row["id"],
        full_name=row.get("fullName", ""),
        name=row.get("name", ""),
        type=row.get("type", ""),
        order=row.get("order", 0),
        hidden=row.get("hidden", False),
        description=row.get("description", ""),
        dropdown=row.get("dropdown", ""),
    )


def _event(row: dict[str, Any]) -> BehaviourEvent:
    return BehaviourEvent(
        id=row["id"],
        name=row.get("name", ""),
        display_name=row.get("displayName", ""),
        order=row.get("order", 0),
        enabled=row.get("enabled", True),
        repeats=row.get("repeats", False),
    )


def _block(row: dict[str, Any]) -> BehaviourBlock:
    return BehaviourBlock(
        id=row["id"], block_id=row.get("blockId", 0), type=row.get("type", "")
    )
