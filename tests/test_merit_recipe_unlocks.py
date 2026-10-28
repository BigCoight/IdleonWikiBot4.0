"""The anvil recipe each merit purchase unlocks, read from ``_customEvent_TaskShopPurchase``.

The reader is checked on snippets written the way the minified bundle writes
them; the merit rows on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.facts.account.merit_shops.merit_recipe_unlocks import (
    MERIT_RECIPE_UNLOCKS,
)
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.merit_shops.task_shop_upgrade_repo import (
    TaskShopUpgradeRepo,
)

LEVEL = 'a.engine.getGameAttribute("Tasks")[2][0|c.asNumber(this._GenINFO[2])][0|this._TriggerNUM]'
STATUS = 'a.engine.getGameAttribute("AnvilCraftStatus")'


def read(body: str) -> dict[str, Json]:
    source = f"function f(){{if(0==this._GenINFO[2]){{{body}}}}}".encode()
    return table(MERIT_RECIPE_UNLOCKS.read(parse(source).root_node, source))


def test_each_level_unlocks_its_recipe() -> None:
    record = read(f"4!=this._TriggerNUM&&5==this._TriggerNUM&&(0=={LEVEL}?{STATUS}[0][67]=0:1=={LEVEL}&&({STATUS}[0][66]=0))")
    assert record == {"unlocks": [{"shop": 0, "row": 5, "level": 0, "tab": 0, "recipe": 67},
                                  {"shop": 0, "row": 5, "level": 1, "tab": 0, "recipe": 66}]}


def test_an_unlock_in_an_else_takes_not_the_if_s_row() -> None:
    record = read(f"if(3==this._TriggerNUM)g();else 5==this._TriggerNUM&&(0=={LEVEL}&&({STATUS}[0][67]=0))")
    assert record["unlocks"] == [{"shop": 0, "row": 5, "level": 0, "tab": 0, "recipe": 67}]


def test_no_unlock_is_refused() -> None:
    with pytest.raises(FactNotFound, match="no merit purchase"):
        read("g()")


def test_a_boss_merit_unlocks_its_set_in_purchase_order(cut: Callable[..., Version]) -> None:
    rows = TaskShopUpgradeRepo.load(cut())
    assert rows.require("0:5").recipes == ["EquipmentShoes20", "EquipmentPants17", "EquipmentShirts18",
                                           "EquipmentHats22", "EquipmentPendant17"]
