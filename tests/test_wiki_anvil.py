"""The anvil's recipes and where the game unlocks each, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import anvil
from idleonwikibot.repos.version import Version


def _recipe(tabs: list[dict[str, Any]], item: str) -> dict[str, Any]:
    return next(one for tab in tabs for one in tab["recipes"] if one["item"] == item)


def test_anvil_tabs_and_recipe_sources(extracted: Callable[[str], Version]) -> None:
    tabs = json.loads(anvil.anvil_data(Source.for_version(extracted("1.22")), "1.22").text)["tabs"]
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
    # A recipe the game unlocks at the start has no source yet.
    assert _recipe(tabs, "Boxing Gloves")["from"] == []
