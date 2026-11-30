"""The most levels each Silver Jellyfish upgrade can be bought to.

The Menagerie screen buys a Silver Jellyfish upgrade where the player holds its
price in Obol Fragments and its level is below the most, then raises the level::

    ObolFragments >= MenagerieStuff("SilverJellyCosts", 0, 0) && 100 > Menagerie[0][9]
        && (..., Menagerie[0][9] = round(Menagerie[0][9] + 1))

The record: each upgrade by its place in the price rule (``at``), the save
slot it raises and the most levels.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.collect import Collect
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.values import rows
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The price rule whose purchases the screen guards.
COSTS = "SilverJellyCosts"
NUMBER = Int()


def _record(read: Json) -> Record:
    """Each upgrade's most levels, in the price rule's order.

    Raises:
        FactNotFound: If a purchase's price and its level's test name different slots, or none reads.
    """
    found = rows(read)
    if not found:
        raise FactNotFound(f"no {COSTS} purchase is guarded by a most level")
    for one in found:
        if one["slot"] != one["tested"]:
            raise FactNotFound(f"a {COSTS} purchase raises slot {one['slot']} but tests slot {one['tested']}")
    ordered = sorted({(int(str(one["at"])), int(str(one["slot"])), int(str(one["most"]))) for one in found})
    return {"upgrades": [{"at": at, "slot": slot, "most": most} for at, slot, most in ordered]}


class SilverJellyMax(Model):
    """One upgrade: its place in the price rule, the save slot it raises, and its most levels."""

    at: int
    slot: int
    most: int


class SilverJellyMaxLevelsRecord(Model):
    """The ``silver_jelly_max_levels`` record."""

    upgrades: list[SilverJellyMax]

    def most_of(self, at: int) -> int | None:
        """The most levels of the upgrade at ``at`` in the price rule; None where the screen caps none."""
        return next((one.most for one in self.upgrades if one.at == at), None)


SILVER_JELLY_MAX_LEVELS = Fact(
    name="silver_jelly_max_levels",
    at=WHOLE_FILE,
    about="the most levels each Silver Jellyfish upgrade can be bought to",
    read=Collect(
        "Menagerie[0][$slot] = round(Menagerie[0][$slot] + 1)",
        holes={"slot": NUMBER},
        anchor=Literal(COSTS),
        tests=(
            (f'CurrenciesOwned.h.ObolFragments >= MenagerieStuff("{COSTS}", $at, 0)', {"at": NUMBER}),
            ("$most > Menagerie[0][$tested]", {"most": NUMBER, "tested": NUMBER}),
        ),
        record=_record,
    ),
    gives=SilverJellyMaxLevelsRecord,
    place=Place("Luminous Menagerie"),
)
