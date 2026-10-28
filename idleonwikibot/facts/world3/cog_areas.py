"""Which of `CogMatrices`' entries each boost area of a cog draws.

The construction board draws a boost cog's area from ``CogMatrices``, and picks
the entry by the cog's area word, in the Rift's behaviour
(``scripts.ActorEvents_481``, the board's drawing)::

    if ("adjacent" == this._GenINFO[15]) this._dummynumber3 = 0, ...
    else if ("diagonal" == this._GenINFO[15]) this._dummynumber3 = 1, ...

and then reads ``CogMatrices[this._dummynumber3]``. So the word names the entry.
A word whose branch sets no entry (``row``, ``column``) is drawn in code and is
recorded with none; an entry no word picks is picked by nothing.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Screen
from idleonwikibot.facts.shapes.composite import Within
from idleonwikibot.facts.shapes.holes import Int, Text
from idleonwikibot.facts.shapes.pieces import Each, Pieces
from idleonwikibot.models._core.base import Model
from idleonwikibot.repos._core.places import Place


class Area(Model):
    """One of ``CogBoostAreasRecord.areas``."""

    word: str
    entry: int | None


class CogBoostAreasRecord(Model):
    """The ``cog_boost_areas`` record."""

    areas: list[Area]


COG_BOOST_AREAS = Fact(
    name="cog_boost_areas",
    at=WHOLE_FILE,
    about="the CogMatrices entry the board draws for each cog area word",
    read=Pieces(
        anchor=Screen(named="scripts.ActorEvents_481"),
        pieces=(
            # Each area word's branch of the board's drawing, and the entry it sets, if any.
            Each("if ($word == this._GenINFO[15]) { $$$entry } else { $$$ }", into="areas", spread=("entry",)),
        ),
        holes={"word": Text(), "entry": Within("this._dummynumber3 = $entry", {"entry": Int()}, absent=True)},
    ),
    gives=CogBoostAreasRecord,
    place=Place("Construction"),
)
