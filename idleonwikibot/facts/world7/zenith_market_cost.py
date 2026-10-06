"""What a Zenith Market level costs, which the game keeps in code.

``_customBlock_Thingies``::

    "ZenithMarketCost": r = LV + ZenithMarket[t][1] * Math.pow(ZenithMarket[t][2], LV),
                        1e6 > r ? Math.floor(r) : r        (LV: the purchase's level, Spelunk[45][t])

so level ``LV`` of purchase ``t`` costs its level plus its base cost (column 1)
times its growth (column 2) to the power of its level, floored while below
``floor_below``.
"""

from __future__ import annotations

import re

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import (
    WHOLE_FILE,
    Fact,
    FactNotFound,
    OneRow,
    Record,
)
from idleonwikibot.models.world7.zenith_market_cost import ZenithMarketCost

NUMBER = r"(\d+(?:\.\d+)?(?:e\d+)?|\.\d+)"
LV = r'c\.asNumber\(a\.engine\.getGameAttribute\("Spelunk"\)\[45\]\[0\|t\]\)'
ROW = r'c\.asNumber\(a\.engine\.getGameAttribute\("CustomLists"\)\.h\.ZenithMarket\[0\|t\]\[(\d+)\]\)'
COST = r'a\.engine\.getGameAttribute\("DNSM"\)\.h\.Zenithcost'


def read_zenith_market_cost(root: Node, source: bytes) -> Record:
    """The rule above.

    Raises:
        FactNotFound: If the rule is missing or not the shape above.
    """
    text = text_of(root, source)
    found = set(re.findall(
        r'"ZenithMarketCost"==e\)return e=a\.engine\.getGameAttribute\("DNSM"\),r=' + LV + r"\+" + ROW
        + r"\*Math\.pow\(" + ROW + "," + LV + r"\),e\.h\.Zenithcost=r," + NUMBER + r">c\.asNumber\(" + COST
        + r"\)\?Math\.floor\(",
        text,
    ))
    if len(found) != 1:
        raise FactNotFound(f"ZenithMarketCost: {len(found)} different matches of its rule")
    base, growth, floor = found.pop()
    return {"base_column": int(base), "growth_column": int(growth), "floor_below": float(floor)}


ZENITH_MARKET_COST = Fact(
    name="zenith_market_cost",
    at=WHOLE_FILE,
    about="what a Zenith Market level costs: its level plus base times growth to the level",
    read=read_zenith_market_cost,
    gives=ZenithMarketCost,
    publish=OneRow("zenith", category="Worlds/7"),
)
