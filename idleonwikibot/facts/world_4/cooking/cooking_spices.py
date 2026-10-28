"""Which Breeding territory forages each Cooking spice, as the game's code assigns them.

A territory's trek gives ``"CookingSpice" + i``, ``i`` the territory's place in
the save's list, and ``_customBlock_Breeding("TerritoryID")`` maps that place to
the territory table's row::

    Math.round(i + Math.floor((i + offset) / per))

so from the place where ``i + offset`` reaches ``per`` the row is one further on:
the territory table holds a row no spice comes from (``BRuh``, a boss fight).
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Int, Number
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class CookingSpicesRecord(Model):
    """The ``cooking_spices`` record."""

    offset: float
    per: int


#: The territory's place is ``i`` in both: the trek gives ``CookingSpice + i``,
#: and ``TerritoryID`` maps a place to its territory by that formula.
COOKING_SPICES = Fact(
    name="cooking_spices",
    at=WHOLE_FILE,
    about="which Breeding territory forages each Cooking spice",
    read=Pieces(
        anchor=(Literal("TerritoryID"), Literal("CookingSpice")),
        pieces=(
            Same('Territory[$_][3] = "CookingSpice" + $_'),
            "round($place + floor(($place + $offset) / $per))",
        ),
        holes={
            "offset": Number(),
            "per": Int(),
            "place": Code(),
        },
        checks=('place',),
    ),
    gives=CookingSpicesRecord,
    place=Place("Cooking"),
)
