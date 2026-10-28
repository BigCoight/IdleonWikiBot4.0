"""What a Zenith Market level costs, read from the game's code.

The reader is checked on a snippet written the way the minified bundle writes
it; the data page on build 1.22.
"""

from __future__ import annotations

import json
from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.world_7.zenith_market.zenith_market_cost import (
    ZENITH_MARKET_COST,
)
from idleonwikibot.models.world_7.zenith_market.zenith_market_cost import ZenithMarketCost
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_7.zenith_market.zenith_market import ZenithMarket

LV = 'c.asNumber(a.engine.getGameAttribute("Spelunk")[45][0|t])'
ROW = 'c.asNumber(a.engine.getGameAttribute("CustomLists").h.ZenithMarket[0|t][{}])'
COST = 'a.engine.getGameAttribute("DNSM").h.Zenithcost'


def code(power: str) -> bytes:
    return (
        f'function f(e,t){{if("ZenithMarketCost"==e)return e=a.engine.getGameAttribute("DNSM"),'
        f"r={LV}+{ROW.format(1)}*{power},e.h.Zenithcost=r,1e6>c.asNumber({COST})?Math.floor(c.asNumber({COST})):{COST}}}"
    ).encode()


def test_the_rule_is_read() -> None:
    source = code(f"Math.pow({ROW.format(2)},{LV})")
    record = ZENITH_MARKET_COST.read(parse(source).root_node, source)
    assert record == {"base_column": 1, "growth_column": 2, "floor_below": 1e6}


def test_a_rule_of_another_shape_is_refused() -> None:
    source = code(f"Math.sqrt({LV})")
    with pytest.raises(FactNotFound):
        ZENITH_MARKET_COST.read(parse(source).root_node, source)


def test_every_level_is_summed() -> None:
    rule = ZenithMarketCost(base_column=1, growth_column=2, floor_below=1e6)
    # 0+2, 1+12, 2+72, 3+432, 4+2592
    assert rule.to_max(2, 6, 5) == 3120


def test_prices_every_purchase(cut: Callable[..., Version]) -> None:
    page = json.loads(ZenithMarket(Source.for_version(build := cut()), build.version).page().text)
    rows = page["_tables"]["purchases"]["rows"]
    kruk = next(one for one in rows if one["name"] == "KRUK BUBBLES")
    assert kruk["cost_to_max"] == 3120
    # Keyed by the name as the table shows it, which names the row's level box.
    assert kruk["shown_name"] == "Kruk Bubbles"
