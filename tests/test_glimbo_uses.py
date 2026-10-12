"""Glimbo's trades are uses of the items they take."""

from __future__ import annotations

from collections.abc import Callable

from idleonwikibot.models.enums.use_kind import UseKind
from idleonwikibot.repos.base import Loader
from idleonwikibot.repos.item.item_usage_repo import ItemUsageRepo
from idleonwikibot.repos.version import Version
from idleonwikibot.repos.world7.minehead_glimbo_trade_repo import MineheadGlimboTradeRepo


def test_build_122_every_glimbo_trade_is_a_use_of_its_item(extracted: Callable[[str], Version]) -> None:
    loader = Loader(extracted("1.22"))
    trades = loader.get(MineheadGlimboTradeRepo).as_list
    uses = loader.get(ItemUsageRepo).by_key
    taken = {(item, one.key) for item, row in uses.items() for one in row.uses if one.kind == UseKind.Glimbo}
    assert taken == {(str(one.item), str(one.index)) for one in trades}
    assert len(taken) == 22
