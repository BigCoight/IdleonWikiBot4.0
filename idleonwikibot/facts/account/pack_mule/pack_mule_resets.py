"""Where the game sets the Pack Mule Crafter task's count back to 0.

The task counts the distinct items a player has crafted. ``TaskProgress(0, 4,
"total", n)`` sets the count (world 0, task 4): the craft handler sets it to the
size of a map of the item names crafted so far, and four other handlers set it to
0. Three of those also empty the map (the Storage Chest, and the two crafting
handlers that do not add to it); the fourth, the pick-up of an item that is not a
card, leaves the map, so the next new item crafted restores the count.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    Record,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.collect import Collect, Method
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The task, as ``TaskProgress(world, task, ...)`` names it.
WORLD, TASK = 0, 4


def _record(grouped: Json) -> Record:
    """The handlers that zero the count, by name.

    Raises:
        FactNotFound: If no handler zeroes it.
    """
    if not grouped:
        raise FactNotFound(f"no handler sets TaskProgress({WORLD}, {TASK}) to 0")
    handlers: list[Json] = [*sorted(table(grouped))]
    return {"handlers": handlers}


class PackMuleResetsRecord(Model):
    """The ``pack_mule_resets`` record: the handlers that set the count to 0."""

    handlers: list[str]


PACK_MULE_RESETS = Fact(
    name="pack_mule_resets",
    at=WHOLE_FILE,
    about="the handlers that set the Pack Mule Crafter count back to 0",
    read=Collect(
        f'TaskProgress({WORLD}, {TASK}, "total", $zero)',
        holes={"zero": Int()},
        anchor=Name("_customBlock_TaskProgress"),
        by=Method(),
        record=_record,
    ),
    gives=PackMuleResetsRecord,
    place=Place("Pack Mule"),
)
