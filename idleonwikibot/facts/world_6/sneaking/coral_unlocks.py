"""The Ninja Knowledge rows a Coral Reef coral's level opens.

The Ninja Knowledge screen (``scripts.ActorEvents_623``) shows, and lets a
player buy, row ``r`` of ``NinjaUpg`` past the sixteenth only while one coral's
level is above ``r`` minus a fixed row::

    16 < r ? c.asNumber(Spelunk[13][3]) > Math.round(r - 17) && ... : ...

so row 17 opens at that coral's level 1, row 18 at level 2, and so on. The coral
(``Spelunk[13][k]``) and the first row are literals in each of the screen's
tests, and are read from all of them: tests that disagree are refused.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Screen
from idleonwikibot.facts.shapes.holes import Int
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place

#: The Ninja Knowledge screen's behaviour.
SCREEN = "scripts.ActorEvents_623"


class CoralNinjaUnlocksRecord(Model):
    """The ``coral_ninja_unlocks`` record."""

    coral: int
    first_row: int


CORAL_UNLOCKS = Fact(
    name="coral_ninja_unlocks",
    at=WHOLE_FILE,
    about="the Coral Reef coral whose level opens Ninja Knowledge rows, and the first row",
    read=Pieces(
        anchor=Screen(named=SCREEN),
        pieces=(Same("Spelunk[13][$coral] > round($_ - $first_row)"),),
        holes={"coral": Int(), "first_row": Int()},
    ),
    gives=CoralNinjaUnlocksRecord,
    place=Place("Sneaking"),
)
