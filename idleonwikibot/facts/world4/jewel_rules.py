"""Which mainframe node multiplies the Laboratory's jewels, and which jewels it skips.

``MainframeBonus(e)`` answers a jewel (``e`` from 100) with its value
``JewelDesc[e - 100][12]`` times a node's bonus::

    100 == e ? (... ? 2 : 1) * JewelDesc[e-100][12] * MainframeBonus(8) : ...
    : 119 == e ? JewelDesc[e-100][12]
    : JewelDesc[e-100][12] * MainframeBonus(8)

so every jewel is multiplied by node ``node`` (the Spelunker Obol) except those
answered with their value alone, ``exempt`` (jewel numbers from 0).
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, Record
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.facts.shapes.anchors import Name
from idleonwikibot.facts.shapes.holes import Code, Int
from idleonwikibot.facts.shapes.pieces import Each, Pieces, Same
from idleonwikibot.facts.shapes.values import dug, entries
from idleonwikibot.models.world_4.laboratory.jewel_rules import JewelRules
from idleonwikibot.repos._core.places import Place


def _record(holes: dict[str, Json]) -> Record:
    return {"node": holes["node"], "exempt": [*sorted({dug(one, int) - 100 for one in entries(holes, "exempt")})]}


JEWEL_RULES = Fact(
    name="jewel_rules",
    at=WHOLE_FILE,
    about="which mainframe node multiplies the Laboratory's jewels, and which jewels it skips",
    read=Pieces(
        anchor=Name("JewelDesc"),
        pieces=(
            Same("CustomLists.h.JewelDesc[$_][12] * MainframeBonus($node) * $$$"),
            Each("$exempt == $jewel ? CustomLists.h.JewelDesc[$jewel - 100][12] : $_"),
        ),
        holes={"node": Int(), "exempt": Int(), "jewel": Code()},
        record=_record,
    ),
    gives=JewelRules,
    place=Place("Laboratory"),
)
