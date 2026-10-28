"""The level of the talent book the Liquid Shop sells, from ``_customEvent_AlchShopPurchase``.

The purchase draws the level in steps, and a completed dream lets it climb twice more::

    GenINFO[98] = 4 * randomInt(1, 26)
    -1 == WeeklyBoss.d_8 && 25 > randomInt(1, 100) && (GenINFO[98] = randomInt(101, 150),
        25 > randomInt(1, 100) && (GenINFO[98] = randomInt(151, 204)))
    GiveItem("TalentBook1", "3621" + GenINFO[98])

``d_8`` is the ninth dream (Dream Cloud #9): ``-1`` marks it done.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Int
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The dream flags' object, and the start of a flag's name: ``WeeklyBoss.h.d_<n>``.
DREAMS, FLAG = "WeeklyBoss", "d_"


class LiquidShopBookLevelsRecord(Model):
    """The ``liquid_shop_book_levels`` record."""

    #: The level is ``step`` times a draw from 1 to ``rolls``.
    step: int
    rolls: int
    #: The dream, from 0, whose completion lets the level climb.
    dream: int
    #: Each climb's chance in a hundred, and the range it draws from.
    climb_chance: int
    climb_low: int
    climb_high: int
    top_chance: int
    top_low: int
    top_high: int


def _record(holes: dict[str, Json]) -> Record:
    """The holes, the dream read as its number."""
    owner, _, flag = str(holes["dream"]).removeprefix(f"{DREAMS}.").rpartition(".")
    number = flag.removeprefix(FLAG)
    if not str(holes["dream"]).startswith(f"{DREAMS}.") or owner not in {"", "h"} or not flag.startswith(FLAG) \
            or not number.isdigit():
        raise FactNotFound(f"the book's climb tests {holes['dream']!r}, not a dream")
    return {**holes, "dream": int(number)}


LIQUID_SHOP_BOOK_LEVELS = Fact(
    name="liquid_shop_book_levels",
    at=WHOLE_FILE,
    about="the level of the Liquid Shop's talent book, and the dream that lets it climb",
    read=Pieces(
        anchor=Literal("3621"),
        pieces=(
            "this._GenINFO[98] = $step * random.randomInt(1, $rolls)",
            "-1 == $dream && $climb_chance > random.randomInt(1, 100) && (this._GenINFO[98] = random.randomInt("
            "$climb_low, $climb_high), $top_chance > random.randomInt(1, 100) && (this._GenINFO[98] ="
            " random.randomInt($top_low, $top_high)))",
        ),
        holes={"step": Int(), "rolls": Int(), "dream": Code(), "climb_chance": Int(),
               "climb_low": Int(), "climb_high": Int(), "top_chance": Int(),
               "top_low": Int(), "top_high": Int()},
        record=_record,
    ),
    gives=LiquidShopBookLevelsRecord,
    place=Place("Alchemy"),
)
