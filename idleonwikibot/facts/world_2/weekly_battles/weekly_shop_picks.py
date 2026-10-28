"""Which Gold Food and Statue the Weekly Battles shop sells, from its own code.

The shop's screen draws a week's seed, ``S = floor(1000 * random())``
(``_GenINFO[37]``), and from it each pick's number:

    DummyNumber2 = 1, and 2, 3, 4, 5 once KillsLeft2Advance[0], [50], [100], [150] reach 0;
    _GenINFO.push(Math.max(1, Math.min(10, Math.floor(S / 1e3 * (3 + 2 * DummyNumber2)))));

and the shop hands out the item named by its prefix and the pick
(``GiveItem("FoodG" + _GenINFO[43], 100)``). The record is each prefix's
expression, as the bundle writes it, the seed's range, and the progress
ladder: each map whose portal raises ``DummyNumber2`` to a level.

The screen is the behaviour naming ``WeeklySHOP`` and ``DummyNumber2`` where
every piece below reads once; each pick is the push its ``_GenINFO`` index
names, counted in that behaviour.
"""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Name, Screen
from idleonwikibot.facts.shapes.holes import Int, Number, Text
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.facts.shapes.scratch import Pushed
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: What a pick's push is: a number from the seed, clamped.
PICK = "max(1, min($_, floor($$$)))"


class Ladder(Model):
    """One of ``WeeklyShopPicksRecord.ladder``."""

    map_: int = Field(alias="map")
    level: int


class WeeklyShopPicksRecord(Model):
    """The ``weekly_shop_picks`` record."""

    seed: float
    default: int
    ladder: list[Ladder]
    picks: dict[str, str]


WEEKLY_SHOP_PICKS = Fact(
    name="weekly_shop_picks",
    at=WHOLE_FILE,
    about="which Gold Food and Statue the Weekly Battles shop sells, by the account's progress",
    read=Pieces(
        anchor=Screen((Name("WeeklySHOP"), Name("DummyNumber2"))),
        pieces=(
            "this._GenINFO.push(floor($_.getRandom() * $seed))",
            "DummyNumber2 = $default, 0 >= KillsLeft2Advance[$_][0] && $_",
            Each("0 >= KillsLeft2Advance[$map][0] && (DummyNumber2 = $level)", into="ladder"),
            Each("GiveItem($prefix + this._GenINFO[$at], $_)", into="picks", keyed="prefix"),
        ),
        holes={
            "seed": Number(),
            "default": Int(),
            "map": Int(),
            "level": Int(),
            "prefix": Text(),
            "at": Pushed(code=True, shaped=PICK),
        },
    ),
    gives=WeeklyShopPicksRecord,
    place=Place("Weekly Battles"),
)
