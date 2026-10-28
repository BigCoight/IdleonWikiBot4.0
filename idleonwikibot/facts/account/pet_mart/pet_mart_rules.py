"""The Pet Mart's own rules, from its screen: the discount badges and when Pet Mart+ opens.

The server sends the day's offer; the screen decides how to show it::

    this._DN1 = round(getShopData()[s][2] / getShopData()[s][1] * 100),
    engine.contains(["90", "85", "80", "70", "50"], "" + this._DN1) ? addImgInst("TournyPetDiscount" + ...)

    this._GenINFO[192] = 1
    engine.contains(this._GenINFO[194], engine.getShopData()[0][0]) || (this._GenINFO[192] = 0)
    ... one line per slot ...
    50 > engine.getCompanionInfoMe().length && (this._GenINFO[192] = 0)

A badge is drawn where the price, as a whole percent of the full price, is one
of the listed values. ``_GenINFO[192]`` is 1 for Pet Mart+: every slot's
companion owned (``_GenINFO[194]`` holds the owned ids) and at least the
given number of companion entries.
"""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import HoleRefused, Int
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.values import dug, entries
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


@dataclass(frozen=True, slots=True)
class Percents:
    """An array literal of whole percents written as strings: ``["90", "85"]``."""

    def read(self, node: Canon) -> list[Json]:
        if node.kind != "array" or not node.children:
            raise HoleRefused(f"`{text(node)[:60]}` is not a list")
        found: list[Json] = []
        for one in node.children:
            if one.kind != "str" or not isinstance(one.value, str) or not one.value.isdigit():
                raise HoleRefused(f"`{text(one)[:60]}` is not a whole percent")
            found.append(int(one.value))
        if any(not 0 < dug(value, int) < 100 for value in found):
            raise HoleRefused(f"{found} holds a percent outside 1 to 99")
        return found

    def describe(self) -> str:
        return "a list of whole percents"


def _record(holes: dict[str, Json]) -> Record:
    return {
        "badges": holes["badges"],
        "slots": len(entries(holes, "slot")),
        "least_companions": holes["least"],
    }


class PetMartRulesRecord(Model):
    """The ``pet_mart_rules`` record."""

    #: The prices, as whole percents of the full price, that show a discount badge.
    badges: list[int]
    #: How many companions the shop offers a day.
    slots: int
    #: The fewest companion entries a player holds for Pet Mart+ to open.
    least_companions: int


#: The Pet Mart's discount badges and when Pet Mart+ opens.
PET_MART_RULES = Fact(
    name="pet_mart_rules",
    at=WHOLE_FILE,
    about="the Pet Mart's discount badges, its slots and when Pet Mart+ opens",
    read=Pieces(
        anchor=(Literal("TournyPetDiscount"), Literal("PetInTerritoryBattle")),
        pieces=(
            '"TournyPetDiscount" + $badges.indexOf("" + this._DN1) + ".png"',
            Each("engine.contains(this._GenINFO[194], engine.getShopData()[$slot][0]) || (this._GenINFO[192] = 0)", arms="slot"),
            "$least > engine.getCompanionInfoMe().length && (this._GenINFO[192] = 0)",
        ),
        holes={"badges": Percents(), "slot": Int(), "least": Int()},
        record=_record,
    ),
    gives=PetMartRulesRecord,
    place=Place("Pet Mart"),
)
