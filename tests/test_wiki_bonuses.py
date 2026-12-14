"""``Module:Bonuses/data.json``: every bonus by the name a list calls it by."""

from __future__ import annotations

import json
import re
import tomllib
from collections import Counter
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.extract.game_values import JsonLike, is_entry
from idleonwikibot.core.wiki.bonus_wording import (
    unwritten,
    unwritten_by_system,
    worded,
    wordings,
)
from idleonwikibot.core.wiki.picture_index import MissingIndex, PictureIndex
from idleonwikibot.core.wiki.row_patterns import cased as _cased
from idleonwikibot.core.wiki.row_patterns import filled as _filled
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.plumbing.bonus_index.stat_bonus import StatBonusPlace
from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.version import Version
from idleonwikibot.subjects._core.bonus_curves import row_curve
from idleonwikibot.subjects._core.bonus_entries import BonusKey, _distinct
from idleonwikibot.subjects._core.bonus_systems import System, bonus_systems, named
from idleonwikibot.subjects.all_systems.bonus_list import place_label
from idleonwikibot.subjects.all_systems.bonuses import _payload

MODULE = Path(__file__).parents[1] / "wiki" / "Module_Bonuses.lua"


def test_the_games_capitals_read_as_the_wiki_writes_a_name() -> None:
    assert _cased("HEARTY_DIGGY") == "Hearty Diggy"
    assert _cased("COPPER_SET") == "Copper Set"
    assert _cased("Skill Mastery: MINING 200") == "Skill Mastery: Mining 200"


def test_a_name_is_written_from_the_rows_fields() -> None:
    system = System("RiftSkillMasteryFacts", "Skill Mastery",
                    name="Skill Mastery: {skillWord} {levelRequired}", case="title")
    assert named(system, {"skillWord": "MINING", "levelRequired": 200}, "0:1") == (
        "Skill Mastery: Mining 200")


def test_a_shared_name_is_told_apart_by_slot_then_by_stat() -> None:
    # A post office box is three bonuses, one per slot; two ballots are told
    # apart by the stat each feeds, which is how a list names the one it means.
    box = [BonusKey("PostOfficeBoxUpgradeRepo", "Dwarven Supplies", slot, "") for slot in (0, 2)]
    ballots = [BonusKey("BallotBonusRepo", "7", None, "a"), BonusKey("BallotBonusRepo", "8", None, "b")]
    drawn = {one: {"base": "Dwarven Supplies"} for one in box}
    drawn.update({one: {"base": "Bonus Ballot"} for one in ballots})
    feeds = {box[0]: [], box[1]: [], ballots[0]: ["Mining Efficiency"], ballots[1]: []}
    names = _distinct(drawn, feeds, set(), set())
    assert [names[one] for one in box] == ["Dwarven Supplies (Bonus 1)", "Dwarven Supplies (Bonus 3)"]
    assert [names[one] for one in ballots] == ["Bonus Ballot (Mining Efficiency)", "Bonus Ballot (8)"]


def test_a_system_told_apart_by_text_takes_its_words_before_a_slot() -> None:
    # Daily Gifts' set bonuses share the set's key; each slot's words are the stat it names.
    plushies = [BonusKey("DailyGiftSetRepo", "0", slot, text)
                for slot, text in ((0, "Mining Efficiency"), (1, "Mining EXP Gain"))]
    names = _distinct({one: {"base": "Plushies"} for one in plushies}, {one: [] for one in plushies}, set(), set())
    assert [names[one] for one in plushies] == ["Plushies (Mining Efficiency)", "Plushies (Mining EXP Gain)"]


def test_a_curve_is_a_scaling_or_a_number_a_level() -> None:
    bubble = System("AlchemyBubbleRepo", "Alchemy Bubbles", curve="scaling")
    card = System("CardRepo", "Cards", curve="bonus", counter="tier")
    bubbled, carded = row_curve(bubble, {"scaling": {"func": "decay", "x1": 50, "x2": 100}}, None), row_curve(card, {"bonus": 5}, None)
    assert bubbled is not None and bubbled.published() == {"kind": "decay", "x1": 50, "x2": 100}
    assert carded is not None and carded.published() == {"kind": "add", "per": 5, "counter": "tier"}


def test_every_system_names_a_repository_once() -> None:
    systems, types = bonus_systems()
    assert systems and types
    assert all(one.system for one in systems.values())


def test_every_family_is_one_the_module_groups_by() -> None:
    lua = MODULE.read_text(encoding="utf-8")
    listed = re.search(r"local FAMILIES = \{([^}]*)\}", lua)
    assert listed
    families = set(re.findall(r"'([^']+)'", listed.group(1)))
    systems, _ = bonus_systems()
    # A system whose rows carry their own family (`{family}`) is checked by its rows'.
    fixed = {one.family for one in systems.values() if one.family and "{" not in one.family}
    per_row = {one["family"] for one in load("named_bonuses")["bonus"]}
    assert fixed | per_row <= families


@pytest.fixture(scope="module")
def page(cut: Callable[..., Version]) -> dict[str, Any]:
    version = cut()
    try:
        PictureIndex.for_version(version)
        loaded: dict[str, Any] = _payload(Source.for_version(version), version.version)
    except MissingIndex:
        # The picture index is built from the wiki (`wiki-pictures`); without one the
        # lists are drawn bare, and every other test here still reads them.
        with pytest.MonkeyPatch.context() as patch:
            patch.setattr(PictureIndex, "for_version", classmethod(lambda cls, version: cls({})))
            loaded = _payload(Source.for_version(version), version.version)
    return loaded


def _rows_of(page: Mapping[str, object]) -> list[Mapping[str, JsonLike]]:
    """The page's bonus rows, typed."""
    held = page.get("bonuses")
    return [one for one in held.values() if is_entry(one)] if is_entry(held) else []


#: The rows not yet written, per system and kind (`bonus_text_cases.toml`); each count only falls.
UNWRITTEN: dict[str, dict[str, int]] = tomllib.loads((Path(__file__).parent / "bonus_text_cases.toml").read_text(encoding="utf-8"))


def test_a_row_with_no_text_or_an_unfilled_mark_is_listed(newest: Callable[[], Version]) -> None:
    version = newest()
    try:
        rows = _rows_of(_payload(Source.for_version(version), version.version))
    except MissingIndex:
        pytest.skip("the newest build has no picture index (`wiki-pictures`)")
    found = unwritten_by_system(rows)
    over = [f"{system}: {kind} {count} (listed {UNWRITTEN.get(system, {}).get(kind, 0)})"
            for system, kinds in found.items() for kind, count in kinds.items()
            if count != UNWRITTEN.get(system, {}).get(kind, 0)]
    loose = [f"{system}: {kind} listed, none found" for system, kinds in UNWRITTEN.items() for kind in kinds
             if not found.get(system, Counter()).get(kind)]
    assert not over + loose, "write these rows, or lower the listed counts:\n" + "\n".join(over + loose)
    # Each [[wording]] entry names one row of the newest build.
    assert sum(1 for one in rows if one.get("wording") == "bot") == len(wordings())


def test_a_mark_is_filled_by_its_field_and_the_wikis_words_say_so() -> None:
    assert unwritten({"text": ""}) == "no text"
    assert unwritten({"text": "+{% Damage"}) == "unfilled"
    assert unwritten({"text": "+{% Damage", "curve": {"kind": "add", "per": 1}}) is None
    assert unwritten({"text": "}x Luck", "fixed": 2}) is None
    assert worded("MsaBonusFacts", {"index": 0}, "", None, "bonusCurve") == ("+{% Damage", None, {"wording": "bot"})
    assert worded("GamingSuperbit", {}, "x1.03 Bits per Achievement (}). Total bonus: x{", None, "",
                  "(}) | Total Bonus")[0] == "x1.03 Bits per Achievement"


def test_the_maintainers_example_list_is_three_game_rows(page: dict[str, Any]) -> None:
    for name in ("Glimbo Insider Trading Secrets", "Glimbo BOGO Offer", "Glimbo Coupon"):
        assert name in page["bonuses"]


def test_pets_winner_bonuses_and_cavern_buildings_read_as_the_wiki_names_them(page: dict[str, Any]) -> None:
    bonuses = page["bonuses"]
    assert not [name for name, one in bonuses.items() if one.get("system") == "Companions"]
    assert bonuses["Dreadnaught Captain"]["page"] == "Pets"
    assert not [name for name, one in bonuses.items()
                if name.startswith("Winner Bonus") and one.get("text", "").startswith("<")]
    assert page["stats"]["Glimbo Trade Cost"]["bonuses"] == ["Glimbo Coupon", "Dreadnaught Captain"]
    assert bonuses["Autumn Squirrel (Upgrade 1)"]["text"] == "x{ Bits"


def test_a_bonus_is_drawn_with_its_systems_picture(page: dict[str, Any], cut: Callable[..., Version]) -> None:
    try:
        PictureIndex.for_version(cut())
    except MissingIndex as error:
        pytest.skip(str(error))
    bonuses = page["bonuses"]
    assert bonuses["Dreadnaught Captain"]["picture"] == "Dreadnaught Captain Idle.gif"
    assert bonuses["Anotha One"]["picture"] == "Schematic102.png"
    assert bonuses["Roid Ragin"]["picture"] == "OrangeBubble1.png"


def test_a_stat_list_names_bonuses_the_page_holds(page: dict[str, Any]) -> None:
    mining = page["stats"]["Mining Efficiency"]
    assert {"Iron Ore Card", "Golden Peanut"} <= set(mining["bonuses"])
    # The ballot the formula reads is listed; its name is shared with Mining EXP, which reads the same ballot.
    assert any(name.startswith("Bonus Ballot (") for name in mining["bonuses"])
    assert all(name in page["bonuses"] for one in page["stats"].values() for name in one["bonuses"])
    assert "Mining Power" in mining["includes"]


def test_the_page_stays_under_the_wikis_page_size(page: dict[str, Any]) -> None:
    assert len(json.dumps(page, ensure_ascii=False, indent=1).encode()) < 2_097_152


def test_a_place_is_called_what_a_player_calls_it() -> None:
    assert place_label(StatBonusPlace(id="dungeon", kind="dungeon")) == "dungeons"
    assert place_label(StatBonusPlace(id="cavern 17", kind="cavern", start=17, name="The Cove")) == (
        "The Cove (Cavern 18)")
    assert place_label(StatBonusPlace(id="map 43", kind="map", start=43, name="The_Royal_Castle")) == (
        "The Royal Castle")
    assert place_label(StatBonusPlace(id="maps 100-150", kind="maps", start=100, end=150)) == "Frostbite Tundra"
    assert place_label(StatBonusPlace(id="maps 0-300", kind="maps", start=0, end=300)) == "Worlds 1\u20136"


def test_a_place_only_bonus_is_not_on_the_main_list(page: dict[str, Any]) -> None:
    drop = page["stats"]["Drop Rate"]
    cove = next(one for one in drop["places"] if one["id"] == "cavern 17")
    assert cove["replaces"] and cove["label"] == "The Cove (Cavern 18)"
    assert cove["bonuses"] and not set(cove["bonuses"]) & set(drop["bonuses"])


def test_boss_damage_is_the_damage_codes_terms_for_a_hit_on_a_boss(page: dict[str, Any]) -> None:
    boss = page["stats"]["Boss Damage"]
    assert boss["only"] == "bosses"
    assert {"Gor Bowzor", "Sukka Foo", "Boss Decimation"} <= set(boss["bonuses"])
    # DamageMultipliers("Boss") is read only for a boss: its items and WIS are the boss's.
    assert "WIS" in boss["includes"] and "Death Wish" in boss["bonuses"]
    assert all("includes" not in place for place in boss.get("places", []))


def test_a_list_row_with_a_per_level_amount_keeps_its_level_box() -> None:
    # The family rows are rows of the table, not raw lines: the table gives a
    # row with a per-level amount its level box only then.
    lua = MODULE.read_text(encoding="utf-8")
    assert "{ raw = line }" not in lua and "one.line = " in lua


def test_a_dungeon_table_holds_the_dungeons_own_passives_and_rng_items(page: dict[str, Any]) -> None:
    # DungeonStats[key] sums the passive whose column 5 is the key and the RNG
    # items whose bonus is the key (DungeonCalc "BonusCalcs").
    crit = next(one for one in page["stats"]["Critical Chance"]["places"] if one["id"] == "dungeon")
    systems = {page["bonuses"][name]["system"] for name in crit["bonuses"]}
    assert {"Passive Stats", "RNG Items"} <= systems
    paw = page["bonuses"]["Rabbit Paw"]
    # The level the item shows, one past its upgrades, as Module:DungeonItems counts it.
    assert paw["curve"] == {"kind": "add", "per": 0.2, "base": 5, "offset": -1}


def test_a_text_pattern_takes_the_slots_entry_and_writes_the_games_blank_as_nothing() -> None:
    row = {"passives": [{"effect": "Max HP", "unit": "_"}, {"effect": "Crit Chance", "unit": "%"}]}
    pattern = "+{#a}{passives[].unit} {passives[].effect}"
    assert _filled(pattern, row, 0, 0) == "+{ Max HP"
    assert _filled(pattern, row, 0, 1) == "+{% Crit Chance"


def test_a_place_carries_its_kind_and_a_single_worlds_icon(page: dict[str, Any]) -> None:
    worlds = {one["label"]: one for one in page["stats"]["Kill Per Kill"]["places"]}
    assert worlds["Frostbite Tundra"]["kind"] == "maps" and worlds["Frostbite Tundra"]["icon"] == "Quest Icon World3"
    assert "icon" not in worlds["Worlds 1–6"]
    # A view keeps only the places its own rows count in.
    assert all(one["bonuses"] for one in page["stats"]["Boss Damage"].get("places", []))


def test_a_prayer_grows_a_tenth_of_its_base_a_level(page: dict[str, Any]) -> None:
    # prayersReal: round(PrayerInfo[i][3 + slot] * max(1, 1 + (level - 1) / 10)).
    prayers = [one for one in page["bonuses"].values() if one.get("system") == "Prayers"]
    assert prayers and all(one.get("curve", {}).get("kind") == "add" for one in prayers)


def test_a_row_is_found_at_its_place_in_the_game_s_table(page: dict[str, Any]) -> None:
    # NinjaUpg row 9 is the placeholder "Name"; Ninja("NLbonuses", 13) is row 13,
    # Way of Stealth, and 23 is Shhhhhhhhhhh, counting the placeholder.
    stealth = page["stats"]["Stealth"]["bonuses"]
    assert {"Way of Stealth", "Shhhhhhhhhhh"} <= set(stealth)
    assert not {"Looting Ambition", "Cheaper Mastery"} & set(stealth)
    # Companion 158 is the Lucky Slug, +15% Drop Rate.
    assert "Lucky Slug" in page["stats"]["Drop Rate"]["bonuses"]
    # NinjaBonus(t, k) is the charms numbered k (Silk Veil is NjTr4), and inside
    # it the gemstone and talent that raise gold charms.
    assert {"Silk Veil", "Rosaries", "Gold Beads", "Starite", "The Charms got Rizz"} <= set(stealth)
    # A charm counts its own level, not gems as a gemstone does.
    assert page["bonuses"]["Silk Veil"]["curve"] == {"kind": "charm", "x1": 20, "x2": 1000}
    # LampBonuses(2, 1) is wish 4 + 2 * 2, World 6 Majigers, its `}` 35 per level.
    assert "World 6 Majigers (Bonus 2)" in stealth
    assert page["bonuses"]["World 6 Majigers (Bonus 2)"]["marks"]["}"] == {"kind": "add", "per": 35}


def test_a_skill_s_afk_gains_read_the_total_every_skill_shares(page: dict[str, Any]) -> None:
    # AFKgainrates adds AFKgainzzALL, computed before its branches for every
    # skill but fighting; the Primordial Shrine (Shrine(8)) is in it.
    mining = set(page["stats"]["Mining AFK Gains"]["bonuses"])
    assert "Primordial Shrine" in mining and len(mining) > 50
    assert "Primordial Shrine" in page["stats"]["Fighting AFK Gains"]["bonuses"]
    # FlurboShop(7) is the Flurbo shop's passive 7, AFK Gains, not a shop item.
    assert "AFK Gains" in mining and page["bonuses"]["AFK Gains"]["system"] == "Passive Stats"


def test_a_shrine_is_floored_and_its_save_readout_cut(page: dict[str, Any]) -> None:
    # The shrine screen writes floor((level - 1) * increment + base) for `{`,
    # and the hours to its next level, from a save, for `}`.
    crescent = page["bonuses"]["Crescent Shrine"]
    assert crescent["text"] == "Boosts Crystal and Giant Spawn chance on this map by +{%."
    assert crescent["curve"] == {"kind": "add", "per": 7.5, "base": 42.5, "round": "down"}


def test_a_family_bonus_and_a_legend_talent_carry_their_curves(page: dict[str, Any]) -> None:
    assert page["bonuses"]["Thanatos's Teachings"]["curve"] == {"kind": "add", "per": 200}
    assert "curve" in page["bonuses"]["Death Bringer Family Bonus"]


def test_a_talent_fills_its_braces_from_its_two_scalings(page: dict[str, Any]) -> None:
    talents = [one for one in page["bonuses"].values() if one.get("system") == "Talents"]
    assert any("secondCurve" in one for one in talents)
    # intervalAdd is x1 + floor(level / x2) in the game, and drawn as such.
    assert any(one.get("curve", {}).get("kind") == "intervalAdd" for one in talents)


def test_a_fixed_amount_and_display_marks(page: dict[str, Any]) -> None:
    rows = _rows_of(page)
    sushi = [one for one in rows if one.get("system") == "Sushi Station" and "fixed" in one]
    assert sushi and all("curve" not in one for one in sushi)
    jewels = [one for one in rows if one.get("system") == "Lab Jewels"]
    assert jewels and all(one.get("fixedRaw") for one in jewels if "fixed" in one)
    achievements = [one for one in rows if one.get("system") == "Achievements"]
    assert achievements and not any(mark in str(one.get("text", "")) for one in achievements for mark in "*{&")


def test_tiers_gemstones_and_gods(page: dict[str, Any]) -> None:
    assert page["bonuses"]["Big Muscle"]["tiers"] == [10.0, 20.0, 40.0, 100.0, 200.0]
    gem = page["bonuses"]["Aquamarine"]
    assert gem["brace"] == "+" and gem["secondCurve"]["kind"] == "decay"
    # A pristine charm is fixed, and does not take the gemstones' `+`.
    assert "brace" not in page["bonuses"]["Gumball Necklace"]
    # A god's link bonuses are the row its GodsInfo[g][13] names, as the game
    # reads them: Flutterbis grants the skill EXP written on Arctis's row.
    assert page["bonuses"]["Flutterbis (Skill EXP)"]["curve"] == {"kind": "decay", "x1": 150, "x2": 60}
    assert page["bonuses"]["Omniphau (Class EXP)"]["text"] == "+{% Class EXP"
    assert page["bonuses"]["Arctis (Laboratory Connection Range)"]["text"].startswith("This character is always active")


def test_a_stat_list_says_how_each_bonus_stacks_and_grows(page: dict[str, Any]) -> None:
    speed = page["stats"]["Gaming Speed"]
    stacks = dict(zip(speed["bonuses"], speed["stacks"], strict=True))
    assert stacks["Chartreuse"] == "/%"
    assert stacks["Autumn Squirrel (Upgrade 2)"] == stacks["Purrmep (Gaming Speed)"] == "/%1"
    # A list of what a rule only stores has no formula to stack in.
    assert all(len(one["stacks"]) == len(one["bonuses"]) for one in page["stats"].values() if "aim" not in one)
    assert page["bonuses"]["Kitsune Roxie"]["growth"] == "Linear"


def test_a_vial_row_names_the_item_its_picture_layers(page: dict[str, Any]) -> None:
    bonuses = page["bonuses"]
    assert bonuses["Copper Corona"]["vial"] == "Copper Ore"
    assert "vial" in bonuses["Flavorgil"] and "picture" not in bonuses["Flavorgil"]
    assert "vial" not in bonuses["Roid Ragin"]


def test_spelunking_has_its_five_lists(page: dict[str, Any]) -> None:
    for stat in ("Spelunking EXP", "Spelunking Speed", "Spelunking Efficiency", "Spelunking POW", "Amber Gain"):
        assert page["stats"][stat]["bonuses"], stat


def test_a_name_an_article_uses_stays_with_the_bonus_the_formula_reads() -> None:
    # A helmet's misc text is read by Class EXP, its STR by the equipment total:
    # the first keeps the item's name and the second is "(Stats)". A talent that
    # raises a max level keeps its name beside the second effect it adds to STR.
    read = BonusKey("ItemRepo", "EquipmentHats61", None, "15% XP From Monsters")
    worn = BonusKey("ItemRepo", "EquipmentHats61", None, "")
    alone = BonusKey("ItemRepo", "EquipmentHats1", None, "")
    drawn = {one: {"base": "Hat"} for one in (read, worn)}
    drawn[alone] = {"base": "Cap"}
    feeds = {read: ["Class EXP"], worn: ["STR"], alone: ["STR"]}
    names = _distinct(drawn, feeds, {worn, alone}, {worn, alone})
    assert (names[read], names[worn], names[alone]) == ("Hat", "Hat (Stats)", "Cap")


def test_a_worn_item_is_one_bonus_in_every_stat_it_adds_to(page: dict[str, Any]) -> None:
    # TotalStats sums an item's STR, AGI, WIS, LUK, Defence and Weapon Power over
    # what is worn: Demon Horns carries all six, once.
    horns = page["bonuses"]["Demon Horns"]
    assert horns["text"].startswith("+3000 STR") and "+400 Weapon Power" in horns["text"]
    for stat in ("STR", "AGI", "WIS", "LUK", "Defence", "Weapon Power"):
        assert "Demon Horns" in page["stats"][stat]["bonuses"]
    # A name a list already used is not moved by the new rows.
    assert "Mark of Member" in page["stats"]["Class EXP"]["bonuses"]
    assert "Mark of Member (Stats)" in page["stats"]["Defence"]["bonuses"]


def test_the_talents_that_raise_a_max_level_say_which_talent(page: dict[str, Any]) -> None:
    raised = page["stats"]["Talent Max Level"]
    assert raised["aim"] == "raises the max level of"
    assert raised["targets"]["Str Summore"] == "Fist of Rage"
    assert "stacks" not in raised
    assert "Beefy Bottles" not in page["stats"]["Talent Points"]["bonuses"]
