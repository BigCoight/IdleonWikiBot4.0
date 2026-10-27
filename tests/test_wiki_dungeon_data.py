"""``Module:Dungeon/data.json`` built from its repositories on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_1.dungeons.dungeon import Dungeon, _enemies, goal


def test_the_subject_is_declared_once() -> None:
    assert data_pages.declared().count(Dungeon) == 1


def test_the_page_holds_the_dungeons_rows(cut: Callable[..., Version]) -> None:
    page: dict[str, Any] = json.loads(Dungeon(Source.for_version(build := cut()), build.version).page().text)
    tables = page["_tables"]
    assert (len(tables["rooms"]["rows"]), len(tables["jobs"]["rows"])) == (42, 18)
    enemies = {one["name"]: one for one in _enemies(Source.for_version(cut()))}
    # The wiki's Mafioso infobox: 105 HP, 2 damage, 1.5% and 0.18% credits, 16 coins.
    assert {k: enemies["Mafioso"][k] for k in ("health", "damage", "credits", "flurboCredits", "coins")} == {
        "health": 105, "damage": 2, "credits": 0.015, "flurboCredits": 0.0018, "coins": 16}
    # A monster with no card has no card chance, not a zero one.
    assert enemies["Sandy Pot"]["cardChance"] is None
    # The game's text without its running counter.
    assert page["_tables"]["jobs"]["rows"][0]["goal"] == "Collect goldfish from the water reservoire."
    assert goal("It has }m to go. Dig {m.") == "It has Xm to go."


def test_a_monster_is_a_box_and_its_zero_chances_are_left_out(cut: Callable[..., Version]) -> None:
    tables = json.loads(Dungeon(Source.for_version(build := cut()), build.version).page().text)["_tables"]
    enemies = tables["enemies"]
    # An article keeps one monster's box; Module:Dungeon draws it as {{DungeonEnemy}}.
    assert enemies["filters"] == ["name"]
    mafioso = next(one for one in enemies["rows"] if one["name"] == "Mafioso")
    assert (mafioso["hp"], mafioso["dmg"], mafioso["dcred"], mafioso["fcred"]) == ("105", "2", "0.015", "0.0018")
    sandy = next(one for one in enemies["rows"] if one["name"] == "Sandy Pot")
    assert sandy["cdc"] is None


def test_an_articles_lists_are_the_name_and_room_filters() -> None:
    dungeon = Dungeon(None, "1.22")  # type: ignore[arg-type]
    assert dungeon.call_for("rooms", "|rooms=0,14|caption=Set 2") == ("rooms", "|room=0,14|caption=Set 2")
    assert dungeon.call_for("enemies", "|names=Frog,Gigafrog") == ("enemies", "|name=Frog,Gigafrog")
