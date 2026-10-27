"""Gaming's lists, the Dungeons page's and dungeon subpages' tables, and the Farming markets, on build 1.22."""

from __future__ import annotations

import json
import re
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import cost_formula
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.world_5.gaming.gaming_seashell_rank_facts import (
    GamingSeashellRankFacts,
)
from idleonwikibot.subjects.world_1.dungeons.dungeon import Dungeon
from idleonwikibot.subjects.world_1.dungeons.dungeons import Dungeons
from idleonwikibot.subjects.world_5.gaming import fertilizer, gaming
from idleonwikibot.subjects.world_6.farming import farming


def _page(builder: Callable[..., Any], version: Version) -> dict[str, Any]:
    result: dict[str, Any] = builder(Source.for_version(version), version.version)
    return result


def test_gaming_lists(cut: Callable[..., Version]) -> None:
    source = Source.for_version(cut())
    subject = gaming.Gaming(source, source.version.version)
    assert len(subject.mutation_rows()) == 9
    ranks = list(source.repo(GamingSeashellRankFacts).as_list)
    assert (ranks[2].rank, ranks[2].evolutions_required, ranks[2].picture) == (2, 55, 2)
    # The screen's pictures, by the rank as stored: one each to 8, then five ranks a
    # picture, the last from 39. The screen shows each rank one higher (Rank 40+).
    pictures = {one.rank: one.picture for one in ranks}
    assert [pictures[rank] for rank in (0, 8, 9, 13, 14, 38, 39, 44)] == [0, 8, 9, 9, 10, 14, 15, 15]
    shells = subject.shell_rows()
    assert (shells[-1]["label"], shells[-1]["box"]["least"]) == ("'''Ranks 40+'''", 46)
    # A guess draws its death cards among ten.
    first = subject.bog_rows()[0]
    assert (first["guess"], first["hours"], first["safe"], first["hours_unit"]) == (1, 1, 0.9, " Hour")
    assert [one["title"] for one in subject.snail_rows()[:2]] == ["Buckie Dumbo Snail", "Newbie Snail"]


def test_gaming_fertilizer_and_rank_formula(cut: Callable[..., Version]) -> None:
    source = Source.for_version(cut())
    upgrades, server = fertilizer.fertilizer(source)
    # The subject refuses a formula that disagrees with the game's rule at any held
    # level, so reaching here means all three agree at every level; these pin the
    # rows a reader sees.
    names = [(one["name"], one["maxLevel"]) for one in upgrades]
    assert names == [("Sprout Value", None), ("Sprout Speed", None), ("Sprout Capacity", 21)]
    assert upgrades[0]["text"].startswith("Sprouts give { when collected.")
    assert upgrades[1]["firstEffect"] == 5000
    assert server is not None and (server["name"], server["value"]) == ("GamingFertCostExpA", 132)
    note = gaming.Gaming(source, source.version.version).fertilizer_rows()[0]["server_note"]
    # The date the server value was read, whichever capture holds it.
    assert re.search(r"read \d{1,2} [A-Z][a-z]+ \d{4}", note)
    # Screen rank 46, the first past the table, and 101.
    formula = gaming.shell_rank_formula(source)
    assert formula is not None
    assert [cost_formula.at(formula, rank) for rank in (40, 46, 101)] == [6_890_065, 30_757_753, 15_870_422_248_024]
    # The first rank needs nothing. Without the rule's zero branch the curve gives
    # -17 there, and the box's "to rank up" at rank 2 reads 28 instead of 11.
    assert [cost_formula.at(formula, rank) for rank in (1, 2)] == [0, 11]


def test_the_dungeons_page(cut: Callable[..., Version]) -> None:
    tables = json.loads(Dungeons(Source.for_version(build := cut()), build.version).page().text)["_tables"]
    assert tables["party"]["rows"][1]["size"] == 2
    beginner = tables["traits"]["rows"][0]
    assert (beginner["set"], beginner["rank"], [one["text"] for one in beginner["traits"]]) == (
        "Beginner Traits", 5, ["+5 Max HP", "+3 Base Damage", "+5 Max MP"])
    assert tables["keychains"]["rows"][0]["cost"] == 50
    # A talent book opens once the one before it reaches a level; the shop's own line says which.
    assert tables["talents"]["rows"][0]["unlock"] is None
    assert "Max Lv 70+" in tables["talents"]["rows"][1]["unlock"]
    first = tables["enhancers"]["rows"][0]
    assert (first["tier"], first["effect_name"], first["low"], first["high"]) == ("0", "CRIT CHANCE", 6, 18)


def test_frog_parts_grandfroggers_and_keychains(cut: Callable[..., Version]) -> None:
    tables = json.loads(Dungeon(Source.for_version(build := cut()), build.version).page().text)["_tables"]
    first = tables["frogParts"]["rows"][0]
    assert (first["item"], first["summons"], first["chance"]) == ("Poisoned Leg", "Poisonic Frog", 0.4)
    assert tables["grandfroggers"]["rows"][0]["ingredients"][0] == {"item": "Poisoned Leg", "count": 15}
    assert {one["tier"] for one in tables["keychains"]["rows"]} == {1, 2, 3}


def test_farming_markets(cut: Callable[..., Version]) -> None:
    markets = _page(farming._payload, cut())["markets"]
    assert len(markets) == 16
    assert (markets[0]["name"], markets[0]["maxLevel"], markets[0]["cropsFound"]) == ("LAND PLOTS", 20, 0)
    assert markets[8]["name"] == "OVERGROWTH"


def test_gaming_mutate_chance_and_cost(cut: Callable[..., Version]) -> None:
    row = gaming.Gaming(Source.for_version(build := cut()), build.version).mutate_rows()[0]
    # 0.13 + 0.11 L / (150 + L), floored to 0.01% as the screen draws it; bits (25 + 10(L+1) + (L+1)^2) * 1.3^L.
    chances = [cost_formula.at(row["effect_formula"], level) for level in (0, 1, 10)]
    costs = [cost_formula.at(row["cost_formula"], level) for level in (0, 1, 10)]
    assert chances == [13.0, 13.07, 13.68]
    assert costs == pytest.approx([36, 63.7, 256 * 1.3 ** 10])


def test_medal_seeds_wait_on_a_lore_boss(cut: Callable[..., Version]) -> None:
    seeds = _page(farming._payload, cut())["seeds"]
    # min(50, DoWeHaveLoreN1(3)): tunnel 3's lore boss, its discovery at the boss depth.
    assert [(one["name"], one["lore"]) for one in seeds if one["lore"]] == [
        ("MEDAL", {"tunnel": "Blushpit", "boss": "Greg"})]
