"""Tests for the item model and repository."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.extract.shims import registration_kind
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import TitleText
from idleonwikibot.models.items.item_detail import ItemDetail
from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.items.item_detail_repo import ITEM_SECTION_PREFIX, ItemDetailRepo

COMMON: dict[str, Json] = {
    "displayName": "Copper_Ore",
    "sellPrice": 3,
    "typeGen": "bOre",
    "ID": 0,
    "Type": "ORE",
    "lvReqToCraft": "0",
}


def build(**overrides: Json) -> ItemDetail:
    return ItemDetail.from_entry({**COMMON, **overrides, "internalName": "Copper", "kind": "Consumable"})


class TestCraftRequirement:
    """The game overloads one field for two different things."""

    def test_a_numeric_requirement_becomes_a_level(self) -> None:
        item = build(lvReqToCraft="12")
        assert item.level_req_to_craft == 12
        assert item.craft_category is None
        assert item.is_craftable

    def test_a_label_becomes_a_category(self) -> None:
        # Forcing this through an integer type that returns -1 on failure
        # records a crafting level of -1 on all 82 such items, silently.
        item = build(lvReqToCraft="DUNGEON")
        assert item.craft_category == "DUNGEON"
        assert item.level_req_to_craft is None
        assert not item.is_craftable

    @pytest.mark.parametrize(
        "label", ["DUNGEON", "NPC", "TalentPoints", "KeysAll", "Gems"]
    )
    def test_every_known_label_is_kept(self, label: str) -> None:
        assert build(lvReqToCraft=label).craft_category == label


class TestTypeCasing:
    def test_type_is_title_cased_to_match_the_wiki(self) -> None:
        # `string.capwords` on this one field exports "Ore", not "ORE".
        assert build().type == "Ore"

    def test_title_text_does_not_touch_prose(self) -> None:
        class M(Model):
            label: TitleText

        assert M.model_validate({"label": "SAIL_TREASURE"}).label == "Sail Treasure"


class TestRegistrationKind:
    @pytest.mark.parametrize(
        ("method", "expected"),
        [
            ("addNewConsumable", "Consumable"),
            ("addNewQuest", "Quest"),
            ("addNewEquip", "Equip"),
            ("addNewItem", "Item"),
            ("addNewMonster", "Monster"),
            ("addAtkMoveDef", "AtkMoveDef"),
        ],
    )
    def test_strips_the_add_prefix(self, method: str, expected: str) -> None:
        assert registration_kind(method) == expected

    def test_kind_distinguishes_quests_from_consumables(self) -> None:
        """The only thing that can: both produce common+consumable blocks."""
        quest = ItemDetail.from_entry({**COMMON, "internalName": "Q", "kind": "Quest"})
        consumable = ItemDetail.from_entry({**COMMON, "internalName": "C", "kind": "Consumable"})
        assert quest.kind != consumable.kind


class TestRepository:
    @pytest.fixture
    def version(self, tmp_path: Path) -> Version:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True)
        payload = {
            "Copper": {"common": COMMON, "registeredBy": "Consumable"},
            "Sword": {
                "common": {**COMMON, "displayName": "Sword", "Type": "WEAPON"},
                "registeredBy": "Equip",
            },
        }
        # Three modules, one of them the numbered sixth the game added in 1.19.
        directory.joinpath(f"{ITEM_SECTION_PREFIX}.json").write_text(
            json.dumps(payload), encoding="utf-8"
        )
        directory.joinpath(f"{ITEM_SECTION_PREFIX}2.json").write_text(
            "{}", encoding="utf-8"
        )
        directory.joinpath(f"{ITEM_SECTION_PREFIX}6.json").write_text(
            json.dumps({"Late": {"common": COMMON, "registeredBy": "Item"}}),
            encoding="utf-8",
        )
        return Version("1.00", tmp_path)

    def test_reads_every_item_section(self, version: Version) -> None:
        assert len(ItemDetailRepo.load(version)) == 3

    def test_modules_are_discovered_not_hardcoded(self, version: Version) -> None:
        # A fixed list would silently miss a module the game adds later, which is
        # what happened when 1.19 introduced scripts.ItemDefinitions6.
        repo = ItemDetailRepo.load(version)
        assert repo.resolved_sections() == (
            ITEM_SECTION_PREFIX,
            f"{ITEM_SECTION_PREFIX}2",
            f"{ITEM_SECTION_PREFIX}6",
        )
        assert repo.contains("Late")

    def test_kind_comes_from_the_extractor_tag(self, version: Version) -> None:
        repo = ItemDetailRepo.load(version)
        assert repo.require("Copper").kind == "Consumable"
        assert repo.require("Sword").kind == "Equip"

    def test_display_name_raises_for_an_unknown_item(self, version: Version) -> None:
        # A warning and an empty string put empty text on the wiki.
        with pytest.raises(KeyError):
            ItemDetailRepo.load(version).display_name("NotAnItem")

    def test_an_item_without_a_common_block_is_reported(self, tmp_path: Path) -> None:
        directory = tmp_path / "1.00"
        directory.mkdir(parents=True)
        directory.joinpath(f"{ITEM_SECTION_PREFIX}.json").write_text(
            json.dumps({"Broken": {"registeredBy": "Item"}}), encoding="utf-8"
        )
        version = Version("1.00", tmp_path)
        assert len(ItemDetailRepo.load(version)) == 0
        assert any("no 'common' block" in w for w in version.warnings)
