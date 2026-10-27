"""The star signs a new player starts with unlocked.

When a player has no sign unlocked (``0 == mapCount(StarSignsUnlocked)``), the
game unlocks a few: ``StarSignsUnlocked.h.The_Buff_Guy = 1, ...``. The names
are the signs' own, underscores and all.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Members
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models._core.base import Model


def _record(values: dict[str, Any]) -> Record:
    return {"signs": values["signs"]}


class StartingStarSignsRecord(Model):
    """The ``starting_star_signs`` record: the signs' names, as the game writes them."""

    signs: list[str]


#: The star signs a new player starts with unlocked.
STARTING_STAR_SIGNS = Fact(
    name="starting_star_signs",
    at=WHOLE_FILE,
    about="the star signs a new player starts with unlocked",
    read=Pieces(
        (Same("engine.mapCount(StarSignsUnlocked) == 0 && $signs"),),
        holes={"signs": Members("StarSignsUnlocked.h", 1.0)},
        anchor=Literal("StarSignsUnlocked"),
        record=_record,
    ),
    gives=StartingStarSignsRecord,
)
