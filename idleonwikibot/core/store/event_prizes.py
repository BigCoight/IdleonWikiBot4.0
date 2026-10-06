"""What one build's events hand out: each box's table and the live minigame's prizes.

A history subject (:mod:`core.store.history`): the next edition rewrites a box's
branch and the minigame's chain in place, so **what a past edition gave is known
only from a build that ran it**. A record holds, by build:

- ``boxes`` -- each box's loot table, folded as `EventBoxTableRepo` folds it
  (:mod:`repos.misc.event_box_fold`), ids only;
- ``minigame`` -- the live chain's tiers, best first: the chance and the items.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from pydantic import BaseModel

from idleonwikibot.core.extract.facts import Fact, FactNotFound
from idleonwikibot.facts.misc.event_boxes import EVENT_BOXES
from idleonwikibot.facts.misc.event_minigames import EVENT_SCREEN
from idleonwikibot.repos.misc.event_box_facts import outcomes_of
from idleonwikibot.repos.misc.event_box_fold import fold
from idleonwikibot.repos.misc.event_minigame_prize_facts import prizes_of

#: The code facts' section.
FACTS = "_customblocks"

#: The section whose keys are the build's monsters, which a spawning leaf names.
MONSTERS = "scripts.MonsterDefinitions"


def value(facts: dict[str, Any], monsters: set[str]) -> dict[str, Any]:
    """One build's record: its boxes and its live minigame's tiers.

    Args:
        facts: The build's code facts, by name, as ``_customblocks.json`` holds them.
        monsters: The build's monster ids.
    """
    boxes: dict[str, list[Any]] = {}
    held_boxes = _read(EVENT_BOXES, facts)
    if held_boxes is not None:
        rows, _problems = outcomes_of(held_boxes)
        for _key, outcome in rows:
            boxes.setdefault(outcome.box, []).append(outcome)
    tiers: list[dict[str, Any]] = []
    screen = _read(EVENT_SCREEN, facts)
    if screen is not None:
        prizes, _problems = prizes_of(screen)
        for _key, one in sorted(
            ((key, one) for key, one in prizes if one.live), key=lambda pair: pair[1].tier
        ):
            tiers.append(
                {
                    "tier": one.tier,
                    "chance": float(one.chance) if one.chance is not None else None,
                    "items": [
                        {"item": item.item, "quantity": _number(item.quantity)} for item in one.items
                    ],
                }
            )
    return {
        "boxes": [
            fold(box, rows, monsters.__contains__).model_dump(
                mode="json", by_alias=True, exclude_defaults=True
            )
            for box, rows in boxes.items()
        ],
        "minigame": tiers,
    }


def _read[M: BaseModel](fact: Fact[M], facts: dict[str, Any]) -> M | None:
    """``fact``'s record as its model, or None where the build has none.

    A record an earlier extraction wrote in another shape is None too, as it
    held nothing this reads: the history spans every capture, and the build's
    own repository is what reports a record that does not fit.
    """
    record = facts.get(fact.name)
    if record is None:
        return None
    try:
        return fact.validate(record)
    except FactNotFound:
        return None


def of_sections(directory: Path) -> dict[str, Any]:
    """One build's record from the sections extracted into ``directory``."""
    facts_file, monsters_file = directory / f"{FACTS}.json", directory / f"{MONSTERS}.json"
    facts = json.loads(facts_file.read_text(encoding="utf-8")) if facts_file.is_file() else {}
    monsters = (
        set(json.loads(monsters_file.read_text(encoding="utf-8")))
        if monsters_file.is_file()
        else set()
    )
    return value(facts, monsters)


def _number(value: object) -> int | float:
    number = float(value)  # type: ignore[arg-type]
    return int(number) if number.is_integer() else number
