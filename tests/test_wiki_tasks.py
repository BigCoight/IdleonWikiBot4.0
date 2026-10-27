"""The task board as ``Module:Tasks/data.json`` publishes it, and the game rules it ports."""

from __future__ import annotations

import json
from collections.abc import Callable
from types import SimpleNamespace
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_values import expanded
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.merit_shops.task_shop_upgrade_repo import (
    TaskShopUpgradeRepo,
)
from idleonwikibot.repos.account.tasks.task_repo import TaskRepo
from idleonwikibot.repos.account.tasks.task_unlock_repo import TaskUnlockRepo
from idleonwikibot.subjects.account.tasks import tasks
from idleonwikibot.subjects.account.tasks.tasks import Tasks


class _Repo:
    def __init__(self, rows: list[Any]) -> None:
        self.as_list = rows

    def items(self) -> list[tuple[str, Any]]:
        return [(str(at), row) for at, row in enumerate(self.as_list)]

    def get(self, key: str) -> Any:
        return None

    def is_placeholder(self, key: str, value: Any) -> bool:
        return str(value.description_1) == "IDK YET"


class _Source:
    def __init__(self, by_class: dict[type, list[Any]]) -> None:
        self.by_class = by_class

    def repo(self, repo_class: type) -> _Repo:
        return _Repo(self.by_class.get(repo_class, []))

    def item_name(self, internal: str) -> str:
        return f"Name of {internal}"


def _task(name: str, group: int, points: float, thresholds: list[float | None]) -> SimpleNamespace:
    return SimpleNamespace(name=name, description="Do { things. Thats { }!", level_text="a|b",
                           points_base=points, thresholds=thresholds, group=group)


def _shop(text: str, cost: str, shop: int = 0, **rest: Any) -> SimpleNamespace:
    return SimpleNamespace(**({"description_1": text, "description_2": "", "requires_task": 0, "required_task": 0,
                               "required_task_count": 0, "max_level": 10, "cost": cost, "bonus_per_level": 2,
                               "shop": shop, "level_text": "Blank420q",
                               "reward": "Blank", "recipes": None} | rest))


def test_the_task_rules_are_the_games() -> None:
    # MeritsGiven: 1 + floor(k/5). Points: floor(base + (w+1)k).
    assert [tasks.merits(k) for k in (0, 4, 5, 9)] == [1, 1, 2, 2]
    assert [tasks.points(5, 0, k) for k in (0, 9)] == [5, 14]
    assert [tasks.points(10, 4, k) for k in (0, 1, 9)] == [10, 15, 55]


def test_the_trophies_formula_gives_the_rows_the_wiki_knows() -> None:
    # The live Tasks/Unlocks table held these two before the rest were drawn.
    assert tasks.trophies(21) == 296
    assert tasks.trophies(22) == 325
    assert tasks.trophies(1) == 10


def test_a_world_splits_its_eight_tasks_from_its_daily_tasks() -> None:
    rows = [_task(f"T{n}", 0, 5, [10, 20, None]) for n in range(8)] + [_task("Daily", 0, 4, [69])]
    source: Any = _Source({TaskRepo: rows})
    world = tasks.world_tasks(source)[0]
    assert len(world["tasks"]) == 8
    assert world["tasks"][0]["tiers"] == [
        {"tier": 1, "threshold": 10, "word": "a", "points": 5, "merits": 1},
        {"tier": 2, "threshold": 20, "word": "b", "points": 6, "merits": 1},
    ]
    assert world["dailies"] == [{"position": 8, "name": "Daily", "text": "Do { things. Thats { }!",
                                 "threshold": 69, "points": 4}]


def test_the_shop_leaves_out_the_rows_the_game_has_not_written() -> None:
    source: Any = _Source({TaskShopUpgradeRepo: [_shop("IDK YET", "cost"), _shop("Real {", "2"), _shop("Blank", "cost")]})
    shop = tasks.merit_shops(source, [])[0]
    assert [row["position"] for row in shop] == [1]
    assert shop[0]["cost"] == 2.0


def test_a_purchase_needing_a_task_shows_the_task_not_its_second_line() -> None:
    world = {"world": 0, "tasks": [{"name": f"Task {n}"} for n in range(7)]}
    row = _shop("Unlocks recipe to craft Amarok }.", "2", description_2="Descline2", requires_task=1,
                required_task=6, required_task_count=2, max_level=5,
                level_text="Shoes|Pants|Torso|Helmet|Pendant|SoldOut")
    free = _shop("Inventory Bag } is applied,", "1", description_2="but only on the 1st.", max_level=2,
                 level_text="B|C|E|F|H|BCEFH")
    source: Any = _Source({TaskShopUpgradeRepo: [row, free]})
    locked, bag = tasks.merit_shops(source, [world])[0]
    assert locked["text"] == "Unlocks recipe to craft Amarok }."
    assert locked["fills"] == ["Shoes", "Pants", "Torso", "Helmet", "Pendant"]
    assert (locked["requiredTask"], locked["requiredTier"]) == ("Task 6", 2)
    assert bag["text"] == "Inventory Bag } is applied, but only on the 1st."
    assert bag["fills"] == ["B", "C"]


def test_a_gem_unlock_carries_its_amount() -> None:
    unlock = SimpleNamespace(world=0, tiers=[[SimpleNamespace(item="Axe", tab=0, recipe=1),
                                              SimpleNamespace(item="PremiumGem", tab=30, recipe=0)]])
    source: Any = _Source({TaskUnlockRepo: [unlock]})
    assert tasks.unlocks(source)[0]["tiers"][0]["opens"] == [{"item": "Name of Axe"}, {"gems": 30}]


def test_the_subject_is_declared_once() -> None:
    assert data_pages.declared().count(Tasks) == 1


def test_has_the_board_the_wiki_shows(cut: Callable[..., Version]) -> None:
    first = Tasks(Source.for_version(build := cut()), build.version)._worlds()[0]
    assert [task["name"] for task in first["tasks"]][0] == "Faceless Deathmachine"
    assert [tier["points"] for tier in first["tasks"][0]["tiers"]] == list(range(5, 15))
    hunter = first["tasks"][7]
    assert hunter["name"] == "Achievement Hunter"
    assert [tier["points"] for tier in hunter["tiers"]] == list(range(2, 11))
    assert len(first["dailies"]) == 28
    tabs = json.loads(Tasks(Source.for_version(build := cut()), build.version).page().text)["_tables"]["tabs"]
    assert [tab["unlocks"] for tab in expanded(tabs)] == [7, 22, 60, 90, 106, 119]


def test_a_tasks_notes_are_named_by_world_task_and_tier(cut: Callable[..., Version]) -> None:
    tables = json.loads(Tasks(Source.for_version(build := cut()), build.version).page().text)["_tables"]
    assert tables["task"]["notes"] == {"page": "Data:Tasks Notes", "template": "TasksNote",
                                       "keys": ["world_name", "list", "row"]}
    first = expanded(tables["task"])[0]
    assert (first["world_name"], first["list"], first["row"], first["position"]) == (
        "Blunder Hills", "Faceless Deathmachine", 1, 0)
    # A daily task is its note's tier 1; a purchase is named by its place in the shop.
    assert expanded(tables["dailies"])[0]["row"] == 1
    bag = expanded(tables["shop"])[0]
    assert (bag["list"], bag["row"], bag["fills"]) == ("Merit Shop", 1, "B / C / E / F / H")
