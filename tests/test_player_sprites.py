"""The player's gear sheets: which frames each item is cut from, and the weapon sheet's maps.

The plan tests hold a cut of the game's own records: the gear actors' frame
rules as ``gear_frames`` reads them, the player's frame counts and the sheet
sizes the resource table states, and three items as the item table holds them.
"""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest
from conftest import MakesBuild

from idleonwikibot.core.store.player_gear import (
    PlanRefused,
    Worn,
    animation_items,
    helmet_plan,
    shirt_plan,
    weapon_plan,
)
from idleonwikibot.core.store.player_sprites import FrameIndex
from idleonwikibot.models.items.gear_frames import GearFrames, ToolFrames
from idleonwikibot.repos.items.attack_frames_repo import AttackFramesRepo
from idleonwikibot.repos.items.weapon_type_frame_repo import WeaponTypeFrameRepo

GEAR = GearFrames(
    attacks={"SPEAR": "2a", "BOW": "2b", "WAND": "2c"}, attack_otherwise="2_", weapon_slot=1,
    shift_lead="2", shift_whole="2_", shift_less=1, tool_row=1, tool_first=5, typed=["4", "0", "9", "Za"],
    tools=[ToolFrames(animations=["5", "6"], size=12), ToolFrames(animations=["7"], size=21),
           ToolFrames(animations=["8"], size=17)],
    helmet_slots=[8, 0], helmet_shift=2, cape_slot=12, shirt_slot=15,
    shirt_offsets={"1": 5, "4": 11, "3": 15, "2_": 22, "2a": 39, "2b": 50, "2c": 63, "Za": 76, "Da": 83,
                   "9": 93, "5": 101, "6": 113, "8": 125, "7": 142},
)
PLAYER_FRAMES = {"1": 6, "2a": 11, "3": 7, "4": 4, "2b": 13, "0": 5, "5": 12, "2_": 17, "6": 12, "Da": 10,
                 "2c": 13, "7": 21, "8": 17, "Za": 7, "9": 8}
SWORD = Worn("EquipmentWeapons1", "Iron Sword", 1, "Spear")
BOW = Worn("EquipmentBows1", "Wooden Bow", 1, "Bow")
BRIM = Worn("EquipmentHats1", "Farmer Brim", 4, "Helmet")
TYPE_OFFSETS = {"FILLER?": 0, "FISTICUFF": 0, "SPEAR": 13, "BOW": 30, "WAND": 45, "CLASS4": 59}
ATTACK_BLOCKS = {"2_": 17, "2a": 11, "2b": 13, "2c": 13}


def test_an_attack_sheet_holds_one_block_of_the_players_frames_per_weapon_of_its_type() -> None:
    plan = weapon_plan("2a", 187, GEAR, {SWORD.key: SWORD, BOW.key: BOW}, {}, TYPE_OFFSETS, ATTACK_BLOCKS)
    named = {one.name: one for one in plan.sets if one.items}
    assert list(named) == ["Iron Sword"]
    assert named["Iron Sword"].frames == tuple(range(11)) and named["Iron Sword"].follows == "2a"
    assert sorted(frame for one in plan.sets for frame in one.frames) == list(range(187))


def test_a_one_frame_weapon_sheet_offsets_each_weapon_by_its_type() -> None:
    plan = weapon_plan("0", 62, GEAR, {SWORD.key: SWORD, BOW.key: BOW}, {}, TYPE_OFFSETS, ATTACK_BLOCKS)
    assert {one.name: one.frames for one in plan.sets if one.items} == {"Iron Sword": (14,), "Wooden Bow": (31,)}


def test_a_helmet_is_the_frame_two_past_its_id() -> None:
    plan = helmet_plan(172, GEAR, {BRIM.key: BRIM})
    assert [(one.name, one.frames) for one in plan.sets if one.items] == [("Farmer Brim", (6,))]
    assert len(plan.sets) == 172


def test_a_shirt_animation_holds_every_player_animation_in_the_codes_order() -> None:
    plan = shirt_plan(163, GEAR, PLAYER_FRAMES, ("EquipmentGown1",))
    assert {one.name: (one.frames[0], len(one.frames)) for one in plan.sets}["2a"] == (39, 11)
    assert plan.sets[0].name == "0" and plan.sets[0].frames == tuple(range(5))


def test_a_shirt_sheet_the_player_frames_do_not_tile_is_refused() -> None:
    with pytest.raises(PlanRefused):
        shirt_plan(160, GEAR, PLAYER_FRAMES, ())


def test_a_cape_animation_is_named_by_the_item_whose_id_it_is() -> None:
    cape = Worn("EquipmentCape1", "Lava Wings", 2, "Cape")
    assert animation_items("2", {cape.key: cape}) == (cape.key,) and animation_items("3", {cape.key: cape}) == ()


def test_the_weapon_maps_are_read_by_name(tmp_build: MakesBuild) -> None:
    version = tmp_build(NumberOfWeaponsMAP={"SPEAR": 13, "BOW": 30}, TotalFramesPerSpriteForAnimationABC={"2a": "11"})
    types, attacks = WeaponTypeFrameRepo(version), AttackFramesRepo(version)
    types.build()
    attacks.build()
    assert [(one.weapon_type, one.offset) for one in types.as_list] == [("SPEAR", 13), ("BOW", 30)]
    assert [(one.animation, one.frames) for one in attacks.as_list] == [("2a", 11)]


def test_every_frame_of_the_player_sheets_is_written_exactly_once(newest_export: Callable[[], Path]) -> None:
    index = newest_export() / "images" / "Player" / "Sprites" / "_index.json"
    if not index.is_file():
        pytest.skip("the newest export has not been cut by `sprites`")
    sheets = FrameIndex.model_validate_json(index.read_text(encoding="utf-8")).sheets
    assert sheets
    for asset, sheet in sheets.items():
        frames = sorted(frame for written in sheet.written.values() for frame in written)
        assert frames == list(range(sheet.frames)), asset
