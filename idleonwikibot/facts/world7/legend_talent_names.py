"""The Legend Talents the Menagerie adds, whose names the game sets only when it is unlocked.

The Legend Talents screen, on opening, names the talents past the first forty::

    MenagerieStuff("UnlockOwned", 14, 0) == 1 && (LegendTalents[40][0] = "Minehead_My_Beloved",
                                                   LegendTalents[41][0] = "Two_Time_Jelly_Operation")

The data holds those rows with ``filler`` for a name; their text, most levels and
bonus are in it. ``unlock`` is the Menagerie unlock whose text adds them.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.pieces import Pieces, Same
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class LegendTalentNames(Model):
    """The ``legend_talent_names`` record."""

    #: The Menagerie unlock that adds the talents.
    unlock: int
    #: Each named talent's place in the Legend Talents list, to its name as the game writes it.
    names: dict[str, str]


def _record(holes: dict[str, Json]) -> Record:
    return {
        "unlock": holes["unlock"],
        "names": {str(holes["first"]): holes["first_name"], str(holes["second"]): holes["second_name"]},
    }


LEGEND_TALENT_NAMES = Fact(
    name="legend_talent_names",
    at=WHOLE_FILE,
    about="the Legend Talents the Menagerie adds, and the unlock whose text adds them",
    read=Pieces(
        anchor=Literal("Minehead_My_Beloved"),
        pieces=(
            Same(
                '$_ == 0 && MenagerieStuff("UnlockOwned", $unlock, 0) == 1 && '
                "(CustomLists.h.LegendTalents[$first][0] = $first_name, "
                "CustomLists.h.LegendTalents[$second][0] = $second_name)"
            ),
        ),
        holes={
            "unlock": Int(), "first": Int(), "second": Int(), "first_name": Text(), "second_name": Text(),
        },
        record=_record,
    ),
    gives=LegendTalentNames,
    place=Place("Legend Talents"),
)
