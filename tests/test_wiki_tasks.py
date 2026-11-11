"""The task board's repositories on a cut build, and ``Module:Tasks/data.json`` as it publishes them."""

from __future__ import annotations

import json
from collections.abc import Callable

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_values import expanded
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.tasks.index import (
    TaskBoard,
    TaskDailyRepo,
    TaskShopListingRepo,
    TaskTierRepo,
    TaskTrophyRepo,
    TaskUnlockTierRepo,
)
from idleonwikibot.subjects.account.tasks.tasks import Tasks


def test_the_task_rules_are_the_games(cut_source: Source) -> None:
    # MeritsGiven: 1 + floor(k/5) at tier k from 0. Points: floor(base + (w+1)k).
    first = [one for one in cut_source.repo(TaskBoard).as_list if (one.world, one.position) == (0, 0)]
    assert [one.merits for one in first] == [1 + step // 5 for step in range(len(first))]
    assert [one.points for one in first] == list(range(5, 15))


def test_the_trophies_formula_gives_the_rows_the_wiki_knows(cut_source: Source) -> None:
    # The live Tasks/Unlocks table held these two before the rest were drawn.
    trophies = cut_source.repo(TaskTrophyRepo)
    assert [trophies.by_key[str(unlock)].trophies for unlock in (1, 21, 22)] == [10, 296, 325]
    assert trophies.by_key["22"].step == 325 - 296


def test_a_world_splits_its_eight_tasks_from_its_daily_tasks(cut_source: Source) -> None:
    tiers = [one for one in cut_source.repo(TaskTierRepo).as_list if one.world == 0]
    assert sorted({one.position for one in tiers}) == list(range(8))
    assert len([one for one in cut_source.repo(TaskDailyRepo).as_list if one.world == 0]) == 28


def test_the_shop_leaves_out_the_rows_the_game_has_not_written(cut_source: Source) -> None:
    shop = cut_source.repo(TaskShopListingRepo).as_list
    assert shop
    assert all("IDK YET" not in one.text for one in shop)


def test_a_purchase_needing_a_task_shows_the_task_not_its_second_line(cut_source: Source) -> None:
    shop = cut_source.repo(TaskShopListingRepo).as_list
    needing = [one for one in shop if one.required_task is not None]
    assert needing
    assert all("Descline2" not in one.text for one in needing)
    bag = shop[0]
    assert bag.text == "Inventory Bag } is applied to everyone, but only if your 1st character has it."
    assert bag.fills == ["B", "C", "E", "F", "H"]


def test_a_gem_unlock_carries_its_amount(cut_source: Source) -> None:
    gems = [one for one in cut_source.repo(TaskUnlockTierRepo).as_list if "gems" in (one.first_kind, one.second_kind)]
    assert gems
    assert all(isinstance(one.first if one.first_kind == "gems" else one.second, int) for one in gems)


def test_the_subject_is_declared_once() -> None:
    assert data_pages.declared().count(Tasks) == 1


def test_has_the_board_the_wiki_shows(cut: Callable[..., Version]) -> None:
    source = Source.for_version(build := cut())
    first = [one for one in source.repo(TaskTierRepo).as_list if one.world == 0]
    assert first[0].name == "Faceless Deathmachine"
    hunter = [one for one in first if one.position == 7]
    assert hunter[0].name == "Achievement Hunter"
    assert [one.points for one in hunter] == list(range(2, 11))
    tabs = json.loads(Tasks(source, build.version).page().text)["_tables"]["tabs"]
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
