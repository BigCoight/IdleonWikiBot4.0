"""The items a shop purchase counts toward a task, and what each tier costs.

The reader is checked on a snippet written the way the minified bundle writes
it; the task rows on build 1.22.
"""

from __future__ import annotations

from collections.abc import Callable

import pytest

from idleonwikibot.core.extract.facts import FactNotFound
from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.facts.items.vendors.shop_task_purchases import SHOP_TASK_PURCHASES
from idleonwikibot.facts.shapes.values import table
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.tasks.task_board_repo import TaskTierRepo


def read(body: str) -> dict[str, Json]:
    source = f"function f(){{{body}}}".encode()
    return table(SHOP_TASK_PURCHASES.read(parse(source).root_node, source))


def test_a_purchase_counted_toward_a_task() -> None:
    record = read('"Quest19"==this._DummyText&&w._customBlock_TaskProgress(1,2,"add",this._MaxCap);'
                  'w._customBlock_TaskProgress(0,4,"add",1);')
    assert record == {"purchases": [{"item": "Quest19", "world": 1, "task": 2}]}


def test_no_counted_purchase_is_refused() -> None:
    with pytest.raises(FactNotFound, match="no shop purchase"):
        read('w._customBlock_TaskProgress(0,4,"add",1);')


def test_each_tier_of_a_buying_task_costs_its_count_at_the_shop_s_price(
    cut: Callable[..., Version],
) -> None:
    rows = [one for one in Source.for_version(cut()).repo(TaskTierRepo).as_list if one.tier_cost is not None]
    assert [(one.world, one.position) for one in rows[:1]] == [(1, 2)]
    assert (rows[0].tier_cost, rows[1].total_cost) == (70000.0, 350000.0)
