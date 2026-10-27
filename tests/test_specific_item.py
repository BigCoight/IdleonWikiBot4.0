"""Tests for the specific item types and the repository that dispatches them.

The interesting behaviour here is almost all about *not* publishing a plausible
number: a bonus slot the game marked unused, a card whose source nobody has
established, an item type no model claims. Each of those has a test because each
of them is easy to get wrong and ship to the wiki.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.models._core.definition import ItemDefinition, MissingBlock
from idleonwikibot.models.item.specific.armour_item import ArmourItem
from idleonwikibot.models.item.specific.base_item import BaseItem
from idleonwikibot.models.item.specific.keychain_item import KeychainItem
from idleonwikibot.models.item.specific.obol_item import ObolItem
from idleonwikibot.models.item.specific.stone_item import StoneItem
from idleonwikibot.models.item.statue import StatueData
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.item.item_detail_repo import ITEM_SECTION_PREFIX
from idleonwikibot.repos.item.specific_item_repo import SpecificItemRepo

COMMON = {
    "displayName": "Copper_Helmet",
    "sellPrice": 3,
    "typeGen": "aHelmet",
    "ID": 0,
    "Type": "HELMET",
    "lvReqToCraft": "4",
}

EQUIP = {
    "lvReqToEquip": 5,
    "Class": "ALL",
    "Speed": 3,
    "Reach": 55,
    "Weapon_Power": 7,
    "STR": 1,
    "AGI": 0,
    "WIS": 0,
    "LUK": 0,
    "Defence": 2,
    "UQ1txt": "0",
    "UQ1val": 0,
    "UQ2txt": "0",
    "UQ2val": 0,
    "Upgrade_Slots_Left": 3,
}


def equipment(internal_name: str = "EquipmentHats1", **overrides: object) -> ItemDefinition:
    common = {**COMMON, **{k: v for k, v in overrides.items() if k in COMMON}}
    equip = {**EQUIP, **{k: v for k, v in overrides.items() if k in EQUIP}}
    return ItemDefinition.parse(
        internal_name, {"common": common, "equip": equip, "registeredBy": "Equip"}
    )


class TestBonusSlots:
    """The two free-text bonus slots, and the pair of bugs they invite."""

    def test_an_unused_slot_is_empty(self) -> None:
        # A guard with its `not` on the wrong operand publishes miscUp2 "00" on
        # 744 rows -- items with no second bonus at all.
        item = ArmourItem.from_definition(equipment())
        assert item.misc_2 == ""

    def test_a_value_without_text_is_still_empty(self) -> None:
        # EquipmentShirts12 has UQ1val 5 and UQ1txt "0". Requiring both columns
        # to be zero publishes "50".
        item = ArmourItem.from_definition(equipment(UQ1val=5))
        assert item.misc_1 == ""

    def test_a_zero_valued_bonus_is_kept(self) -> None:
        # Three rings carry a real bonus text with a value of 0. The text is
        # what says the slot is used, so these are published, not blanked.
        item = ArmourItem.from_definition(equipment(UQ1txt="%_BOSS_DAMAGE"))
        assert item.misc_1 == "0% Boss Damage"

    def test_a_leading_underscore_is_the_space_after_the_value(self) -> None:
        # The game writes the space between value and words as a leading `_`.
        # Dropping it publishes "250Base Damage" (WorshipSkull8, 22 values on
        # 1.22).
        item = ArmourItem.from_definition(
            equipment(UQ1txt="_BASE_DAMAGE", UQ1val=250)
        )
        assert item.misc_1 == "250 Base Damage"

    def test_xp_keeps_its_capitals(self) -> None:
        # The game writes 15%_XP_FROM_MONSTERS (61 bonus texts on 1.22).
        item = ArmourItem.from_definition(equipment(UQ1txt="%_XP_FROM_MONSTERS", UQ1val=15))
        assert item.misc_1 == "15% XP From Monsters"


class TestKeychain:
    """A keychain publishes what the game says, and no wikitext."""

    def test_a_rolled_keychain_keeps_its_first_bonus_and_marks_the_second(self) -> None:
        item = KeychainItem.from_definition(
            equipment("EquipmentKeychain1"), bonus="+[2, 3, 5] Accuracy"
        )
        assert (item.misc_1, item.misc_2) == ("+[2, 3, 5] Accuracy", "")
        assert item.second_bonus_rolled

    def test_a_keychain_with_up_fields_publishes_them(self) -> None:
        # EquipmentKeychain29: %_MONEY 30 and %_DAMAGE_MULTI 5.
        item = KeychainItem.from_definition(equipment(
            "EquipmentKeychain29", UQ1txt="%_MONEY", UQ1val=30,
            UQ2txt="%_DAMAGE_MULTI", UQ2val=5,
        ))
        assert (item.misc_1, item.misc_2) == ("30% Money", "5% Damage Multi")
        assert not item.second_bonus_rolled


class TestSkillPower:
    """One column, two meanings, decided by the item's name."""

    def test_a_named_skill_moves_the_power_across(self) -> None:
        item = ArmourItem.from_definition(equipment("EquipmentHatsMining3"))
        assert item.skill == "Mining"
        assert item.skill_power == 7
        assert item.weapon_power == 0

    def test_an_unnamed_piece_keeps_its_weapon_power(self) -> None:
        item = ArmourItem.from_definition(equipment("EquipmentHats1"))
        assert item.skill == ""
        assert item.weapon_power == 7
        assert item.skill_power == 0

    def test_the_trailing_number_is_not_the_skill(self) -> None:
        # Armour is numbered within its kind, so the digits have to go before
        # the last camel-case word means anything.
        item = ArmourItem.from_definition(equipment("EquipmentHatsFishing12"))
        assert item.skill == "Fishing"


class TestObol:
    def test_the_family_comes_from_the_name(self) -> None:
        obol = ObolItem.from_definition(
            equipment("ObolBronzeCons", typeGen="aObolCircle")
        )
        assert obol.family == "Construction"

    def test_a_trailing_digit_is_the_family(self) -> None:
        obol = ObolItem.from_definition(
            equipment("ObolSilver0", typeGen="aObolCircle")
        )
        assert obol.family == "STR"

    def test_the_games_own_levels_are_published(self) -> None:
        # The game says 1 for an obol's craft and equip levels, on all 110 of
        # them, so publishing 0 for all three invents two of them.
        obol = ObolItem.from_definition(
            equipment("ObolSilver0", typeGen="aObolCircle", lvReqToCraft="1")
        )
        assert obol.level_req_to_craft == 1
        assert obol.level_req_to_equip == 5


class TestMissingBlocks:
    def test_equipment_without_its_stats_raises(self) -> None:
        # Filling the stats with zeroes would publish a weapon that does nothing,
        # which reads as a fact rather than as a gap.
        definition = ItemDefinition.parse(
            "EquipmentHats1", {"common": COMMON, "registeredBy": "Equip"}
        )
        with pytest.raises(MissingBlock):
            ArmourItem.from_definition(definition)


class TestStatueMarkers:
    def test_a_marker_does_not_absorb_the_capital(self) -> None:
        # capwords capitalises the first *character*, so "@base_damage" came out
        # as "@base Damage" on all 32 statues. Fixing TitleText itself would
        # turn "4th Anniversary" into "4Th Anniversary" in 324 other strings.
        statue = StatueData.from_row(["Power", "@base_damage", "30", "3"])
        assert statue.effect == "@Base Damage"

    def test_two_markers_are_both_kept(self) -> None:
        statue = StatueData.from_row(["Speed", "%@move_speed", "65", "0.1"])
        assert statue.effect == "%@Move Speed"


class TestStoneEffects:
    def test_a_tool_stone_renames_weapon_power(self) -> None:
        definition = ItemDefinition.parse(
            "StoneT1",
            {
                "common": {**COMMON, "typeGen": "dStone", "Type": "STONE"},
                "consumable": {
                    **{f"desc_line{n}": "Filler" for n in range(1, 9)},
                    "desc_line1": "Drag_onto_any_Tool_to_apply.",
                    "desc_line2": "Success_Chance;_*%",
                    "Effect": "Weapon_Power,1",
                    "Amount": 100,
                    "Trigger": 1,
                    "Cooldown": 0,
                },
                "registeredBy": "Consumable",
            },
        )
        # The effect column is underscore-separated, so the comparison has to
        # happen after the underscores come out. De-underscoring the whole
        # section on read means comparing against the readable form instead.
        assert "Tool Skill Power" in StoneItem.from_definition(definition).description


class TestDispatch:
    """Which model each typeGen becomes, and what happens when none does."""

    @pytest.fixture
    def version(self, tmp_path: Path) -> Version:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True)
        items = {
            "EquipmentHats1": {
                "common": COMMON,
                "equip": EQUIP,
                "registeredBy": "Equip",
            },
            "TalentBook1": {
                "common": {**COMMON, "typeGen": "aTalentBook", "Type": "BOOK"},
                "equip": EQUIP,
                "registeredBy": "Equip",
            },
        }
        directory.joinpath(f"{ITEM_SECTION_PREFIX}.json").write_text(
            json.dumps(items), encoding="utf-8"
        )
        # Everything the dependency graph reaches, empty. The repository
        # under test needs nine other repositories to exist, not to say
        # anything.
        for name in ("MonsterDrops", "FishPools", "DungMobs",
                     "scripts.MonsterDefinitions"):
            directory.joinpath(f"{name}.json").write_text("{}", encoding="utf-8")
        for name in ("CardStuff", "DungKEYCHAINS", "StatueInfo",
                     "FishToolkitInfo", "StampDescriptions",
                     "PlayerCapacities", "TrapBoxInfo"):
            directory.joinpath(f"{name}.json").write_text("[]", encoding="utf-8")
        return Version("1.00", tmp_path)

    def test_an_unclaimed_type_is_still_exported(self, version: Version) -> None:
        # Collecting these in a local set and printing it loses 41 items on
        # 1.19 without leaving a trace anywhere in the output.
        repo = SpecificItemRepo.load(version)
        assert repo.contains("TalentBook1")
        assert type(repo.require("TalentBook1")) is BaseItem

    def test_an_unclaimed_type_is_reported(self, version: Version) -> None:
        SpecificItemRepo.load(version)
        assert any("aTalentBook" in warning for warning in version.warnings)

    def test_a_claimed_type_gets_its_own_model(self, version: Version) -> None:
        repo = SpecificItemRepo.load(version)
        assert isinstance(repo.require("EquipmentHats1"), ArmourItem)


class TestMonsterNames:
    """A monster's name is a proper noun, not a category label."""

    def test_a_name_the_developer_capitalised_is_left_alone(self) -> None:
        # `name` is display text, not title text: title-casing damages 34 of
        # the 398 names -- TV becomes Tv, IdleOn becomes Idleon, RIP Tide
        # becomes Rip Tide, every chest's Chest(W1) becomes Chest(w1).
        # TitleText's own docstring
        # says it is for short category labels and never for prose.
        from idleonwikibot.models.enemies.monster import Monster

        monster = Monster.model_validate(
            {
                "internal_name": "w4a2",
                "name": "TV",
                "afk_type": "FIGHTING",
                "monster_face": 0,
                "monster_offset_x": 0,
                "monster_offset_y": 0,
                "height_of_monster": 0,
                "monster_moving": 0,
                "moving_frame": 0,
                "death_frame": 0,
                "respawn_time": 0,
                "monster_hp_total": 0,
                "type": "MONSTER",
                "special_type": "_",
                "exp_given": 0,
                "exp_type": 0,
                "defence": 0,
                "move_speed": 0,
            }
        )
        assert monster.name == "TV"

    def test_underscores_still_become_spaces(self) -> None:
        from idleonwikibot.models._core.types import despace

        assert despace("Meaning_of_Giftmas") == "Meaning of Giftmas"
