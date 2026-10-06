"""Gaming's lists, the Dungeons page's and dungeon subpages' tables, and the Farming markets, on build 1.22."""

from __future__ import annotations

import json
from collections.abc import Callable
from typing import Any

from idleonwikibot.core.wiki import cost_formula
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects import farming, gaming
from idleonwikibot.subjects.dungeon import Dungeon
from idleonwikibot.subjects.dungeons import Dungeons


def _page(builder: Callable[..., Any], version: Version) -> dict[str, Any]:
    result: dict[str, Any] = json.loads(builder(Source.for_version(version), "1.22").text)
    return result


def test_gaming_lists(extracted: Callable[[str], Version]) -> None:
    page = _page(gaming.gaming_data, extracted("1.22"))
    assert len(page["mutations"]) == 9
    assert page["shellRanks"][2] == {"rank": 2, "evolutions": 55, "picture": 2}
    # The screen's pictures, by the rank as stored: one each to 8, then five ranks a
    # picture, the last from 39. The screen shows each rank one higher (Rank 40+).
    pictures = {one["rank"]: one["picture"] for one in page["shellRanks"]}
    assert [pictures[rank] for rank in (0, 8, 9, 13, 14, 38, 39, 44)] == [0, 8, 9, 9, 10, 14, 15, 15]
    # A guess draws its death cards among ten.
    assert page["bogLog"][0] == {"guess": 1, "hours": 1, "safe": 0.9}
    assert page["snails"][:2] == ["Buckie Dumbo", "Newbie"]


def test_gaming_fertilizer_and_rank_formula(extracted: Callable[[str], Version]) -> None:
    page = _page(gaming.gaming_data, extracted("1.22"))
    # The subject refuses a formula that disagrees with the game's rule at any held
    # level, so reaching here means all three agree at every level; these pin the
    # rows a reader sees.
    names = [(one["name"], one["maxLevel"]) for one in page["fertilizer"]]
    assert names == [("Sprout Value", None), ("Sprout Speed", None), ("Sprout Capacity", 21)]
    assert page["fertilizer"][0]["text"].startswith("Sprouts give { when collected.")
    assert page["fertilizer"][1]["firstEffect"] == 5000
    assert page["fertilizerServer"]["name"] == "GamingFertCostExpA"
    assert page["fertilizerServer"]["value"] == 132
    # Screen rank 46, the first past the table, and 101.
    formula = page["shellRankFormula"]
    assert [cost_formula.at(formula, rank) for rank in (40, 46, 101)] == [6_890_065, 30_757_753, 15_870_422_248_024]
    # The first rank needs nothing. Without the rule's zero branch the curve gives
    # -17 there, and the box's "to rank up" at rank 2 reads 28 instead of 11.
    assert [cost_formula.at(formula, rank) for rank in (1, 2)] == [0, 11]


def test_the_dungeons_page(extracted: Callable[[str], Version]) -> None:
    tables = json.loads(Dungeons(Source.for_version(extracted("1.22")), "1.22").page().text)["_tables"]
    assert tables["party"]["rows"][1]["size"] == 2
    beginner = tables["traits"]["rows"][0]
    assert (beginner["set"], beginner["rank"], [one["text"] for one in beginner["traits"]]) == (
        "Beginner Traits", 5, ["+5 Max HP", "+3 Base Damage", "+5 Max MP"])
    assert tables["keychains"]["rows"][0]["cost"] == 50
    # A talent book opens once the one before it is bought.
    assert tables["talents"]["rows"][1]["unlock"].startswith("Buy ")
    first = tables["enhancers"]["rows"][0]
    assert (first["tier"], first["effect_name"], first["low"], first["high"]) == ("0", "CRIT CHANCE", 6, 18)


def test_frog_parts_grandfroggers_and_keychains(extracted: Callable[[str], Version]) -> None:
    tables = json.loads(Dungeon(Source.for_version(extracted("1.22")), "1.22").page().text)["_tables"]
    first = tables["frogParts"]["rows"][0]
    assert (first["item"], first["summons"], first["chance"]) == ("Poisoned Leg", "Poisonic Frog", 0.4)
    assert tables["grandfroggers"]["rows"][0]["ingredients"][0] == {"item": "Poisoned Leg", "count": 15}
    assert {one["tier"] for one in tables["keychains"]["rows"]} == {1, 2, 3}


def test_farming_markets(extracted: Callable[[str], Version]) -> None:
    markets = _page(farming.farming_data, extracted("1.22"))["markets"]
    assert len(markets) == 16
    assert (markets[0]["name"], markets[0]["maxLevel"], markets[0]["cropsFound"]) == ("LAND PLOTS", 20, 0)
    assert markets[8]["name"] == "OVERGROWTH"
