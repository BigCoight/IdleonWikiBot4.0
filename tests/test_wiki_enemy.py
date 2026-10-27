"""``Module:Enemy/data.json`` on build 1.22."""

from __future__ import annotations

import json
from collections import Counter
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.enemies.enemy import enemy_data
from idleonwikibot.subjects.items.item_source import item_source_data


@pytest.fixture(scope="module")
def page(cut: Callable[..., Version]) -> dict[str, Any]:
    built = enemy_data(Source.for_version(build := cut()), build.version)
    assert built.title == "Module:Enemy/data.json"
    loaded: dict[str, Any] = json.loads(built.text)
    return loaded


def by_page(page: dict[str, Any], title: str) -> dict[str, Any]:
    return next(one for one in page["enemies"] if one["page"] == title)


def test_frog_is_the_game_s_answer_row_for_row(page: dict[str, Any]) -> None:
    frog = by_page(page, "Frog")
    assert (frog["attack"], frog["health"], frog["defence"], frog["speed"], frog["exp"], frog["respawn"]) == (
        0.0, 120.0, 1.0, 4.0, 10.0, 16.0)
    assert (frog["area"], frog["alsoAreas"][0], frog["world"]) == ("Froggy Fields", "Dewdrop Colosseum",
                                                                    "Blunder Hills")
    # No attack, so no defence is needed: the game's damage is below its 0.5 floor at once.
    assert (frog["prev"], frog["next"], frog["weakness"], frog["defence0"]) == (
        "Red Mushroom", "Bored Bean", "Grass", 0.0)
    ketchup = next(one for one in frog["drops"] if one.get("name") == "Ketchup Bottle")
    assert ketchup["gate"] == {"npc": "Picnic Stowaway", "quest": "Beating Up Frogs for some Sauce"}
    assert frog["drops"][-1] == {"kind": "SubTable", "chance": 0.0038, "table": "DropTable1", "rolls": 1.0}
    # Its crystal: the Frog's own stats times the game's multipliers.
    assert (frog["crystal"]["page"], frog["crystal"]["health"], frog["crystal"]["exp"]) == (
        "Crystal Carrot", 1800.0, 300.0)


def test_every_article_is_drawn_from_one_row(page: dict[str, Any]) -> None:
    pages = Counter(one["page"] for one in page["enemies"] if one["page"])
    assert [title for title, count in pages.items() if count > 1] == []
    # In the card order, so it keeps the title its hat also has.
    assert by_page(page, "Snowman")["id"] == "snowball"
    # Three monsters are called Trench Fish; the one in the card order has the article.
    assert by_page(page, "Trench Fish")["id"] == "w7b1"
    assert (by_page(page, "Valentslime")["id"], by_page(page, "Valentslime")["titledBy"]) == ("slimeR", "wiki")
    # A later boss difficulty has no article of its own.
    assert next(one for one in page["enemies"] if one["id"] == "wolfB")["page"] is None


def test_code_and_spliced_drops_are_on_their_monsters(page: dict[str, Any]) -> None:
    doot = by_page(page, "King Doot")
    assert {"kind": "Item", "chance": 1.0, "item": "Quest56", "name": "Dootophone", "quantity": 1.0,
            "gate": {"condition": "none_held"}} in doot["drops"]
    troll = by_page(page, "Baby Troll")
    shogun = next(one for one in troll["drops"] if one.get("name") == "Shogun Helmet")
    assert shogun["gate"] == {"text": "(Mob Cosplay Craze, and the Shogun Helmet found in the Ninja Castle)"}


def test_a_scaled_monster_says_so_and_a_zero_chance_row_is_left_out(page: dict[str, Any]) -> None:
    assert by_page(page, "Crystal Carrot")["scaled"] == "crystal"
    assert by_page(page, "Shell Snake")["scaled"] == "player"
    assert by_page(page, "Frog")["scaled"] is None
    assert all(one["chance"] > 0 for enemy in page["enemies"] for one in enemy["drops"])


def test_the_shared_tables_are_published_once(page: dict[str, Any]) -> None:
    assert len(page["tables"]) == 49
    first = page["tables"]["DropTable1"]
    assert first[0] == {"kind": "Recipe", "chance": 0.008, "tab": 1, "name": "Copper Band"}
    assert first[-1] == {"kind": "SubTable", "chance": 0.004, "table": "SuperDropTable1", "rolls": 1.0}


def test_class_drops_follow_the_game_s_rules(page: dict[str, Any]) -> None:
    def said(title: str) -> list[tuple[str, str]]:
        return [(one["class"], one["name"]) for one in by_page(page, title)["classDrops"]]

    assert said("Frog") == [("Death Bringer", "Femur"), ("Wind Walker", "Stardust"),
                            ("Wind Walker", "Commemorative Coin"), ("Wind Walker", "Novadust"),
                            ("Arcane Cultist", "Singulon")]
    # A miniboss: bones, but no Wind Walker dust and no tachyons.
    assert said("Baba Yaga") == [("Death Bringer", "Cranium"), ("Wind Walker", "Novadust")]
    # A crystal's coins follow its spawner, so only Novadust is fixed.
    assert said("Crystal Carrot") == [("Wind Walker", "Novadust")]


def test_an_item_source_says_what_it_waits_on(cut: Callable[..., Version]) -> None:
    rows = json.loads(item_source_data(Source.for_version(build := cut()), build.version).text)["sources"]

    def said(item: str, source: str) -> str:
        return str(next(one.get("condition", "") for one in rows if one["item"] == item and one.get("name") == source))

    assert said("EquipmentHats94", "Baby Troll") == \
        "(Mob Cosplay Craze, and the Shogun Helmet found in the Ninja Castle)"
    assert said("Quest3", "Frog") == "([[Picnic Stowaway#Beating Up Frogs for some Sauce|Picnic Stowaway]])"
    assert said("Grasslands2", "Frog") == ""


def test_the_parchment_monster_drops_by_class(page: dict[str, Any]) -> None:
    rows = [(one["class"], one["name"], one["chance"], one["quantity"])
            for one in by_page(page, "Verminous")["classDrops"] if one["class"] not in {
                "Death Bringer", "Wind Walker", "Arcane Cultist"}]
    assert rows == [("Royal Guardian", "Parchment of Enchantment", 0.001, 1),
                    ("Other classes", "Parchment of Cease and Desist", 1.0, 1)]


def test_a_monster_its_scene_spawns_is_placed_by_the_game(page: dict[str, Any]) -> None:
    # Verminous is no map's AFK target: the Royal Castle's scene script (GrasslandsH) spawns it.
    rat = next(one for one in page["enemies"] if one["id"] == "fm_rat")
    assert (rat["area"], rat["world"], rat["placedBy"]) == ("The Royal Castle", "Blunder Hills", "game")
