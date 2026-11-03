"""World 3's hand-written tables drawn from the game, on build 1.22."""

from __future__ import annotations

import json
import math
from collections.abc import Callable
from typing import Any

import pytest

from idleonwikibot.core.wiki import data_pages
from idleonwikibot.core.wiki.cost_formula import total
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_values import expanded
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects.world_3.atom_collider.atom_collider import AtomCollider
from idleonwikibot.subjects.world_3.construction.construction import Construction
from idleonwikibot.subjects.world_3.construction.salt_lick.salt_lick import SaltLick
from idleonwikibot.subjects.world_3.trapping import trapping
from idleonwikibot.subjects.world_3.worship import worship
from idleonwikibot.subjects.world_3.worship.worship import Worship


def test_trapping_is_declared_once() -> None:
    assert data_pages.declared().count(trapping.Trapping) == 1


def test_each_trap_chooses_the_boxes_up_to_its_own(cut: Callable[..., Version]) -> None:
    page = trapping._payload(Source.for_version(cut(0)))
    assert [box["name"] for box in page["boxes"]] == [
        "Cardboard Traps", "Silkskin Traps", "Wooden Traps", "Natural Traps", "Steel Traps", "Meaty Traps", "Royal Traps"]
    # Royal and the four after it share the seventh box; Royal owns it.
    assert [page["traps"][f"TrapBoxSet{n}"] for n in range(1, 12)] == [1, 2, 3, 4, 5, 6, 7, 7, 7, 7, 7]
    assert page["boxes"][6]["owner"] == "TrapBoxSet7"
    # Steel's shiny multipliers are the game's 80 and 160; the wiki wrote 50 and 100.
    assert [tier["shiny"] for tier in page["boxes"][4]["tiers"]][1:3] == [80, 160]


def test_a_traps_item_page_shows_its_boxes_its_own_marked(cut: Callable[..., Version]) -> None:
    tables = json.loads(trapping.Trapping(Source.for_version(build := cut(0)), build.version).page().text)["_tables"]
    wooden = [one for one in expanded(tables["trap"]) if one["item"] == "TrapBoxSet3"]
    assert [one["added"] for one in wooden] == [None, None, "Added by this trap"]
    # A trap sharing Royal's box adds none, and says so.
    later = [one for one in expanded(tables["trap"]) if one["item"] == "TrapBoxSet9"]
    assert len(later) == 7 and not any(one["added"] for one in later)
    assert later[0]["trap_line"] == "This trap chooses the same boxes as '''[[Royal Traps]]'''."
    # Natural Traps' quantity is 0 on every tier: it multiplies EXP alone.
    natural = next(one for one in expanded(tables["boxes"]) if one["name"] == "Natural Traps")
    assert natural["multiplies"] == "EXP"
    assert trapping.time(20) == "20 Minutes" and trapping.time(480) == "8 Hours" and trapping.time(7200) == "5 Days"


def test_the_salt_lick_is_declared_once() -> None:
    assert data_pages.declared().count(SaltLick) == 1


def test_the_salt_lick_costs_every_level_by_the_game_rule(cut: Callable[..., Version]) -> None:
    page = json.loads(SaltLick(Source.for_version(build := cut(0)), build.version).page().text)
    upgrades = expanded(page["_tables"]["upgrades"])
    assert len(upgrades) == 11
    # A level costs floor(base * growth ** level); the first upgrade's twenty levels sum to the wiki's 33234.
    assert upgrades[0]["material"] == "Redox Salts"
    assert upgrades[0]["total_cost"] == 33234
    # The material is the game's: two upgrades to each refinery salt, not the wiki's Froge.
    assert [one["material"] for one in upgrades[:2]] == ["Redox Salts", "Redox Salts"]
    assert upgrades[10]["material"] == "Nullo Salt"


def test_the_atom_collider_and_construction_pages_are_listed_once() -> None:
    assert data_pages.declared().count(AtomCollider) == 1
    assert data_pages.declared().count(Construction) == 1


def test_the_atoms_cost_to_the_cap_the_game_computes(cut: Callable[..., Version]) -> None:
    atoms = json.loads(AtomCollider(Source.for_version(build := cut(0)), build.version).page().text)["_tables"]["atoms"]
    rows = expanded(atoms)
    # 20, +10 from a superbit, +20 from the Compass's Atomic Potential, +20 from an event-shop item.
    assert rows[0]["max_level"] == 70
    # The first 11 are open from the start; a heading before the rest names what opens each, in turn.
    assert [one["opened"] for one in rows].count("first") == 11
    heading = rows[11]["opens_heading"]
    # In the order of the atom each goes with: Magnesium, Aluminium, Silicon, Phosphorus, Sulfur.
    assert [heading.index(one) for one in ("Compass", "Minehead", "Sushi Station", "Jelly Operator")] == sorted(
        heading.index(one) for one in ("Compass", "Minehead", "Sushi Station", "Jelly Operator"))
    hydrogen = {"totalCost": total(rows[0]["cost_formula"], 0, 70)}
    # Until a level is typed the page shows the cost of level 1: (2 + 0) * 1.35 ** 0.
    assert rows[0]["first_cost"] == 2
    # (2 + 1 * level) * 1.35 ** level over levels 0 to 69, each price floored below a
    # million as AtomCost floors it: the unfloored sum overstates it by about 19.
    priced = [(2 + level) * 1.35**level for level in range(70)]
    game = 0.0
    for price in priced:
        game += math.floor(price) if price < 1e6 else price
    assert hydrogen["totalCost"] == pytest.approx(game, rel=1e-15)
    assert sum(priced) - hydrogen["totalCost"] > 10
    # The wiki summed to 50, unfloored: 452014374.
    assert int(sum((2 + level) * 1.35**level for level in range(50))) == 452014374


def _construction(version: Version) -> dict[str, Any]:
    tables: dict[str, Any] = json.loads(Construction(Source.for_version(version), version.version).page().text)["_tables"]
    return tables


def test_the_flag_board_is_the_game_s(cut: Callable[..., Version]) -> None:
    tables = _construction(cut(0))
    flags = [one["slots"] for one in expanded(tables["flags"])]
    tiny = [one["slots"] for one in expanded(tables["tinyFlags"])]
    assert [len(row) for row in flags] == [12] * 8
    assert [len(row) for row in tiny] == [2] * 12
    # The corner shows 250M, 25 times the stored 10M; the centre starts open.
    assert (flags[0][0]["kind"], flags[0][0]["requirement"]) == ("requirement", 250_000_000)
    assert flags[2][4]["kind"] == "open"
    # Tiny slot 96 is 5M, slot 97 (the left column's second) 200M, slot 108 (the right column's first) about 1e16.
    assert [tiny[0][0]["requirement"], tiny[1][0]["requirement"]] == [5e6, 2e8]
    assert tiny[0][1]["requirement"] == 10066329600000000


def test_worship_draws_its_totems_towers_ranks_and_sizes(cut: Callable[..., Version]) -> None:
    source = Source.for_version(cut(0))
    page = {"totems": worship._totems(source, worship._soul(source)), "towers": worship._towers(source),
            "ranks": worship._enemies(source, "rank"), "sizes": worship._enemies(source, "size")}
    assert [one["soul"] for one in page["totems"]][:2] == ["Forest Soul", "Dune Soul"]
    assert page["totems"][0] == {"area": "Forest Outskirts", "name": "Goblin Gorefest", "level": 1, "charge": 25,
                                 "soul": "Forest Soul"}
    assert page["towers"][0]["name"] == "Pulse Mage"
    assert page["towers"][0]["materials"] == ["Redox Salts"]
    assert page["towers"][0]["traits"][0] == {"text": "+{% chance to multi hit", "value": 25}
    # (3 + 0.3 * rank) ** rank, to the sixteenth skull.
    assert len(page["ranks"]) == 17
    assert page["ranks"][10]["health"] == 6**10
    assert [(one["name"], one["health"]) for one in page["sizes"]] == [
        ("Zoomo", 1 / 3), ("Normo", 1), ("Largo", 3), ("Gigao", 9)]


def test_a_prayer_grows_a_tenth_of_its_first_level_value_each_level(cut: Callable[..., Version]) -> None:
    tables = json.loads(Worship(Source.for_version(build := cut(0)), build.version).page().text)["_tables"]
    brain = expanded(tables["prayers"])[0]
    assert brain["bonus_curve"] == {"kind": "add", "per": 3, "base": 30, "offset": -1}
    assert (brain["bonus_range"], brain["max_level"]) == ("30 - 177", 50)
    # A totem is named by its note: the game names it only in its picture.
    assert expanded(tables["totems"])[0]["default_name"] == "Goblin Gorefest"
    assert expanded(tables["totems"])[7]["default_name"] == "Totem 8"


def test_a_new_tiny_cog_halves_its_chance_each_tier(cut: Callable[..., Version]) -> None:
    tiny = _construction(cut(0))["tinyCogs"]
    tiers = expanded(tiny)
    # Nine climbs of one in two from T1, stopping at the first miss; T10 keeps what climbs all nine.
    assert len(tiny["values"]["k_heads"]) == 3
    assert [one["chance"] for one in tiers] == [0.5**t for t in range(1, 10)] + [0.5**9]
    assert [one["tier"] for one in tiers] == list(range(1, 11))


def test_a_new_jewel_cog_climbs_at_35_percent_and_rolls_its_boost(cut: Callable[..., Version]) -> None:
    jewels = _construction(cut(0))["jewelCogs"]["rows"]
    assert [one["name"] for one in jewels] == [
        "Topaz Cog", "Ruby Cog", "Amethyst Cog", "Garnet Cog", "Emerald Cog", "Bluegem Cog"]
    # Stops at each tier with .35 ** tier * .65; Bluegem keeps every fifth climb.
    assert [round(one["chance"], 10) for one in jewels] == [round(0.35**t * 0.65, 10) for t in range(5)] + [round(0.35**5, 10)]
    assert [round(one["chance_or_better"], 10) for one in jewels] == [round(0.35**t, 10) for t in range(6)]
    # randomInt(30, 40) + 23 per tier; Topaz is never climbed to and rolls none.
    assert [(one["boost_low"], one["boost_high"]) for one in jewels] == [
        (None, None), (53, 63), (76, 86), (99, 109), (122, 132), (145, 155)]


def test_boost_cogs_and_the_refinery(cut: Callable[..., Version]) -> None:
    tables = _construction(cut(0))
    areas = expanded(tables["boostCogs"])
    # Each tier headed by its chance of a boost; a cell, an area's chance given one.
    assert tables["boostCogs"]["values"]["t_heads"] == ["Nooby (10%)", "Decent (25%)", "Superb (10%)", "Ultimate (10%)"]
    decent = {one["type"].split(" (")[0]: one["tiers"][1]["pct"] for one in areas}
    assert (decent["Adjay"], decent["Diggle"]) == (40, 40)
    stats = {one["label"]: {tier["tier"]: tier["pct"] for tier in one["chances"]} for one in expanded(tables["boostBonuses"])}
    assert (stats["% Build Rate"]["Decent"], stats["% Flaggy Rate"]["Decent"]) == (70, 30)
    third = expanded(tables["refineryRanks"])[2]
    assert (third["rank"], third["cost_multi"], third["per_cycle"], third["cap"]) == (3, 5, 4, 800)
    salts = expanded(tables["salts"])
    # Unlock costs from the refinery screen's list; Refinery9 asks for the game's filler material and is left out.
    assert [one["unlock"] for one in salts] == [None, 40, 150, 300, 500, 750, 10000, 100000]
    assert salts[1]["unlock_salt"] == "Redox Salts"


def test_each_tiny_cog_kind_multiplies_by_tier(cut: Callable[..., Version]) -> None:
    tiny = _construction(cut(0))["tinyCogs"]
    tiers = expanded(tiny)
    assert tiny["values"]["k_heads"] == ["Total Flaggy Rate", "Total Build Rate", "Total Construction XP"]
    # SmallCogBonus: 2, 4 and 1 times (25 + 25 * tier^2) * (1 + tier / 5), shown as 1 + bonus / 100.
    assert tiers[0]["multipliers"] == ["1.5x", "2x", "1.25x"]
    assert tiers[9]["multipliers"] == ["115.8x", "230.6x", "58.4x"]


def test_the_menagerie_unlock_adds_a_climb_and_a_tier(cut: Callable[..., Version]) -> None:
    tables: dict[str, Any] = json.loads(Construction(Source.for_version(build := cut(1)), build.version).page().text)["_tables"]
    tiers = expanded(tables["tinyCogs"])
    # Eleven tiers: T11 is out of reach until the unlock, and with it T10 and T11 each keep half of T9's chance.
    assert [one["tier"] for one in tiers] == list(range(1, 12))
    assert tiers[10]["chance"] == 0
    assert [one["chance_unlocked"] for one in tiers[8:]] == [0.5**9, 0.5**10, 0.5**10]
    assert sum(one["chance_unlocked"] for one in tiers) == pytest.approx(1)
    assert tiers[0]["unlock_text"] == "Boost the Max Tiny Cog Tier to T11"


def test_the_collider_names_each_source_in_its_atom_s_order(cut: Callable[..., Version]) -> None:
    atoms = json.loads(AtomCollider(Source.for_version(build := cut(1)), build.version).page().text)["_tables"]["atoms"]
    heading = next(one["opens_heading"] for one in expanded(atoms) if one["opens_heading"])
    # The game's blocks are JellyOperation and MenagerieStuff; each atom's text names its source.
    assert heading.endswith(
        "[[Wind Walker#Compass|Compass]] (Magnesium Atom), [[Wind Walker#Compass|Compass]] (Aluminium Atom),"
        " [[Minehead]], [[Sushi Station]], [[Jelly Operator]] and [[Luminous Menagerie]]"
    )
