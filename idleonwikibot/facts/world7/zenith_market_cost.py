"""What a Zenith Market level costs, which the game keeps in code.

``_customBlock_Thingies``::

    "ZenithMarketCost": r = LV + ZenithMarket[t][1] * Math.pow(ZenithMarket[t][2], LV),
                        1e6 > r ? Math.floor(r) : r        (LV: the purchase's level, Spelunk[45][t])

so level ``LV`` of purchase ``t`` costs its level plus its base cost (column 1)
times its growth (column 2) to the power of its level, floored while below
``floor_below``.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, OneRow, Record
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Int, Number
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.world_7.zenith_market.zenith_market_cost import ZenithMarketCost
from idleonwikibot.repos._core.places import Place

#: The purchase's level, and one column of its row.
LV = "Spelunk[45][$place]"
ROW = "CustomLists.h.ZenithMarket[$place]"


def _record(holes: dict[str, Any]) -> Record:
    return {"base_column": holes["base"], "growth_column": holes["growth"], "floor_below": holes["floor_below"]}


ZENITH_MARKET_COST = Fact(
    name="zenith_market_cost",
    at=WHOLE_FILE,
    about="what a Zenith Market level costs: its level plus base times growth to the level",
    read=Pieces(
        anchor=Literal("ZenithMarketCost"),
        pieces=(
            f"DNSM.h.Zenithcost = {LV} + {ROW}[$base] * pow({ROW}[$growth], {LV})",
            "$floor_below > DNSM.h.Zenithcost ? floor(DNSM.h.Zenithcost) : DNSM.h.Zenithcost",
        ),
        holes={"base": Int(0, 50), "growth": Int(0, 50), "floor_below": Number(0, 1e15), "place": Code()},
        record=_record,
    ),
    gives=ZenithMarketCost,
    publish=OneRow("zenith", place=Place("Zenith Market")),
)
