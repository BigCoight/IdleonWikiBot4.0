"""What a Zenith Market level costs, which the game keeps in code.

``_customBlock_Thingies``::

    "ZenithMarketCost": r = LV + ZenithMarket[t][1] * Math.pow(ZenithMarket[t][2], LV),
                        1e6 > r ? Math.floor(r) : r        (LV: the purchase's level, Spelunk[45][t])

so level ``LV`` of purchase ``t`` costs its level plus its base cost (column 1)
times its growth (column 2) to the power of its level, floored while below
``floor_below``.
"""

from __future__ import annotations

from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact
from idleonwikibot.facts.shapes.anchors import Literal
from idleonwikibot.facts.shapes.holes import Code, Int, Number
from idleonwikibot.facts.shapes.pieces import Pieces
from idleonwikibot.models.world_7.zenith_market.zenith_market_cost import ZenithMarketCost
from idleonwikibot.repos._core.places import Place

#: The purchase's level, and one column of its row.
LV = "Spelunk[45][$place]"
ROW = "CustomLists.h.ZenithMarket[$place]"


ZENITH_MARKET_COST = Fact(
    name="zenith_market_cost",
    at=WHOLE_FILE,
    about="what a Zenith Market level costs: its level plus base times growth to the level",
    read=Pieces(
        anchor=Literal("ZenithMarketCost"),
        pieces=(
            f"DNSM.h.Zenithcost = {LV} + {ROW}[$base_column] * pow({ROW}[$growth_column], {LV})",
            "$floor_below > DNSM.h.Zenithcost ? floor(DNSM.h.Zenithcost) : DNSM.h.Zenithcost",
        ),
        holes={
            "base_column": Int(),
            "growth_column": Int(),
            "floor_below": Number(),
            "place": Code(),
        },
        checks=('place',),
    ),
    gives=ZenithMarketCost,
    place=Place("Zenith Market"),
)
