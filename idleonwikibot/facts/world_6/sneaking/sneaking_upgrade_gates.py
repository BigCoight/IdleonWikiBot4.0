"""The prerequisites a Sneak Mastery rank gives to four Ninja Knowledge upgrades.

The Ninja Knowledge screen lets a player buy row ``r`` of ``NinjaUpg`` while the
level of row ``NinjaUpg[r][9]`` is at least 1 (row 13 is always open). A row
whose column 9 names itself or the row it unlocks is therefore closed, and the
game rewrites four of those columns when it loads, under a test on the account's
highest Sneak Mastery rank (an ``OptionsListAccount`` slot)::

    1<=OptionsListAccount[232]&&(NinjaUpg[6][9]=10,NinjaUpg[3][9]=5),
    3<=OptionsListAccount[232]&&(NinjaUpg[1][9]=4),
    5<=OptionsListAccount[232]&&(NinjaUpg[0][9]=1)

so rank 1 opens rows 6 and 3 behind rows 10 and 5, rank 3 opens row 1 behind
row 4, and rank 5 opens row 0 behind row 1.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    Record,
    exactly_one,
)
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.values import dug, rows
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

NUMBER = Int()


def _record(found: Json) -> Record:
    """Each rewritten column: the row, the row it now needs, and the rank that opens it.

    Raises:
        FactNotFound: If no column is rewritten, or the rank tests read more than one slot.
    """
    if not found:
        raise FactNotFound("no mastery rank rewrites a NinjaUpg prerequisite")
    slots = {dug(one, int, "slot") for one in rows(found)}
    exactly_one(slots, "the account slot the rank tests read")
    return {
        "rank_slot": slots.pop(),
        "gates": [{name: one[name] for name in ("rank", "row", "needs")} for one in rows(found)],
    }


class SneakingUpgradeGate(Model):
    """One rewritten prerequisite."""

    rank: int
    row: int
    needs: int


class SneakingUpgradeGatesRecord(Model):
    """The ``sneaking_upgrade_gates`` record: the rewrites in the code's order."""

    rank_slot: int
    gates: list[SneakingUpgradeGate]


SNEAKING_UPGRADE_GATES = Fact(
    name="sneaking_upgrade_gates",
    at=WHOLE_FILE,
    about="the prerequisite a Sneak Mastery rank gives to a Ninja Knowledge upgrade",
    read=Collect(
        "CustomLists.h.NinjaUpg[$row][9] = $needs",
        holes={"row": NUMBER, "needs": NUMBER},
        anchor=Name("NinjaUpg"),
        tests=(("OptionsListAccount[$slot] >= $rank", {"slot": NUMBER, "rank": NUMBER}),),
        record=_record,
    ),
    gives=SneakingUpgradeGatesRecord,
    place=Place("Sneaking"),
)
