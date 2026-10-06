"""``Module:Dungeon/data.json`` built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.dungeon import Dungeon, goal


def test_the_subject_is_declared_once() -> None:
    assert data_pages.declared().count(Dungeon) == 1


def test_the_page_holds_the_dungeons_rows(extracted: Callable[[str], Version]) -> None:
    page: dict[str, Any] = json.loads(Dungeon(Source.for_version(extracted("1.22")), "1.22").page().text)
    # The monsters' boxes and the rooms are drawn by the module, from the keys it reads.
    assert (len(page["rooms"]), len(page["_tables"]["jobs"]["rows"])) == (42, 18)
    enemies = {one["name"]: one for one in page["enemies"]}
    # The wiki's Mafioso infobox: 105 HP, 2 damage, 1.5% and 0.18% credits, 16 coins.
    assert {k: enemies["Mafioso"][k] for k in ("health", "damage", "credits", "flurboCredits", "coins")} == {
        "health": 105, "damage": 2, "credits": 0.015, "flurboCredits": 0.0018, "coins": 16}
    # A monster with no card has no card chance, not a zero one.
    assert enemies["Sandy Pot"]["cardChance"] is None
    # The game's text without its running counter.
    assert page["_tables"]["jobs"]["rows"][0]["goal"] == "Collect goldfish from the water reservoire."
    assert goal("It has }m to go. Dig {m.") == "It has Xm to go."
