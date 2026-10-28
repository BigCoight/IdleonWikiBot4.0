"""The Ninja Knowledge upgrade the screen always lets a player buy, and the rule for the rest.

Every place the screen draws or buys a row ``r`` of ``NinjaUpg`` up to the
sixteenth tests::

    13==r||1<=Ninja[103][NinjaUpg[r][9]]

so one row is open from the start, and every other row opens once the level of
the row its column 9 names reaches 1. Rows past the sixteenth are gated by a
Coral Reef coral's level instead (``coral_unlocks``).
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    Record,
    exactly_one,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Code, Int
from idleonwikibot.facts.shapes.values import dug, rows
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


def _record(found: Json) -> Record:
    """The always-open row, and the level its prerequisite needs.

    Raises:
        FactNotFound: If the screen's tests disagree on either number.
    """
    seen = {(dug(one, int, "open"), dug(one, int, "level")) for one in rows(found)}
    exactly_one(seen, "the slot the screen's tests read")
    open_row, level = seen.pop()
    return {"open_row": open_row, "prerequisite_level": level}


class SneakingUpgradeOpenRecord(Model):
    """The ``sneaking_upgrade_open`` record."""

    open_row: int
    prerequisite_level: int


SNEAKING_UPGRADE_OPEN = Fact(
    name="sneaking_upgrade_open",
    at=WHOLE_FILE,
    about="the Ninja Knowledge upgrade open from the start, and the level a prerequisite needs",
    read=Collect(
        "$open == $row || Ninja[103][CustomLists.h.NinjaUpg[$row][9]] >= $level",
        holes={"open": Int(), "row": Code(), "level": Int()},
        anchor=Name("NinjaUpg"),
        record=_record,
    ),
    gives=SneakingUpgradeOpenRecord,
    place=Place("Sneaking"),
)
