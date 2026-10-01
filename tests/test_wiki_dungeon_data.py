"""``Module:Dungeon/data.json`` built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import dungeon
from idleonwikibot.repos.version import Version


def test_the_page_is_listed_once() -> None:
    assert data_pages.BUILDERS.count(dungeon.dungeon_data) == 1


def test_the_page_holds_the_dungeons_rows(extracted: Callable[[str], Version]) -> None:
    page: dict[str, Any] = json.loads(dungeon.dungeon_data(Source.for_version(extracted("1.22")), "1.22").text)
    assert (len(page["rooms"]), len(page["jobs"])) == (42, 18)
    enemies = {one["name"]: one for one in page["enemies"]}
    # The wiki's Mafioso infobox: 105 HP, 2 damage, 1.5% and 0.18% credits, 16 coins.
    assert {k: enemies["Mafioso"][k] for k in ("health", "damage", "credits", "flurboCredits", "coins")} == {
        "health": 105, "damage": 2, "credits": 0.015, "flurboCredits": 0.0018, "coins": 16}
    # A monster with no card has no card chance, not a zero one.
    assert enemies["Sandy Pot"]["cardChance"] is None
    # The game's text keeps its running counter; the module drops it.
    assert page["jobs"][0]["text"] == "Collect goldfish from the water reservoire. {s left."
