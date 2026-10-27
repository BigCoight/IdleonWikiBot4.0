"""The anvil's recipes and where the game unlocks each, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_values import expanded
from idleonwikibot.repos._core.overrides import is_placeholder
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_1.anvil import anvil


def _recipe(tabs: list[dict[str, Any]], item: str) -> dict[str, Any]:
    return next(one for tab in tabs for one in tab["recipes"] if one["item"] == item)


def test_anvil_tabs_and_recipe_sources(cut: Callable[..., Version]) -> None:
    page = json.loads(anvil.Anvil(Source.for_version(build := cut()), build.version).page().text)
    tabs = expanded(page["_tables"]["tabs"])
    assert [(one["tab"], one["tier"], len(one["recipes"])) for one in tabs] == [
        (1, "Beginner", 84), (2, "Novice", 80), (3, "Apprentice", 72), (4, "Journeyman", 64),
        (5, "Adept", 36), (6, "Master", 52), (7, "Virtuoso", 24)]
    # A shared drop table, with the monsters that roll it.
    copper = _recipe(tabs, "Copper Band")["from"]
    assert copper[0]["kind"] == "Table" and copper[0]["name"] == "DropTable1" and "Frog" in copper[0]["monsters"]
    # Code: an item used (1 in 75), a quest's drop, an Equinox dream, a Merit Shop purchase.
    assert _recipe(tabs, "Birthday Hat")["from"] == [{"kind": "Item", "name": "Birthday Card", "chance": 1 / 75}]
    assert _recipe(tabs, "Purple Tupacband")["from"][0]["kind"] == "Quest"
    assert _recipe(tabs, "Luckier Lad")["from"] == [{"kind": "Equinox", "order": 17}]
    assert {"kind": "MeritShop", "world": 5, "order": 4} in _recipe(tabs, "Emperor Kabuto")["from"]
    # Code: a tab's first recipes, crafting the one before, an achievement, a map entered.
    assert _recipe(tabs, "Boxing Gloves")["from"] == [{"kind": "Start"}]
    assert _recipe(tabs, "Copper Boots")["from"] == [{"kind": "Crafting", "name": "Copper Platelegs"}]
    assert _recipe(tabs, "Acorn Topper")["from"] == [{"kind": "Achievement", "name": "Based Roots", "world": "Blunder Hills"}]
    assert _recipe(tabs, "Wooden Traps")["from"] == [{"kind": "Map", "name": "Frostbite Towndra"}]
    # Only the last tab's two Emperor recipes have nothing in the code that unlocks them.
    assert [one["item"] for tab in tabs for one in tab["recipes"] if not one["from"]] == [
        "Demented Emperor Opal", "Bramble of the Emperor"]


def test_a_recipe_is_unlocked_as_the_tab_page_writes_it() -> None:
    assert anvil.unlocked_by({"kind": "MeritShop", "world": 5, "order": 4}) == (
        "[[Tasks/Spirited Valley#Merit_Shop|Spirited Valley Merit Shop]] (purchase 4)")
    assert anvil.unlocked_by({"kind": "Item", "name": "Birthday Card", "chance": 1 / 75}) == (
        "Using {{ItemDisplay|Birthday Card}} {{Chancedisplay|0.0133333333333333}}")
    assert anvil.unlocked_by({"kind": "Start"}) == "Start of the tab"


def test_a_tab_pages_call_names_its_tab() -> None:
    tabs = anvil.Anvil(None, "1.22")  # type: ignore[arg-type]
    assert tabs.call_for("tab", "", "Smithing/Anvil Tab 3") == ("tab", "|tab=3")
    assert tabs.call_for("tab", "|tab=2", "Smithing/Anvil Tab 3") == ("tab", "|tab=2")
    assert tabs.call_for("picker", "", "Smithing/Anvil Tab 3") == ("picker", "")


def test_production_holds_every_product_and_no_filler(newest: Callable[[], Version]) -> None:
    """What the anvil produces, on any build: named items in slot order, none of the
    game's Filler slots, the time per EXP the time over the EXP."""
    build = newest()
    page = json.loads(anvil.Anvil(Source.for_version(build), build.version).page().text)
    rows = expanded(page["_tables"]["production"])
    assert rows
    assert not [one["item_name"] for one in rows if is_placeholder(one["item_name"])]
    assert [one["slot"] for one in rows] == sorted(one["slot"] for one in rows)
    for one in rows:
        assert one["time_per_exp"] == pytest.approx(one["time"] / one["exp"])
